# evidence-kit：證據角標、資料地圖冷開場、一手證據筆圈

規格：`../../../references/data-map-and-evidence-hud.md`。2026-12-19 三段樣片經使用者看過核可（三停點第 ② 停）。

| 檔案 | 內容 |
|---|---|
| `components.mjs` | `drawEvidenceHUD`（左上性質＋機構、右上編號＋說明＋進度點，換鏡只換字）、`drawDataCard`（左下計算／資料卡）、`drawPaw`（小熊掌固定版位）、`penEllipsePath`＋`strokePartial`（手繪筆圈） |
| `render.mjs` | 逐格呼叫 `draw(ctx, t)`，原始 RGBA 直接送 ffmpeg 編 H.264；`--stills` 只出指定秒數靜幀 |
| `samples/sample1_evidence_hud.mjs` | NASA/SDO 近日點 → 遠日點，證據角標＋計算卡（10 秒） |
| `samples/sample2_data_map.mjs` | 資料地圖冷開場 overlay 版型：真實大小臺灣沿大圓飛到澳洲，等面積投影、球面面積比 214（8 秒） |
| `samples/sample3_source_pen.mjs` | 中央氣象署氣候月平均截圖，推近臺北列、筆圈 1 月與 7 月、標出相差 13.5°C（8 秒） |
| `CREDITS_samples.md` | 樣片素材授權與修改紀錄 |

## 用法

```
cd motion-explainer-workflow/template/science-components/evidence-kit
npm install
set ASSETS=<素材資料夾>   (PowerShell：$env:ASSETS="<素材資料夾>")
node samples/sample1_evidence_hud.mjs --stills   # 先看靜幀
node samples/sample1_evidence_hud.mjs            # 輸出 out/樣片1_證據角標.mp4
```

- 需要 ffmpeg 在 PATH 上；字型需要 Noto Sans CJK 或 Noto Sans TC（Regular／Medium／Bold），找不到時設 `FONT_DIR`。
- 樣片素材在使用者雲端硬碟〈地球離太陽最近為什麼是冬天〉專案（SDO 影像、氣象署截圖）與 `assets/common/paw/`；`cwa_monthlymean_nocursor.png` 是去掉滑鼠游標的版本，連同 mp4 放在 `黑熊老師的自然教室\元件樣片_20261219\`。素材不收進 repo。
- 正式片：觸發時間改用旁白落點（`S03@詞`，見 `references/narration-sync-components.md`），角標文字從專案 `sources.json` 讀，不手打。

## 已知限制（樣片當時）

- 資料地圖用 Natural Earth 向量底圖；正式片可換 NASA Blue Marble 衛星底圖，元件不用改。
- 氣象署截圖原檔 1568 px，推近 1.6 倍後字略軟；正式片用高解析度截圖。
- Natural Earth 1:50m 算出的臺灣面積 36,005 km²，比內政部 36,197 km² 少約 0.5%；正式片寫數字時改用官方面積重算。
