# C3 交接 — 黑熊老師科普影片 V1.4

這是可跨工具攜帶的科普片前製包。`handoff` 關卡只查結構是否齊；`production` 與 `release` 還要另外的科學、權利與成片核可。

```bash
python scripts/workflow_v13.py status .
python scripts/audit_v13.py . --gate handoff
python scripts/audit_v13.py . --gate production
```

權利或科學審查還沒完成時，前兩道可以是 PASS_WITH_WARNINGS，production 會被擋下。離線、不可公開的技術試跑（需要 Pillow 與 FFmpeg）才用 `python scripts/render_smoke_v13.py .`。

不要改 `original/`。前製檔若在簽核後要改，用 `revise` 寫明原因與審查者，不要另開新專案，也不要只改檔不留紀錄。製作步驟見 `CLAUDE.md` 或 `AGENTS.md`。預設成片是 1920×1080，逐章做，不是 4K。
