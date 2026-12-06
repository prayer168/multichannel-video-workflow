# 製作任務（逐章，1080p）

D 階段依倉庫的 `references/chapter-production-loop.md` 逐章做。預設成片是 1920×1080，不是 4K。只有使用者另行指定才做 4K。

- [ ] 讀 `project_manifest.json`、`shots.csv`、研究與權利表。`audit_v13.py --gate handoff` 不是 BLOCKED 才開始
- [ ] 有 `NEEDS_RECHECK` 的階段先重簽，不要帶著過期簽核做下一章
- [ ] 配音用 Achird。每章先跑 `scripts/build/narration_noise_check.py`（逐檔）與 `scripts/build/voice_stem_from_timing.py` 的整章人聲軌。「摩擦／爆音」與「句中換氣／擦聲」都是 0 處，才做下一章
- [ ] 用 `scripts/build/check_sync.py` 核對旁白與畫面。關鍵詞用 `sync_keyword`（唸到才動）
- [ ] 素材先跑 `scripts/build/rights_precheck.py`。T0／T1 可以標「自動預審（分級規則 v1，使用者授權）」。T2 例外送人決定
- [ ] 一章一章做 Remotion。畫面不留白，真實底圖加程式動態層
- [ ] 成片交付前跑 `node <S>/inspect.mjs qa <成片.mp4> --out <qa資料夾> --expect-size 1920x1080 --expect-fps <幀率> --expect-duration <秒> --audio required`。Shorts 用 1080x1920
- [ ] 字幕用 `scripts/build/subtitle_gap_check.py`。旁白時段空白超過 3 秒要說明
- [ ] 20–30 秒的技術煙霧片只當工具試跑，不是這一章的交付物，也不是成片
