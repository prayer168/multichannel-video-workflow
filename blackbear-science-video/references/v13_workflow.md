# BlackBear V1.4 workflow and gate contract

V1.4 在 V1.3 的關卡上加三件事：長片節拍改由倉庫的 `references/longform-beat-sheet.md` 管；旁白空白、單鏡超過 8 秒、語速、章節與信心用語只作 WARNING；已簽核的階段用 `revise` 重簽，不另開新專案。

## 修訂重簽
`complete` 之後若改了該階段的前製檔，交接會因雜湊不符擋下。不要另開 r2、r3。改用：

```bash
python scripts/workflow_v13.py revise PROJECT --stage B --evidence script/script.md --reason "修正一個數字" --reviewer "黑熊老師"
```

指令會留下修訂原因、審查者、修改前與修改後的雜湊，寫進 `state/phase_revisions.jsonl`，並只追加、不覆寫舊紀錄。內容有改的話，後面已簽核的階段改成 `NEEDS_RECHECK`。那些階段要依序重簽；內容沒改就在原因寫明「下游重檢，內容未改」。只改檔、不重簽，仍然擋下。

自然教室長片用 `init --channel blackbear-science`（1080p、990000 ms、比例讀頻道設定檔）。不帶 `--channel` 時仍是 20 秒、3840×2160，給舊的通用範例。

## Minimal stage evidence
- A: `research/brief.md` plus `research/sources.csv` / `research/claims.csv`
- B: `script/script.md` (approved or preserved; do not erase an existing B original)
- C1: `visual/style_bible.md`
- C2: `shots.csv`, integer `start_ms/end_ms/duration_ms`, bilingual `prompt_zh/prompt_en`, IDs linked
- C2_5: `research/fact_review.csv` + `assets/rights_decisions.csv`
- C3: `README_Handoff.md`, `CLAUDE.md`, `AGENTS.md`, integrity-verifiable ZIP
- D: rendered production movie and independent production evidence (requires `production` gate PASS)
- E: signed release evidence + all QC passed (requires `release` gate PASS)

Completion marks a file present, time-ordered, hash-tracked preproduction artifact; it does not silently imply license or scientific expert approval. The CLI refuses phase skipping and provides explicit checkpoint restore. Original source folders are read-only.

## Gate meaning
- `handoff`: validates schema, timeline, SHA lock, reference integrity, prompt completeness and saved phase-evidence hashes. Missing formal scientific approvals/media rights can be **warnings**.
- `poc`: checks suitable technical test artifacts. For legacy Nemo includes the original C1/27s four-shot POC range check.
- `production`: additionally requires all fact and media rights to be signed off. For legacy projects V1.2 gate remains authoritative.
- `release`: additionally needs independent output, subtitle, sound timing, science and rights checks.

All reports are JSON + Markdown in `reports/v13_<gate>`. Audit is deterministic/offline; a topic URL appearing in a registry never establishes its scientific truth or license terms.

## Important compatibility notes
The V1.2 Point Nemo package is an explicit **legacy adapter** because its 108-shot structure is user-approved. The V1.3 generic workflow supports other topics and shot counts; it does not hardcode 108 in generic mode. Do not migrate original script into auto-generated text.

## Implementation and security limitations
- Checkpoints capture derivative text files and small documents; not large video render files, API secrets or original footage.
- Recovery validates stored SHA and original lock; it produces a dry-run first; `--apply` is explicit.
- Local SHA proves change detection versus a stored baseline, not external notarization. Backup/version-control originals separately.
- ffmpeg smoke has no narration or licensed assets, hence never satisfies D or E.
- External agent execution evidence should record exact `claude` / `codex` CLI version, commands, dependency installation result, render hash and responsible reviewer.
