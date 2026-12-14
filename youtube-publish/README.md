# youtube-publish v1.0.0

**YouTube 主片、Shorts、Facebook Reels 與 LINE 批次上架子技能（`multichannel-video-workflow`）**

將正式影片、文案、縮圖與字幕發布至「黑熊老師的自然教室」或「AI 觀測站（AI Watch）」頻道，預設支援 1 支主影片＋3 支 Shorts 排程、置頂留言、Facebook 宣傳貼文與 Reels 排程及 LINE 分享。

## 核心特色
- 嚴格核對目標頻道與可見度，避免跨頻道誤發
- 標準批次排程：主片當天公開，Shorts 01–03 依台灣時間連續三天 20:00 依序公開
- 內建 `scripts/preflight.py` 上架前預檢與發佈清冊範本

## 目錄結構
```text
youtube-publish/
├── SKILL.md
├── README.md
├── VERSION
├── agents/
├── assets/
├── references/
└── scripts/
```
