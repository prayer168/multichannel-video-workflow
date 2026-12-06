# BlackBear Science Video Skill V1.4.0

V1.4（2026-12-06）依黑熊老師同意的長片計畫更新：長片節拍必讀、修訂重簽、警告級旁白檢查、1080p 頻道預設。V1.3 的前製範圍與「未實測 Claude Code／Codex、D／E 不自動通過」仍然有效。詳見 `CHANGELOG.md` 與 `V13_TEST_REPORT.md`（該報告是 V1.3 的測試紀錄，沒有改寫）。

**Release scope:** stable science documentary **preproduction A–C3 + offline technical POC**. Claude Code/Codex external CLI execution and published video D/E approval remain unverified/blocked. See `V13_TEST_REPORT.md`.

## New features
- General `init` — creates independent topics, not tied to Point Nemo's 108 shots.
- Explicit A→B→C1→C2→C2.5→C3 workflow stage status and evidence signatures.
- Automatic checkpoints with SHA verification, dry-run recovery and explicit restore.
- Generic audits plus V1.2 Nemo source-protecting adapter.
- Self-contained handoff ZIP with SHA checks, verified after extraction.
- Offline all-original 720p technical video renderer (optional Pillow + FFmpeg).
- Independent Claude Code (`CLAUDE.md`) and Codex (`AGENTS.md`) contract templates.

## Quick start

```bash
python scripts/workflow_v13.py init ./new_project --slug new_project --title "你的科普主題" --channel blackbear-science
python scripts/workflow_v13.py status ./new_project
python scripts/audit_v13.py ./new_project --gate handoff
```

A brand new empty project correctly FAILS handoff until researched and populated. Preserve original approved files; don't invent factual proof, asset rights, external tool execution or release authority. See `INSTALL.md` and `references/v13_workflow.md`.
