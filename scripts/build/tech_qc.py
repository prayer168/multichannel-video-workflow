#!/usr/bin/env python3
"""
毫秒級成片技術質檢與高密度審片抽幀工具（Multichannel Video Workflow 2.51.0）

功能：
1. ffprobe 基本規格檢查（解析度、幀率、時長、音視訊串流）
2. 單幀黑屏偵測（blackdetect=d=0，可抓到 30fps 的 33ms 單幀黑屏）
3. 畫面定格 + 靜音交集偵測（freezedetect + silencedetect，抓無聲定格）
4. 響度與真峰值檢查（ebur128=peak=true，對齊 -14±1.5 LUFS 與 ≤ -1.0 dBTP）
5. 可選高密度抽幀（異常區段、切點前後各 3 幀、大字秒數逐幀抽）
6. 產出 JSON 報告與 6+1 視角聯合審片清單 Markdown
"""

from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
import sys
from pathlib import Path
from typing import Any


def run_cmd(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )


def probe_video(video_path: Path) -> dict[str, Any]:
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-print_format",
        "json",
        "-show_format",
        "-show_streams",
        str(video_path),
    ]
    res = run_cmd(cmd)
    if res.returncode != 0:
        raise RuntimeError(f"ffprobe 失敗：{res.stderr.strip()}")
    data = json.loads(res.stdout)
    v_stream = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in data.get("streams", []) if s.get("codec_type") == "audio"), None)
    fps = 0.0
    if v_stream and v_stream.get("avg_frame_rate"):
        num, _, den = v_stream["avg_frame_rate"].partition("/")
        if den and float(den) != 0:
            fps = round(float(num) / float(den), 3)
    duration = float(data.get("format", {}).get("duration") or (v_stream or {}).get("duration") or 0.0)
    return {
        "file": str(video_path),
        "duration_s": round(duration, 3),
        "width": int(v_stream["width"]) if v_stream and v_stream.get("width") else 0,
        "height": int(v_stream["height"]) if v_stream and v_stream.get("height") else 0,
        "fps": fps,
        "video_codec": (v_stream or {}).get("codec_name", ""),
        "audio_codec": (a_stream or {}).get("codec_name", ""),
        "audio_sample_rate": int(a_stream["sample_rate"]) if a_stream and a_stream.get("sample_rate") else 0,
        "has_audio": a_stream is not None,
    }


def detect_black_frames(video_path: Path, pix_th: float = 0.10, pic_th: float = 0.98) -> list[dict[str, float]]:
    """使用 blackdetect=d=0 抓單幀黑屏（含 33ms）。"""
    vf = f"blackdetect=d=0:pix_th={pix_th}:pic_th={pic_th}"
    res = run_cmd(["ffmpeg", "-hide_banner", "-i", str(video_path), "-vf", vf, "-an", "-f", "null", "-"])
    pattern = re.compile(
        r"black_start:(?P<start>[0-9.]+)\s+black_end:(?P<end>[0-9.]+)\s+black_duration:(?P<dur>[0-9.]+)"
    )
    events: list[dict[str, float]] = []
    for m in pattern.finditer(res.stderr):
        events.append(
            {
                "start": round(float(m.group("start")), 3),
                "end": round(float(m.group("end")), 3),
                "duration": round(float(m.group("dur")), 3),
            }
        )
    return events


def detect_freezes(video_path: Path, noise_db: str = "-60dB", min_dur: float = 1.0) -> list[dict[str, float]]:
    vf = f"freezedetect=n={noise_db}:d={min_dur}"
    res = run_cmd(["ffmpeg", "-hide_banner", "-i", str(video_path), "-vf", vf, "-an", "-f", "null", "-"])
    starts = [float(x) for x in re.findall(r"freeze_start:\s*([0-9.]+)", res.stderr)]
    ends = [float(x) for x in re.findall(r"freeze_end:\s*([0-9.]+)", res.stderr)]
    events: list[dict[str, float]] = []
    for idx, st in enumerate(starts):
        en = ends[idx] if idx < len(ends) else st + min_dur
        events.append({"start": round(st, 3), "end": round(en, 3), "duration": round(max(0.0, en - st), 3)})
    return events


