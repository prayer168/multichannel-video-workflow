# Changelog

## 1.4.0 — 2026-12-06
黑熊老師同意依標竿長片報告修改。對應建議編號：

- #1：B、C1、C2 必讀 `references/longform-beat-sheet.md`、頻道設定檔與風格指南。
- #6：`audit_v13.py` 的旁白空白、單鏡超過 8 秒、語速、字數偏差、chapter 不足都是 WARNING，不是 BLOCKER。
- #7：`shots.csv` 選用 `speaker`、`beat_id`、`retention_device`、`sync_keyword`、`footage_kind`。
- #8：manifest 選用 `timing_source`；`retime` 重算鏡長並寫紀錄，不改 `original/`。
- #9：T0／T1 接受「自動預審（分級規則 v1，使用者授權）」；權利表選用 `tier`、`attribution_required`、`modifications`。
- #10：`templates/TASKS.md`、`templates/CLAUDE.md`、`templates/AGENTS.md`、`CLAUDE_HANDOFF.md` 改為 1080p 逐章循環。4K 與 20–30 秒改為技術煙霧測試的註記。
- #11：`init --channel blackbear-science` 預設 1080p、990000 ms、章節範本；科學與幽默比例改讀頻道設定檔。
- #13：`claims.csv` 選用 `confidence_wording`；有填時檢查主張句是否保留方向。沒有改已公開影片。
- #15：`revise` 可重簽單一階段，記錄原因、審查者、修改前後雜湊；後續階段標成 `NEEDS_RECHECK`。

## 1.3.0 — 2026-11-23
- Added cross-topic project generator, stage-based state and evidence checks, checkpoints/restoration, ZIP integrity verifier and generic audit.
- Retained V1.1/V1.2 validators and strict Nemo 108-shot adapter.
- Ran new-topic A–C3 handoff, FFmpeg 20-second/600-frame original technical test and negative tests.
- External Claude Code/Codex and Remotion rendering **not executed in the supplied environment**; production/release stay BLOCKED until actual validation.

## 1.2.0
- Point Nemo bilingual prompts 16 retained + 92 added, science/rights reviews and CH01 27s FFmpeg placeholder.
