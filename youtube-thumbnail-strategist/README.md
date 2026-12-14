# youtube-thumbnail-strategist v2.0.0

**YouTube 縮圖、Shorts 封面與 Facebook 分享圖規劃生成子技能（`multichannel-video-workflow`）**

為「黑熊老師的自然教室」與「AI 觀測站」產出成片後每批 8 張完整視覺圖檔（主片 16:9 三款候選、三支 Shorts 9:16 封面、四張 Facebook 分享圖），依規範交由 Codex 調用 Images 2.6 生成並驗收。

## 核心特色
- **先選方向再生成**：先提出多組構圖與文案方向供選擇，再正式生圖
- **完整規格與驗收工具**：內含 `scripts/inspect_images.py` 與 `scripts/validate_manifest.py`
- **品牌設定檔整合**：依不同頻道風格套用對應視覺與字體規則

## 目錄結構
```text
youtube-thumbnail-strategist/
├── SKILL.md
├── README.md
├── VERSION
├── assets/
├── references/
└── scripts/
```
