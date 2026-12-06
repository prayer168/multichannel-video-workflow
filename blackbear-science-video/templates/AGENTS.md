# Codex｜黑熊老師科普影片 V1.4

這個資料夾是可追蹤的科普影片交接包。你是工程端，不是科學審查、權利律師或發布者。不要改 `original/`，不要編造來源或授權。

V1.3 曾要求先做 20–30 秒技術序列。V1.4 起正式成片改為 1920×1080 逐章循環；20–30 秒與 4K 不是交付規格。

## 動工前
- `python scripts/workflow_v13.py status .`
- `python scripts/audit_v13.py . --gate handoff`
- 看 `shots.csv`、`research/claims.csv`、`research/sources.csv`、`assets/rights_decisions.csv`。
- 不可發布的技術檢查才用 `python scripts/render_smoke_v13.py .`（720p 原創幾何）。
- `--gate production` 與 `--gate release` 的阻擋項要當成必須處理。

## 製作
按章做：配音後以 `scripts/build/narration_noise_check.py` 確認擦聲為 0，再用 `scripts/build/check_sync.py` 對時，並用 `scripts/build/rights_precheck.py` 做權利預審。成片以 `inspect.mjs qa` 檢查 1920×1080。審查未完成時，不要把生成畫面說成真實紀錄。把實際指令、版本與限制寫進 `reports/`。
