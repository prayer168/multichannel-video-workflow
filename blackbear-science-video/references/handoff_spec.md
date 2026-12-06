# C3 製片包契約 v1.0

## Standard structure
```
project_slug/
  README.md
  CLAUDE.md
  AGENTS.md
  TASKS.md
  project_manifest.json
  CHANGELOG.md
  outline.md
  script.md
  visual_bible.md
  shots.csv
  qa_report.md
  research/sources.csv
  research/claims.csv
  assets/asset_register.csv
  prompts/shot_prompts.md
  production/render_spec.md
  production/acceptance.md
```

## Required CSVs
`sources.csv`: source_id,title,author_or_org,published_date,url,source_type,accessed_date,verification_status,notes
`claims.csv`: claim_id,claim_text,source_ids,evidence_level,scientific_guardrail,review_status。選用 `confidence_wording`（機構原始的信心用語，例如「中等信心認為不會在 2100 年前突然崩潰」）。沒有這一欄的舊檔仍可通過檢查；有填時，主張句要保留這個方向。
`shots.csv`: shot_id,chapter,start_ms,end_ms,duration_ms,visual_type,visual_description,camera_movement,narration,onscreen_text,audio_sfx,claim_ids,source_ids,asset_ids,rights_status,prompt_zh,prompt_en,priority,status。選用 `speaker`、`beat_id`、`retention_device`、`sync_keyword`、`footage_kind`（真實或示意）。缺欄不擋舊專案。
`asset_register.csv`: asset_id,asset_type,origin_url,author,license,license_evidence,attribution_required,usage_scope,local_path,rights_status,notes
`rights_decisions.csv` 核心欄：asset_id,asset_file,sha256,origin,license_evidence,commercial_use,decision,reviewer,review_date。選用 `tier`、`attribution_required`、`modifications`。T0／T1 的 reviewer 可以是「自動預審（分級規則 v1，使用者授權）」。T2 不要用這句自動審查者。

### License statuses
`CLEARED`, `PENDING`, `BLOCKED`, `ORIGINAL` (經核驗自行創作)；使用者聲稱授權不等於授權文件已核實。`PENDING`/`BLOCKED` 的素材不得用於正式公開版。

## Timing
- All start_ms/end_ms integers; start_ms >=0, end_ms > start_ms; duration_ms=end_ms-start_ms.
- Shots sorted and contiguous, no overlaps or gaps unless explicitly represented as shots.
- Sum equals manifest `target_duration_ms`; if runtime intentionally flexible, revise manifest with recorded approval.
- manifest 可有選用欄 `timing_source`：`planned`（C2 規劃估算）或 `tts_actual`（配音後實測）。舊檔沒有這欄時，視同 `planned`，不因此擋關。
- D 階段可用 `workflow_v13.py retime` 依鏡長表重算時間、改 `target_duration_ms` 並寫 `reports/timing_recalc.json`。這個動作不改 `original/` 的雜湊鎖。分鏡若已簽核，重算後還要用 `revise` 留下原因、審查者與修改前後的雜湊，不能只改數字。
- fps 30 by default. Audio, subtitles and transitions must conform. 自然教室成片為 1920×1080，不是 4K。

## Handoff gate
Ready for engineering preview: schemas/timing pass; placeholders are disclosed.
Ready for public final: all critical science claims checked; rights statuses cleared/original, no unresolved blocking item; separate human quality review.

## Examples
- 《仿生科技實驗室》：建立生物機制→工程模仿→應用限制的單元結構；勿把概念展示誤稱量產產品。
- 《尼莫點》：確認座標、最近陸地距離、ISS 比較之條件、航太器受控再入範圍，不得把概念化敘事當持續現況。
