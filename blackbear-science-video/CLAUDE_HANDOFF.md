# Claude Code 交接 — 黑熊老師科普影片技能 V1.4

## Scope and release boundary

這個目錄是 **V1.4 前製 A–C3**。它包含研究流程、腳本與分鏡交接、逐鏡證據與權利關卡、專案狀態／檢查點／還原、修訂重簽，以及本機 FFmpeg 占位。預設成片是 1920×1080。4K 不是預設。

**Not yet verified:** a live Claude Code/Codex agent session, Remotion runtime render in the target system, science editor signoff, or publish-ready output. Never claim these are passed without actual logs.

## Claude Code installation (Windows PowerShell)

From this repository root:

```powershell
$skillDir = Join-Path $HOME ".claude/skills/blackbear-science-video"
New-Item -ItemType Directory -Path $skillDir -Force | Out-Null
Copy-Item -Path ".\skills\blackbear-science-video\*" -Destination $skillDir -Recurse -Force
```

Or use project-local `.claude/skills/blackbear-science-video/` as supported by your Claude Code version. Keep `SKILL.md`, `scripts/`, `references/`, and `templates/` together.

## 第一個 Claude Code 任務

1. 讀 `SKILL.md`、`INSTALL.md`、`references/v13_workflow.md`，以及倉庫根目錄的 `references/chapter-production-loop.md`。V1.3 的封版測試報告仍在 `V13_TEST_REPORT.md`，那是歷史紀錄。
2. 回報 Python、Node、npm、FFmpeg、FFprobe、Remotion 的版本。不要自動安裝或購買。
3. 跑 `python scripts/workflow_v13.py --help`。試做一個用完即丟的新專案時，自然教室長片加 `--channel blackbear-science`。再依文件試 status、checkpoint、restore、revise、pack。
4. 若使用者另外提供私人的 `point_nemo_c3_v1_3.zip`，在技能目錄外解開，跑 `python scripts/audit_v13.py PATH_TO_NEMO --gate handoff`，並檢查原稿雜湊。不要改已公開的影片。
5. 正式製作逐章做：`scripts/build/narration_noise_check.py`、`scripts/build/check_sync.py`、`scripts/build/rights_precheck.py`，成片再用 `inspect.mjs qa` 對 1920x1080。20–30 秒煙霧片只是工具試跑。
6. 寫 `runlog.md`、`qa_results.json`、`remaining_gaps.md`。不要改已有的尼莫點腳本或分鏡，也不要改科學與權利簽核。

## Safety and production gates

- `handoff`: may be PASS_WITH_WARNINGS as an engineering transfer.
- `production`: blocked until per-shot scientific reviews and rights decision proofs are approved by a named reviewer.
- `release`: blocked until editorial, license, output, captions, credits and final review are documented.
- Never publish fabricated scientific claims, real-location-looking AI footage as documentary reality, or unlicensed media.

## Repository placement

This V1.3 Skill is stored in an independent subdirectory to avoid replacing the existing unrelated video-from-photos root `SKILL.md`.

Source archive in ChatGPT (not in this repository): `blackbear_science_video_skill_v1_3.zip`.
Reference video project separately: `point_nemo_c3_v1_3.zip`.
