# motion-explainer-workflow v0.10.0

**動態圖文解說影片製作子技能（`multichannel-video-workflow`）**

於旁白定稿後，將「黑熊老師的自然教室」或「AI 觀測站」影片製作為動態圖文（紙張畫布與虛擬攝影機、卡片標註動效、資訊圖表、逐格揭示），並透過 Remotion 或 HyperFrames 渲染輸出。

## 核心特色
- **旁白逐字時間同步**：以句 ID 與旁白原詞（`S03@詞`）驅動 SVG 動畫元件，不寫死秒數
- **三停點審核機制**：需求確認 → 風格幀 → 匯出前，確保品質與實證比例
- **整合多元動效工具鏈**：支援 Motion Showreel、mv-director、huashu-art-motion 與成片硬指標驗收

## 目錄結構
```text
motion-explainer-workflow/
├── SKILL.md
├── README.md
├── VERSION
├── references/
├── scripts/
└── template/
```
