# 工程任務（V1.4）

正式成片是逐章循環，解析度 1920×1080。20–30 秒、4K 只屬於不可發布的技術煙霧測試，不是交付規格。

- [ ] 讀 `project_manifest.json`、`shots.csv`、研究與權利表；有 `NEEDS_RECHECK` 或雜湊不符就先停
- [ ] 確認本機工具。不要印出金鑰
- [ ] 按章製作，不要一次渲染整支長片才做檢查
- [ ] 每章配音後跑 `scripts/build/narration_noise_check.py`：摩擦／爆音、句中換氣／擦聲都要 0 處，才做下一章
- [ ] 旁白與動畫對時跑 `scripts/build/check_sync.py`
- [ ] 素材跑 `scripts/build/rights_precheck.py`。T0／T1 可標「自動預審（分級規則 v1，使用者授權）」；T2 交給黑熊老師
- [ ] 成片跑 `node <Motion Showreel>/inspect.mjs qa`：1920×1080、音軌、−14±1.5 LUFS、真峰值 ≤ −1 dBTP
- [ ] 技術煙霧測試若要做，只用 `scripts/render_smoke_v13.py`（720p 原創幾何，不可發布）
- [ ] 寫出實際執行的指令、失敗與還不能做的事
