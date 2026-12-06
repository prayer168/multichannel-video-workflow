# Claude Code｜黑熊老師科普影片 V1.4

## 範圍
你是接到已簽核前製的工程製作端。不要改寫使用者核定的腳本，不要改 `original/`，不要自己簽科學或授權。交接檢查通過，不表示 production／release 已通過。

V1.3 的範本曾把第一個任務寫成 20–30 秒、4K。V1.4 起正式成片是 1920×1080 的逐章循環。短片只留不可發布的技術煙霧測試。

## 先做
1. `python scripts/workflow_v13.py status .`
2. `python scripts/audit_v13.py . --gate handoff`
3. 看 `project_manifest.json` 的 `timing_source`、`workflow_state.json`、`shots.csv`、`research/`、`assets/` 與 `reports/`。
4. 若只要離線、不可發布的技術檢查：`python scripts/render_smoke_v13.py .`（需要 Pillow 與 FFmpeg；720p 原創幾何，不是成片）。
5. 使用已清權利的正式素材前，`python scripts/audit_v13.py . --gate production` 必須通過；建議公開前，`--gate release` 必須通過。

## 逐章循環
每一章做完才進下一章：

1. 配音（聲線依倉庫 `references/fixed-settings.md`；要黑熊老師核准後才正式配）
2. `scripts/build/narration_noise_check.py`：摩擦／爆音與句中換氣／擦聲都是 0 處
3. 逐字時間，畫面跟旁白關鍵詞一起動
4. `scripts/build/check_sync.py` 對時
5. `scripts/build/rights_precheck.py` 做 T0／T1／T2 預審
6. 抽格看畫面沒有長段留白
7. 整片完成後跑 `inspect.mjs qa`，尺寸用 1920×1080

配音實測後若要重算鏡長，用 `python scripts/workflow_v13.py retime . --csv 鏡長.csv --note "配音後重算"`。這不會改 `original/`。分鏡若已簽核，接著用 `revise` 留下原因、審查者與修改前後的雜湊。

## 要交的紀錄
- 成片 MP4、SRT、逐字稿、權利紀錄、上架文案
- `reports/engineering_runlog.md`：實際下過的指令與失敗
- 工具沒裝就照實寫，不要說已經跑過
