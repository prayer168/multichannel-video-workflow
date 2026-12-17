# clay3d — 立體玩具故事風動畫工具（2.57.0）

規則與流程見 [references/character-quest-3d.md](../../references/character-quest-3d.md)。完整範例：`examples/handwarmer/`（《暖暖包不用搓》15 分 35 秒全部場景）。

```bash
P=<專案>/動畫; mkdir -p $P && cp -r lib.js chr.js kit2.js main.js index.html cap.py ev.py package.json img paw.png 開始渲染.bat $P/ && cp scenes.template.js $P/scenes.js
# 1 旁白檢查＋逐字時間（重複唸 0 處才往下）
python ../build/narration_repeat_check.py 旁白.wav 逐字稿.txt --model <paraformer 模型> --asr-out asr.json
python cue.py 逐字稿.txt asr.json $P/cue.json
# 2 寫 scenes.js → 打包 → 抽格看（st/*.jpg）
cd $P && npm install && npm run build && python cap.py sheet S01 8
# 3 音效落點（不用自己排）：產生 scenes.json、ev.json，再用 sfx.py 的音色混音（範例 examples/handwarmer/mix.py）
python ev.py
# 4 全片：放進 intro.mp4、outro.mp4、audio.m4a，整個資料夾給使用者，有顯示卡的電腦雙擊「開始渲染.bat」
```

| 檔案 | 內容 |
|---|---|
| `lib.js` | 渲染器、光、柔光後製、粒子、文字層 `el()`、固定種子亂數 |
| `chr.js` | 臉（眼、眉、嘴、腮紅、眨眼）、軟手腳、壓扁回彈、氧氣雙胞胎、鹽、火苗 |
| `kit2.js` | `studio` 布景、`camera` 運鏡、`play` 演技（情緒＋走位）、角色（暖暖包、鐵粉、水滴、食鹽、活性碳、蛭石、小黑熊、雲）、道具（手、車、樹、時鐘、夾鏈袋、溫度計）、`taiwan` 立體臺灣、`bigcard` 重點字卡、`q` 逐字時間 |
| `cap.py` | `stills`／`sheet` 抽格、`render` 全片（可中斷續跑、算完逐幕核對格數、接片頭片尾） |
| `ev.py`／`sfx.py` | 從畫面自動抓出「誰在何時出現、換表情」，配上有音高的可愛音效 |

情緒：idle wave cheer shock happy dance tired sad sleep think relax dizzy point pointL no squash proud cold hug smug sit angry。
