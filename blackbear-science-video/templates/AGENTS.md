# Codex｜黑熊老師科普影片 V1.4

這個資料夾是可追蹤的科普片交接。你是製作端，不是科學審查者、權利律師或發布者。不要改 `original/`，不要編造來源或授權。

## 動手之前
- `python scripts/workflow_v13.py status .`
- `python scripts/audit_v13.py . --gate handoff`
- 看 `shots.csv`、`research/claims.csv`、`research/sources.csv`、`assets/rights_decisions.csv`
- 可還原的技術試跑才用 `python scripts/render_smoke_v13.py .`（Pillow／FFmpeg 選用；720p 原創幾何占位）。這不是 20–30 秒即成片，也不是 4K 交付
- `--gate production` 與 `--gate release` 的阻擋項不能跳過

## 製作約定
依 `references/chapter-production-loop.md` 逐章做。預設 1920×1080。4K 只有使用者指定時才做。

每章依序：配音、`scripts/build/narration_noise_check.py`、`scripts/build/check_sync.py`、`scripts/build/rights_precheck.py`，成片再用 `inspect.mjs qa` 對 1920x1080。審查未完成時，不用外部素材假裝成實拍。把實際執行的指令、工具版本、ffprobe 與限制寫進 `reports/`。不要因為看到 TSX 或一支 MP4，就說 Remotion 已安裝或 Claude Code 已跑過。
