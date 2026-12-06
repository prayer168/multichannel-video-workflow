# C3 交接｜黑熊老師科普影片 V1.4

這是可搬到其他工具的科普前製包。`handoff` 檢查結構是否齊；`production` 與 `release` 還要另外的科學、權利與成片簽核。

```bash
python scripts/workflow_v13.py status .
python scripts/audit_v13.py . --gate handoff
python scripts/audit_v13.py . --gate production
```

權利或科學審查還沒完成時，前兩道不該被當成可以公開。離線、不可發布的技術檢查（選擇性，需要 Pillow 與 FFmpeg）：`python scripts/render_smoke_v13.py .`。不要改寫 `original/` 裡已核定的腳本。製作端讀 `CLAUDE.md` 或 `AGENTS.md`。正式成片是 1920×1080 的逐章循環，不是 4K 預設。

前製檔若在簽核後修改，用 `workflow_v13.py revise` 留下原因、審查者與修改前後的雜湊，並重檢後續階段。
