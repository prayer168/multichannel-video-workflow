# BlackBear V1.4 workflow and gate contract

## V1.4 修訂重簽（建議 #15）

階段簽核後，前製檔的雜湊被記住。改了 brief、腳本、風格、分鏡、事實審查或交接說明，交接檢查會以 `PHASE_EVIDENCE_DRIFT` 擋住。這是故意的。

重簽單一階段，不要另開專案：

```bash
python scripts/workflow_v13.py revise PROJECT --stage B --evidence script/script.md --reason "修正一處數字" --reviewer "黑熊老師"
```

紀錄寫進 `workflow_state.json` 的 `audit_log`，並附加到 `state/revisions.jsonl`。內容含修訂原因、審查者、修改前雜湊、修改後雜湊。後續已完成階段改為 `NEEDS_RECHECK`，交接在重檢完成前維持 BLOCKED。`complete` 不能拿來覆蓋已簽核的階段。

`original/` 仍由 `reports/original_sha256.txt` 鎖住。檢查點還原不會刪除 `state/revisions.jsonl`；若還原後的狀態與紀錄不一致，檢查會擋住。

## V1.4 警告（不升為 BLOCKER）

`audit_v13.py --gate handoff` 對一般專案另報這些 WARNING：旁白空白、單鏡超過 8 秒、語速不在 270–310 字／分、總字數與 290 字／分的估算偏差超過 10%、`chapter` 空白或長片章節過少。舊專案沒有新欄位時不因缺欄被擋。

`init --channel blackbear-science` 預設 1920×1080、990000 毫秒，並寫 `script/chapter_outline.md`。科學與幽默比例讀 `profiles/blackbear-science.md`。

# V1.3 contract（以下保留）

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
