# Changelog

## 1.5.0 — 2026-12-14

科普逐鏡證據與影片查證關卡連動。保留原有流程。

## 1.4.0 — 2026-12-06

對應倉庫 2.45.0 與標竿長片計畫的建議編號。

- #1：B、C1、C2 必讀倉庫根目錄的長片節拍、頻道設定檔與風格指南。
- #6：`audit_v13.py` 新增旁白空白、單鏡超過 8 秒、總字數與時長偏差超過 10%、chapter 不足、語速超出 270–310 字／分。這些是 WARNING，不是 BLOCKER。
- #7：`shots.csv` 選用 `speaker`、`beat_id`、`retention_device`、`sync_keyword`、`reality_label`。缺欄的舊專案照樣通過。
- #8：manifest 選用 `timing_source`（`planned` 或 `tts_actual`）。`recalc-timing` 在不改 `original/` 與 `shots.csv` 的前提下記錄配音後時長。
- #9：接受 `自動預審（分級規則 v1，使用者授權）` 作為 T0／T1 審查者。T2 不可用這句充當審查者。`rights_decisions.csv` 選用 `tier`、`attribution_required`、`modifications`。
- #10：`templates/TASKS.md`、`templates/CLAUDE.md`、`CLAUDE_HANDOFF.md` 改為逐章循環，並引用擦聲、同步、權利預審與 `inspect.mjs qa`。預設 1920×1080，4K 不再是預設。
- #11：`init --channel blackbear-science` 使用 1080p、990000 毫秒，科學與幽默比例改讀頻道設定檔。
- #13：`claims.csv` 選用 `confidence_wording`。有填但主張沒有保留該用語時只警告。不改已公開影片。
- #15：`revise` 可重簽單一階段，記錄原因、審查者與修改前後雜湊；後續已簽核階段改為 `NEEDS_RECHECK`。靜默改檔仍擋下。

## 1.3.0 — 2026-11-23
- Added cross-topic project generator, stage-based state and evidence checks, checkpoints/restoration, ZIP integrity verifier and generic audit.
- Retained V1.1/V1.2 validators and strict Nemo 108-shot adapter.
- Ran new-topic A–C3 handoff, FFmpeg 20-second/600-frame original technical test and negative tests.
- External Claude Code/Codex and Remotion rendering **not executed in the supplied environment**; production/release stay BLOCKED until actual validation.

## 1.2.0
- Point Nemo bilingual prompts 16 retained + 92 added, science/rights reviews and CH01 27s FFmpeg placeholder.