def detect_silences(video_path: Path, noise_db: str = "-45dB", min_dur: float = 1.0) -> list[dict[str, float]]:
    af = f"silencedetect=n={noise_db}:d={min_dur}"
    res = run_cmd(["ffmpeg", "-hide_banner", "-i", str(video_path), "-af", af, "-vn", "-f", "null", "-"])
    starts = [float(x) for x in re.findall(r"silence_start:\s*([0-9.]+)", res.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end:\s*([0-9.]+)", res.stderr)]
    events: list[dict[str, float]] = []
    for idx, st in enumerate(starts):
        en = ends[idx] if idx < len(ends) else st + min_dur
        events.append({"start": round(st, 3), "end": round(en, 3), "duration": round(max(0.0, en - st), 3)})
    return events


def intersect_intervals(
    a_list: list[dict[str, float]],
    b_list: list[dict[str, float]],
    min_overlap: float = 0.8,
) -> list[dict[str, float]]:
    overlaps: list[dict[str, float]] = []
    for a in a_list:
        for b in b_list:
            st = max(a["start"], b["start"])
            en = min(a["end"], b["end"])
            if en - st >= min_overlap:
                overlaps.append({"start": round(st, 3), "end": round(en, 3), "duration": round(en - st, 3)})
    return overlaps


def measure_loudness(video_path: Path) -> dict[str, Any]:
    res = run_cmd(
        ["ffmpeg", "-hide_banner", "-i", str(video_path), "-af", "ebur128=peak=true", "-vn", "-f", "null", "-"]
    )
    integrated = None
    true_peak = None
    lra = None
    summary_idx = res.stderr.rfind("Summary:")
    tail = res.stderr[summary_idx:] if summary_idx != -1 else res.stderr
    m_i = re.search(r"I:\s*(-?[0-9.]+)\s*LUFS", tail)
    m_tp = re.search(r"Peak:\s*(-?[0-9.]+)\s*dBFS", tail)
    m_lra = re.search(r"LRA:\s*([0-9.]+)\s*LU", tail)
    if m_i:
        integrated = float(m_i.group(1))
    if m_tp:
        true_peak = float(m_tp.group(1))
    if m_lra:
        lra = float(m_lra.group(1))
    return {"integrated_lufs": integrated, "true_peak_dbtp": true_peak, "lra_lu": lra}


def fmt_ts(seconds: float) -> str:
    mins = int(seconds // 60)
    secs = seconds - mins * 60
    return f"{mins:02d}:{secs:06.3f}"


def extract_review_frames(
    video_path: Path,
    out_dir: Path,
    timestamps: list[tuple[str, float]],
    fps: float,
) -> list[str]:
    out_dir.mkdir(parents=True, exist_ok=True)
    saved: list[str] = []
    for idx, (tag, ts) in enumerate(timestamps, start=1):
        safe_tag = re.sub(r"[^A-Za-z0-9_-]+", "_", tag)
        img_path = out_dir / f"{idx:03d}_{safe_tag}_{ts:.3f}s.png"
        cmd = [
            "ffmpeg",
            "-hide_banner",
            "-loglevel",
            "error",
            "-y",
            "-ss",
            f"{max(0.0, ts):.3f}",
            "-i",
            str(video_path),
            "-frames:v",
            "1",
            str(img_path),
        ]
        res = run_cmd(cmd)
        if res.returncode == 0 and img_path.exists():
            saved.append(str(img_path))
    return saved


def build_markdown_report(
    probe: dict[str, Any],
    black_events: list[dict[str, float]],
    silent_freezes: list[dict[str, float]],
    loudness: dict[str, Any],
    issues: list[dict[str, str]],
    channel: str,
    extracted_frames: list[str],
) -> str:
    lines = [
        f"# 技術質檢與 6+1 視角聯合審片清單",
        "",
        f"- **目標檔案**：`{probe['file']}`",
        f"- **頻道模式**：`{channel}`",
        f"- **規格**：`{probe['width']}x{probe['height']}`｜`{probe['fps']} fps`｜`{probe['duration_s']} s`｜視訊 `{probe['video_codec']}`｜音訊 `{probe['audio_codec']}`",
        f"- **響度**：整合 `{loudness['integrated_lufs']} LUFS`（目標 `-14.0 ± 1.5 LUFS`）｜真峰值 `{loudness['true_peak_dbtp']} dBTP`（目標 `≤ -1.0 dBTP`）",
        f"- **單幀黑屏數（d=0）**：`{len(black_events)}`",
        f"- **無聲定格段數**：`{len(silent_freezes)}`",
        "",
        "## 一、自動化技術質檢發現（技術質檢員）",
        "",
        "| 時間碼 | 視角 | 問題 | 查證方式 | 紅綠燈 |",
        "|---|---|---|---|---|",
    ]
    if not issues:
        lines.append("| 全片 | 技術質檢員 | 未檢出黑屏、無聲定格或響度違規 | `tech_qc.py`（FFmpeg blackdetect/freezedetect/silencedetect/ebur128） | — |")
    else:
        for item in issues:
            lines.append(
                f"| {item['timecode']} | {item['role']} | {item['issue']} | {item['method']} | {item['light']} |"
            )

    lines.extend(
        [
            "",
            "## 二、多視角人工／AI 視聽審片待填表",
            "",
            "| 視角 | 審查重點 | 本次檢核結論（PASS / FAIL / NOT_TESTED） | 時間碼與問題紀錄 | 紅綠燈 |",
            "|---|---|---|---|---|",
            "| 1. 導演 | 開場 3s/10s/60s 承諾兌現、整體節奏、懸念留白 | NOT_TESTED | | |",
            "| 2. 剪輯師 | 鏡長、切點（不切在動作中間）、畫面停留、跳幀 | NOT_TESTED | | |",
            "| 3. 音頻師 | 配樂與口播比例、提示音不早於口播字／畫面、擦聲與爆音 | NOT_TESTED | | |",
            "| 4. 校對員 | 畫面數字／文字／SRT 與口播逐字一致、繁簡不混用 | NOT_TESTED | | |",
            "| 5. 觀眾 | 概念是否太繞、文字是否太多讀不完（參考用，以真實留存為準） | NOT_TESTED | | |",
            "| 6. 技術質檢員 | 黑幀、無聲定格、響度與真峰值、可解碼性 | " + ("FAIL" if any(i["severity"] == "FAIL" for i in issues) else "PASS") + " | 見上表 | — |",
        ]
    )
    if channel == "blackbear-science":
        lines.append(
            "| 7. 科學物理審核員 | 地球自轉與受光、風流線、光錐、影子方向長度、`physics_checks.mjs` | NOT_TESTED | | 🔴 紅燈禁擅改 |"
        )

    if extracted_frames:
        lines.extend(["", f"## 三、高密度審片抽幀（共 {len(extracted_frames)} 張）", ""])
        for fp in extracted_frames:
            lines.append(f"- `{fp}`")

    lines.extend(
        [
            "",
            "## 四、紅綠燈修改權限提醒",
            "- 🟢 **綠燈直接修（修前自動備份至 `_backup/`，修後必複驗）**：單幀黑屏、文字超框／重疊、提示音搶拍／慢拍、響度超標、擦聲／檔尾爆音。",
            "- 🟡 **黃燈先出小樣確認再換**：調整鏡長、換畫面素材、換 BGM、改構圖。",
            "- 🔴 **紅燈絕對禁碰（只報告不改）**：科學事實與數據、已查證來源主張、已定稿口播內容、核定黑熊聲線與片頭片尾、授權與示意角標。",
        ]
    )
    return "\n".join(lines) + "\n"


def parse_float_list(raw: str) -> list[float]:
    if not raw.strip():
        return []
    return [float(x.strip()) for x in raw.split(",") if x.strip()]


def main() -> int:
    parser = argparse.ArgumentParser(description="毫秒級成片技術質檢與 6+1 視角審片清單產生器")
    parser.add_argument("video", type=Path, help="要檢查的 MP4 影片路徑")
    parser.add_argument("--out-dir", type=Path, default=None, help="輸出報告與抽幀的資料夾（預設為影片同目錄/tech_qc）")
    parser.add_argument(
        "--channel",
        choices=["blackbear-science", "ai-watch"],
        default="blackbear-science",
        help="頻道模式（自然教室自動加入第 7 視角：科學物理審核員）",
    )
    parser.add_argument("--freeze-min", type=float, default=1.2, help="無聲定格最短秒數門檻（預設 1.2 秒）")
    parser.add_argument("--lufs-target", type=float, default=-14.0, help="目標整合響度 LUFS（預設 -14.0）")
    parser.add_argument("--lufs-tol", type=float, default=1.5, help="響度容許誤差（預設 ±1.5）")
    parser.add_argument("--peak-max", type=float, default=-1.0, help="真峰值上限 dBTP（預設 -1.0）")
    parser.add_argument("--extract-frames", action="store_true", help="針對異常與指定切點／大字秒數輸出高密度抽幀")
    parser.add_argument("--cuts", type=str, default="", help="以逗號分隔的切點秒數（每個切點前後各抽 3 幀）")
    parser.add_argument("--text-peaks", type=str, default="", help="以逗號分隔的大字／字卡秒數（該秒每 0.25s 抽 1 幀）")
    parser.add_argument("--ignore-edge-black", type=float, default=0.35, help="忽略片頭／片尾淡入淡出黑場秒數（預設 0.35s，設 0 則全抓）")
    args = parser.parse_args()

    if not args.video.exists():
        print(f"錯誤：找不到影片檔案 {args.video}", file=sys.stderr)
        return 2

    out_dir = args.out_dir or (args.video.parent / "tech_qc")
    out_dir.mkdir(parents=True, exist_ok=True)

    probe = probe_video(args.video)
    black_raw = detect_black_frames(args.video)
    black_events = [
        b
        for b in black_raw
        if not (
            args.ignore_edge_black > 0
            and (b["end"] <= args.ignore_edge_black or b["start"] >= probe["duration_s"] - args.ignore_edge_black)
        )
    ]
    freezes = detect_freezes(args.video, min_dur=args.freeze_min)
    silences = detect_silences(args.video, min_dur=args.freeze_min) if probe["has_audio"] else []
    silent_freezes = intersect_intervals(freezes, silences, min_overlap=args.freeze_min) if probe["has_audio"] else freezes
    loudness = measure_loudness(args.video) if probe["has_audio"] else {"integrated_lufs": None, "true_peak_dbtp": None, "lra_lu": None}

    issues: list[dict[str, str]] = []
    for b in black_events:
        issues.append(
            {
                "timecode": fmt_ts(b["start"]),
                "role": "技術質檢員",
                "issue": f"檢出黑屏 {b['duration']:.3f} 秒（{b['start']:.3f}s–{b['end']:.3f}s）",
                "method": "FFmpeg `blackdetect=d=0`",
                "light": "🟢 綠燈",
                "severity": "FAIL",
            }
        )
    for sf in silent_freezes:
        issues.append(
            {
                "timecode": fmt_ts(sf["start"]),
                "role": "剪輯師／觀眾",
                "issue": f"無聲定格 {sf['duration']:.3f} 秒（{sf['start']:.3f}s–{sf['end']:.3f}s），請確認是否為刻意懸念留白",
                "method": "FFmpeg `freezedetect` + `silencedetect`",
                "light": "🟡 黃燈",
                "severity": "WARN",
            }
        )
    if not probe["has_audio"]:
        issues.append(
            {
                "timecode": "全片",
                "role": "技術質檢員",
                "issue": "影片缺少音軌",
                "method": "ffprobe",
                "light": "🟡 黃燈",
                "severity": "FAIL",
            }
        )
    else:
        i_lufs = loudness["integrated_lufs"]
        tp = loudness["true_peak_dbtp"]
        if i_lufs is not None and abs(i_lufs - args.lufs_target) > args.lufs_tol:
            issues.append(
                {
                    "timecode": "全片",
                    "role": "技術質檢員",
                    "issue": f"整合響度 {i_lufs:.2f} LUFS 超出目標 {args.lufs_target}±{args.lufs_tol} LUFS",
                    "method": "FFmpeg `ebur128=peak=true`",
                    "light": "🟢 綠燈",
                    "severity": "FAIL",
                }
            )
        if tp is not None and tp > args.peak_max:
            issues.append(
                {
                    "timecode": "全片",
                    "role": "技術質檢員",
                    "issue": f"真峰值 {tp:.2f} dBTP 超過上限 {args.peak_max} dBTP（可能破音）",
                    "method": "FFmpeg `ebur128=peak=true`",
                    "light": "🟢 綠燈",
                    "severity": "FAIL",
                }
            )

    extracted_frames: list[str] = []
    if args.extract_frames:
        targets: list[tuple[str, float]] = []
        frame_step = (1.0 / probe["fps"]) if probe["fps"] > 0 else (1.0 / 30.0)
        for b in black_events[:10]:
            targets.append(("black_mid", (b["start"] + b["end"]) / 2.0))
        for sf in silent_freezes[:10]:
            targets.append(("freeze_start", sf["start"]))
            targets.append(("freeze_mid", (sf["start"] + sf["end"]) / 2.0))
        for cut_s in parse_float_list(args.cuts):
            for offset in (-3, -2, -1, 0, 1, 2, 3):
                targets.append((f"cut_{cut_s:.2f}_f{offset:+d}", max(0.0, cut_s + offset * frame_step)))
        for peak_s in parse_float_list(args.text_peaks):
            for step in range(4):
                targets.append((f"text_{peak_s:.2f}_{step}", max(0.0, peak_s + step * 0.25)))
        if targets:
            extracted_frames = extract_review_frames(args.video, out_dir / "frames", targets, probe["fps"])

    json_payload = {
        "probe": probe,
        "black_events": black_events,
        "silent_freezes": silent_freezes,
        "loudness": loudness,
        "issues": issues,
        "extracted_frames": extracted_frames,
        "hard_fail_count": sum(1 for i in issues if i["severity"] == "FAIL"),
        "warn_count": sum(1 for i in issues if i["severity"] == "WARN"),
    }
    json_path = out_dir / "tech_qc_report.json"
    md_path = out_dir / "tech_qc_report.md"
    json_path.write_text(json.dumps(json_payload, ensure_ascii=False, indent=2), encoding="utf-8")
    md_path.write_text(
        build_markdown_report(probe, black_events, silent_freezes, loudness, issues, args.channel, extracted_frames),
        encoding="utf-8",
    )

    print(json.dumps({"ok": json_payload["hard_fail_count"] == 0, "json": str(json_path), "md": str(md_path), "hard_fail_count": json_payload["hard_fail_count"], "warn_count": json_payload["warn_count"]}, ensure_ascii=False))
    return 0 if json_payload["hard_fail_count"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
