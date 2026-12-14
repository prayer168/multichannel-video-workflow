#!/usr/bin/env python3
"""
跨專案永久智能素材庫索引與檢索工具（Multichannel Video Workflow 2.51.0）

用途：
- 掃描已驗證的實拍、錄屏、地圖、動畫與音訊素材，建立可跨專案複用的 JSON 索引與離線 HTML 總覽。
- 與 rights-tiered-review.md（T0/T1/T2）及雙頻道（blackbear-science / ai-watch / shared）對接。
- 強制區分「尚未看過畫面（needs_description）」與「已實際檢視寫入畫面描述（ready）」，不抄檔名充當描述。

常用指令：
  python scripts/asset_library.py scan <素材資料夾> --index <library_index.json> --channel ai-watch --tier T0
  python scripts/asset_library.py annotate --index <library_index.json> --id <id> --desc "實際畫面描述" --tags "Codex,錄屏" --restrictions "含本機介面，僅教學示意"
  python scripts/asset_library.py search --index <library_index.json> "Codex"
  python scripts/asset_library.py html --index <library_index.json> --out <index.html>
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

VIDEO_EXTS = {".mp4", ".mov", ".webm", ".mkv"}
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".svg"}
AUDIO_EXTS = {".mp3", ".wav", ".m4a", ".ogg"}
ALL_EXTS = VIDEO_EXTS | IMAGE_EXTS | AUDIO_EXTS


def sha256_prefix(path: Path, length: int = 12) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()[:length]


def probe_media(path: Path) -> dict[str, Any]:
    ext = path.suffix.lower()
    if ext in VIDEO_EXTS:
        media_type = "video"
    elif ext in IMAGE_EXTS:
        media_type = "image"
    else:
        media_type = "audio"

    info: dict[str, Any] = {
        "media_type": media_type,
        "width": 0,
        "height": 0,
        "duration_s": 0.0,
    }
    if ext == ".svg":
        return info

    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-print_format",
        "json",
        "-show_format",
        "-show_streams",
        str(path),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", check=False)
    if res.returncode != 0:
        return info
    try:
        data = json.loads(res.stdout)
    except json.JSONDecodeError:
        return info
    v_stream = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), None)
    if v_stream:
        info["width"] = int(v_stream.get("width") or 0)
        info["height"] = int(v_stream.get("height") or 0)
    dur = data.get("format", {}).get("duration") or (v_stream or {}).get("duration")
    if dur:
        try:
            info["duration_s"] = round(float(dur), 2)
        except ValueError:
            pass
    return info


def load_index(index_path: Path) -> dict[str, Any]:
    if index_path.exists():
        return json.loads(index_path.read_text(encoding="utf-8"))
    return {"schema_version": "1.0", "updated_at": "", "assets": []}


def save_index(index_path: Path, data: dict[str, Any]) -> None:
    data["updated_at"] = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
    index_path.parent.mkdir(parents=True, exist_ok=True)
    index_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def cmd_scan(args: argparse.Namespace) -> int:
    root = args.directory.resolve()
    if not root.exists():
        print(f"錯誤：找不到資料夾 {root}", file=sys.stderr)
        return 2

    data = load_index(args.index)
    by_path = {a["path"]: a for a in data["assets"]}
    added = 0
    updated = 0

    for p in sorted(root.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in ALL_EXTS:
            continue
        if any(part.startswith(".") or part in {"_backup", "_trash", "node_modules", "__pycache__"} for part in p.relative_to(root).parts):
            continue
        str_path = str(p.resolve())
        stat = p.stat()
        if str_path in by_path and by_path[str_path].get("size_bytes") == stat.st_size:
            continue

        meta = probe_media(p)
        digest = sha256_prefix(p)
        asset_id = f"{p.stem[:32]}-{digest}"
        existing = by_path.get(str_path)
        if existing:
            existing.update(
                {
                    "size_bytes": stat.st_size,
                    "sha256_prefix": digest,
                    "width": meta["width"],
                    "height": meta["height"],
                    "duration_s": meta["duration_s"],
                    "media_type": meta["media_type"],
                }
            )
            updated += 1
        else:
            record = {
                "id": asset_id,
                "filename": p.name,
                "path": str_path,
                "media_type": meta["media_type"],
                "width": meta["width"],
                "height": meta["height"],
                "duration_s": meta["duration_s"],
                "size_bytes": stat.st_size,
                "sha256_prefix": digest,
                "channel": args.channel,
                "rights_tier": args.tier,
                "license": "",
                "source_url": "",
                "description": "",
                "actions": "",
                "tags": [],
                "restrictions": [],
                "status": "needs_description",
            }
            data["assets"].append(record)
            by_path[str_path] = record
            added += 1

    save_index(args.index, data)
    print(json.dumps({"ok": True, "index": str(args.index), "added": added, "updated": updated, "total": len(data["assets"])}, ensure_ascii=False))
    return 0


def cmd_annotate(args: argparse.Namespace) -> int:
    data = load_index(args.index)
    target = next((a for a in data["assets"] if a["id"] == args.id or a["filename"] == args.id), None)
    if not target:
        print(f"錯誤：找不到素材 ID 或檔名 {args.id}", file=sys.stderr)
        return 2
    if args.desc is not None:
        target["description"] = args.desc.strip()
        if target["description"]:
            target["status"] = "ready"
    if args.actions is not None:
        target["actions"] = args.actions.strip()
    if args.tags is not None:
        target["tags"] = [t.strip() for t in args.tags.split(",") if t.strip()]
    if args.restrictions is not None:
        target["restrictions"] = [r.strip() for r in args.restrictions.split(";") if r.strip()]
    if args.tier is not None:
        target["rights_tier"] = args.tier
    if args.channel is not None:
        target["channel"] = args.channel
    if args.license is not None:
        target["license"] = args.license.strip()
    if args.source is not None:
        target["source_url"] = args.source.strip()

    save_index(args.index, data)
    print(json.dumps({"ok": True, "id": target["id"], "status": target["status"]}, ensure_ascii=False))
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    data = load_index(args.index)
    tokens = [t.lower() for t in args.query.split() if t.strip()]
    scored: list[tuple[int, dict[str, Any]]] = []
    for a in data["assets"]:
        if args.channel and a.get("channel") not in {args.channel, "shared"}:
            continue
        if args.type and a.get("media_type") != args.type:
            continue
        if args.tier and a.get("rights_tier") != args.tier:
            continue
        haystack = " ".join(
            [
                a.get("description", ""),
                a.get("actions", ""),
                " ".join(a.get("tags", [])),
                a.get("filename", ""),
                " ".join(a.get("restrictions", [])),
            ]
        ).lower()
        score = sum(2 if t in (a.get("description", "").lower() + " " + " ".join(a.get("tags", [])).lower()) else (1 if t in haystack else 0) for t in tokens)
        if not tokens or score > 0:
            scored.append((score, a))

    scored.sort(key=lambda x: (-x[0], x[1]["filename"]))
    results = [a for _, a in scored[: args.limit]]
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return 0
    if not results:
        print(f"查無符合「{args.query}」的素材。")
        return 0
    for idx, a in enumerate(results, start=1):
        dim = f"{a['width']}x{a['height']}" if a.get("width") else "-"
        dur = f"{a['duration_s']}s" if a.get("duration_s") else "-"
        desc = a.get("description") or "（待檢視畫面並補描述）"
        restr = f"｜限制：{'; '.join(a['restrictions'])}" if a.get("restrictions") else ""
        print(f"[{idx}] {a['media_type']} · {dur} · {dim} · {a['rights_tier']} · {a['channel']} · {desc}{restr}")
        print(f"    {a['path']}")
    return 0


def cmd_html(args: argparse.Namespace) -> int:
    data = load_index(args.index)
    cards = []
    for a in data["assets"]:
        tags_html = "".join(f'<span class="tag">{html.escape(t)}</span>' for t in a.get("tags", []))
        restr_html = (
            f'<div class="restr">限制：{html.escape("；".join(a["restrictions"]))}</div>'
            if a.get("restrictions")
            else ""
        )
        dim = f"{a['width']}×{a['height']}" if a.get("width") else "—"
        dur = f"{a['duration_s']} 秒" if a.get("duration_s") else "—"
        desc = html.escape(a.get("description") or "尚未寫入實際畫面描述（needs_description）")
        actions = f'<div class="meta">動作：{html.escape(a["actions"])}</div>' if a.get("actions") else ""
        search_blob = html.escape(
            " ".join([a.get("filename", ""), a.get("description", ""), a.get("actions", ""), " ".join(a.get("tags", [])), a.get("channel", ""), a.get("rights_tier", "")]).lower()
        )
        cards.append(
            f"""<article class="card" data-search="{search_blob}" data-channel="{html.escape(a.get('channel',''))}" data-type="{html.escape(a.get('media_type',''))}">
  <h3>{html.escape(a['filename'])}</h3>
  <div class="badges">
    <span class="badge type">{html.escape(a['media_type'])}</span>
    <span class="badge">{dim}</span>
    <span class="badge">{dur}</span>
    <span class="badge tier-{html.escape(a['rights_tier'])}">{html.escape(a['rights_tier'])}</span>
    <span class="badge">{html.escape(a['channel'])}</span>
    <span class="badge status-{html.escape(a['status'])}">{html.escape(a['status'])}</span>
  </div>
  <p class="desc">{desc}</p>
  {actions}
  <div class="tags">{tags_html}</div>
  {restr_html}
  <div class="path">{html.escape(a['path'])}</div>
