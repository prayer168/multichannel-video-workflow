# hud3d — 立體科技 HUD 動畫工具

規則與流程見 [references/hud3d-motion.md](../../references/hud3d-motion.md)。

```bash
# 1. 建立專案（把本資料夾的 kit.js main.js index.html package.json 複製進去）
cp kit.js main.js index.html package.json <專案>/ && cp scenes.template.js <專案>/scenes.js
# 2. 旁白對時，產生 tl.json 與 narr.wav
ASR_SENSEVOICE_DIR=<模型資料夾> python align_narration.py 旁白資料.json 配音 <專案>
# 3. 截圖放進 <專案>/img/，寫好 scenes.js 後
cd <專案> && npm install && npm run build
# 4. 抽格看過再輸出
python capture.py <專案> stills S01 8
python capture.py <專案> render
# 5. 畫面文字關卡與混音
python check_screen_text.py <專案>/scenes.js
python mix.py <專案> --bgm lofi.wav --intro 片頭音訊.wav --outro outro.mp4
```

`examples/muse_2026-12-15_scenes.js` 是 11 幕完整範例，複製成專案的 `scenes.js` 並備妥 `img/` 與同一份旁白的 `tl.json` 才能執行。
