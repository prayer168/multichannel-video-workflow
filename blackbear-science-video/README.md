# BlackBear Science Video Skill V1.5.0

1.5.0（2026-12-14） 科普逐鏡證據與影片查證關卡連動。新前製按 [影片驗證](../references/verify-video.md) 使用父技能 scripts/verify_video.py --science-project 綁定查證結果。沿用逐鏡與權利審核，修改研究、腳本或鏡表後重驗。獨立安裝缺相依時報未測，不推定已批准。

**Release scope:** stable science documentary **preproduction A–C3 + offline technical POC**. Claude Code/Codex external CLI execution and published video D/E approval remain unverified/blocked. See `V13_TEST_REPORT.md`.

## V1.4
- `init --channel blackbear-science`：1080p、16:30，比例讀頻道設定檔。
- `revise`：重簽單一階段，後續階段標成需要重檢。靜默改檔仍擋下。
- 旁白、鏡長、語速、章節、信心用語的新檢查只作警告。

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

自然教室長片用 `--channel blackbear-science`（1080p、16:30）。已簽核後要改檔，用 `revise`，見 `SKILL.md`。

A brand new empty project correctly FAILS handoff until researched and populated. Preserve original approved files; don't invent factual proof, asset rights, external tool execution or release authority. See `INSTALL.md` and `references/v13_workflow.md`.