</article>"""
        )

    page = f"""<!doctype html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>永久智能素材庫總覽</title>
<style>
  body {{ font-family: "Noto Sans TC", "Microsoft JhengHei", sans-serif; margin: 0; background: #f6f7f9; color: #1f2937; }}
  header {{ background: #111827; color: #fff; padding: 18px 24px; display: flex; flex-wrap: wrap; gap: 12px; align-items: center; justify-content: space-between; }}
  header h1 {{ margin: 0; font-size: 20px; }}
  .controls {{ display: flex; flex-wrap: wrap; gap: 8px; padding: 14px 24px; background: #fff; border-bottom: 1px solid #e5e7eb; position: sticky; top: 0; }}
  input, select {{ padding: 8px 12px; border: 1px solid #d1d5db; border-radius: 6px; font-size: 14px; }}
  input {{ min-width: 260px; flex: 1; }}
  main {{ padding: 20px 24px; display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 16px; }}
  .card {{ background: #fff; border: 1px solid #e5e7eb; border-radius: 10px; padding: 16px; display: flex; flex-direction: column; gap: 8px; }}
  .card h3 {{ margin: 0; font-size: 15px; word-break: break-all; }}
  .badges {{ display: flex; flex-wrap: wrap; gap: 6px; }}
  .badge {{ font-size: 12px; padding: 2px 8px; border-radius: 999px; background: #edf2f7; color: #374151; }}
  .tier-T0 {{ background: #dcfce7; color: #166534; }}
  .tier-T1 {{ background: #dbeafe; color: #1e40af; }}
  .tier-T2 {{ background: #fef3c7; color: #92400e; }}
  .status-needs_description {{ background: #fee2e2; color: #991b1b; }}
  .desc {{ margin: 4px 0; font-size: 14px; line-height: 1.5; }}
  .meta {{ font-size: 13px; color: #4b5563; }}
  .tags {{ display: flex; flex-wrap: wrap; gap: 6px; }}
  .tag {{ font-size: 12px; background: #f3f4f6; padding: 2px 6px; border-radius: 4px; color: #374151; }}
  .restr {{ font-size: 12px; background: #fffbeb; border-left: 3px solid #f59e0b; padding: 6px 8px; color: #92400e; }}
  .path {{ font-size: 11px; color: #6b7280; word-break: break-all; margin-top: auto; }}
</style>
</head>
<body>
<header>
  <h1>永久智能素材庫（共 {len(data['assets'])} 筆）</h1>
  <div>更新時間：{html.escape(data.get('updated_at',''))}</div>
</header>
<div class="controls">
  <input id="q" type="search" placeholder="搜尋畫面描述、標籤、檔名或限制…" />
  <select id="ch">
    <option value="">全部頻道</option>
    <option value="blackbear-science">黑熊老師的自然教室</option>
    <option value="ai-watch">AI 觀測站</option>
    <option value="shared">雙頻道共用</option>
  </select>
  <select id="tp">
    <option value="">全部類型</option>
    <option value="video">影片</option>
    <option value="image">圖片</option>
    <option value="audio">音訊</option>
  </select>
</div>
<main id="grid">
{"".join(cards)}
</main>
<script>
  const q = document.getElementById('q'), ch = document.getElementById('ch'), tp = document.getElementById('tp');
  const cards = Array.from(document.querySelectorAll('.card'));
  function filter() {{
    const kw = q.value.trim().toLowerCase();
    const c = ch.value, t = tp.value;
    cards.forEach(el => {{
      const okKw = !kw || el.dataset.search.includes(kw);
      const okCh = !c || el.dataset.channel === c || el.dataset.channel === 'shared';
      const okTp = !t || el.dataset.type === t;
      el.style.display = (okKw && okCh && okTp) ? '' : 'none';
    }});
  }}
  [q, ch, tp].forEach(el => el.addEventListener('input', filter));
</script>
</body>
</html>
"""
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(page, encoding="utf-8")
    print(json.dumps({"ok": True, "html": str(args.out), "count": len(data["assets"])}, ensure_ascii=False))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="跨專案永久智能素材庫索引與檢索工具")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_scan = sub.add_parser("scan", help="掃描資料夾並更新素材索引 JSON")
    p_scan.add_argument("directory", type=Path)
    p_scan.add_argument("--index", type=Path, required=True)
    p_scan.add_argument("--channel", choices=["blackbear-science", "ai-watch", "shared"], default="shared")
    p_scan.add_argument("--tier", choices=["T0", "T1", "T2"], default="T1")
    p_scan.set_defaults(func=cmd_scan)

    p_ann = sub.add_parser("annotate", help="為指定素材補上實際畫面描述、標籤與使用限制")
    p_ann.add_argument("--index", type=Path, required=True)
    p_ann.add_argument("--id", required=True, help="素材 id 或檔名")
    p_ann.add_argument("--desc", default=None)
    p_ann.add_argument("--actions", default=None)
    p_ann.add_argument("--tags", default=None, help="以逗號分隔")
    p_ann.add_argument("--restrictions", default=None, help="以分號分隔")
    p_ann.add_argument("--tier", choices=["T0", "T1", "T2"], default=None)
    p_ann.add_argument("--channel", choices=["blackbear-science", "ai-watch", "shared"], default=None)
    p_ann.add_argument("--license", default=None)
    p_ann.add_argument("--source", default=None)
    p_ann.set_defaults(func=cmd_annotate)

    p_search = sub.add_parser("search", help="以關鍵字檢索永久素材庫")
    p_search.add_argument("--index", type=Path, required=True)
    p_search.add_argument("query", nargs="?", default="")
    p_search.add_argument("--channel", choices=["blackbear-science", "ai-watch", "shared"], default=None)
    p_search.add_argument("--type", choices=["video", "image", "audio"], default=None)
    p_search.add_argument("--tier", choices=["T0", "T1", "T2"], default=None)
    p_search.add_argument("--limit", type=int, default=10)
    p_search.add_argument("--json", action="store_true")
    p_search.set_defaults(func=cmd_search)

    p_html = sub.add_parser("html", help="由索引 JSON 產出離線可篩選 HTML 總覽頁")
    p_html.add_argument("--index", type=Path, required=True)
    p_html.add_argument("--out", type=Path, required=True)
    p_html.set_defaults(func=cmd_html)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
