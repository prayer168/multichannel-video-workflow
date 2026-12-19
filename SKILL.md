---
name: multichannel-video-workflow
metadata:
  version: 2.59.1
description: 整合 Verify Content 逐鏡查證與八關驗收。 規劃、製作及上架「黑熊老師的自然教室」與「AI 觀測站」影片，涵蓋選題、查證、腳本、分鏡、配音、剪輯及上架文案。Claude Code 交付成片和文案；Codex 上架時製作縮圖、Shorts 封面與分享圖。依需求路由科普紀錄片、動態圖文、影片剪輯、縮圖和發布子技能。
---

每次製片依 [跨頻道驗證](references/verify-video.md) 自動調用 Verify Content，沿用既有固定設定、審片與發布權限。

# 多頻道影片企劃與製作技能

目前版本：2.59.1（2026-12-19）。**證據角標等三個元件實作並核可**：`motion-explainer-workflow/template/science-components/evidence-kit/`（0.11.1），三段樣片經使用者看過核可。前一版 2.59.0（2026-12-19）：**證據前置與爆款科普手法**：依 2026-12-19 拆解七支高流量科普片（`references/seven-video-viral-science-analysis.md`），於 `references/science-storytelling-playbook.md` 新增 S5 任務倒數驚險型、證據角標系統、資料地圖冷開場、一手證據直出；`references/longform-beat-sheet.md` 加 10–12 分鐘短版節拍（實驗用）；`references/seo.md` 加三種科普標題句型，英文配音音軌列為待評估；`motion-explainer-workflow` 0.11.0 新增三個元件規格（`references/data-map-and-evidence-hud.md`，元件待建）。前一版 2.58.2（2026-12-18）：**主影片縮圖三方案與標題互補規則**：於 `youtube-publish/SKILL.md`（v1.0.1）與 `youtube-thumbnail-strategist/references/strategy-and-scoring.md` 新增主影片 A/B/C 三款預設縮圖構圖骨架（方案 1 極端左右對比、方案 2 反直覺實測特寫、方案 3 主持人情緒＋破除迷思）及「標題 × 縮圖不重複」互補格式。前一版 2.58.1（2026-12-17）：**小熊掌列為兩頻道共用素材**：`assets/common/paw/`；AI Watch 立體玩具故事風的右下角改放小熊掌，不疊講課角色。前一版 2.58.0（2026-12-17）：**立體玩具角色素材庫**：新增 `references/character-library.md`，收錄使用者核可的 Q版《滑鼠放假》角色組（小滑、小手、小麥、聲音泡泡、畫面小相片、小黑熊）與《暖暖包不用搓》角色組，附程式 `scripts/clay3d/cast.js`、角色圖與約 17 秒完整演出範例；旁白檢查會抓語音自己加的贅字。前一版 2.57.1（2026-12-17）：**立體玩具風直式 Shorts**：`scripts/clay3d/vertical/` 用主片 3D 場景重新取景成直式，不裁切橫片；補上架實務（換片、縮圖、分頁休眠）。前一版 2.57.0（2026-12-17）：**立體玩具故事風原始程式與兩道成片關卡**：把《暖暖包不用搓》的角色動畫引擎與全部 47 幕收進 `scripts/clay3d/`；新增 `narration_repeat_check.py`（抓配音重複唸、唸錯）與 `subs_phrase.py`（字幕照詞語斷行並檢查），兩道都過才可交付。前一版 2.56.0（2026-12-17）：**立體玩具故事風**（`references/character-quest-3d.md`）：主題化為立體玩具主角闖關，兩頻道共用，AI Watch 編號 AW-4；依使用者指定，新影片選風格時優先列入候選。前一版 2.55.0（2026-12-16）：**四風格視覺矩陣擴充**：依四支高表現影片實證拆解，新增 `references/ai-watch-visual-styles.md`——AI 觀測站於深色「立體科技 HUD」（AW-1）外，補齊「清透工作檯實戰風」（AW-2：亮色文件樹＋紅綠 Diff 批註＋實測倍速膠囊＋3D 隱喻過場）與「暖米白雜誌榜單風」（AW-3：暖米白紙底＋立體紅字排名轉場＋頂部固定進度／星數抬頭＋單工具單隱喻＋中段里程碑卡）；同步擴充 `references/science-storytelling-playbook.md`，為自然教室新增「迷思翻案檔案模式」（膠捲劃線卡＋檔案座標抬頭＋側視／俯視雙視角動態圖解與實測進度條＋雙線索交叉驗證）與「純淨全幅紀錄片模式」（15–22 分鐘長片零 UI 雜訊留白與五層地理尺度推進）。前一版 2.54.1（2026-12-16）：**清除配音結尾爆音（必做）**：Gemini 音檔尾端的「AI 產生」標記會被當成聲音播成滿刻度爆音；產生端、檢查工具與混音三處都會擋，規則見 `references/fixed-settings.md` 第一節。2.54.0（2026-12-15）：**立體科技 HUD 動態影片**（`references/hud3d-motion.md`、`scripts/hud3d/`）。2.53.0：**科普高留存敘事與視覺升級**（`references/science-storytelling-playbook.md`、S1–S4 與 T1–T4）。2.52.0（2026-12-14）：影片八關查證。2.51.0 **6+1 視角審片＋紅綠燈改片＋永久智能素材庫＋品味沉澱**（`scripts/build/tech_qc.py`、`scripts/asset_library.py`）。2.50.0（2026-12-11）：**一律不用短網址**。2.49.1～2.46.0 規則與完整版本歷史保留在 `CHANGELOG.md`，本檔只留現行規則。

已核定片尾：AI Watch 四種主題片尾與自然教室熊掌片尾的正式路徑、來源及核定範圍見 `assets/brand-approved/v1/README.md`。其他獨立品牌資產依各頻道設定檔判定，不由片尾核定推導。

本技能以案例式教學、生活化解釋、循序示範和清楚的觀眾成果為共用方法，並支援兩個彼此區隔的頻道：**黑熊老師的自然教室**與**AI 觀測站（AI Watch）**。本技能參考公開影片可觀察到的教學結構，不複製其他創作者的品牌素材、固定台詞或專屬視覺。

每個專案必須先選定一個頻道設定檔，並**一定先讀 `references/fixed-settings.md`**（使用者定案的固定設定，兩頻道通用，優先於頻道設定檔的品牌影音條文）。詳細規則在 `references/` 與 `profiles/`，需要時再讀取：
- `references/science-storytelling-playbook.md`：**科普高留存敘事與視覺製作手冊**（2.55.0；2.59.0 擴充）——五大科普敘事模型（S1–S5，S5 任務倒數驚險型）、反直覺數字日常尺度換算、全片視覺錨點母圖＋左上角章節進度膠囊、重大反轉極簡大字轉折卡、中段互動鉤子、10 秒懸念橋接結尾、誠實說明欄，以及兩種進階視覺模式（迷思翻案檔案模式／純淨全幅紀錄片模式），以及第八節證據角標系統、資料地圖冷開場、一手證據直出；自然教室科普企劃與腳本必讀
- `references/seven-video-viral-science-analysis.md`：**七支高流量科普片拆解**（2.59.0）——數據快照、逐片畫面觀察、可轉用與不採用的手法；選題、定敘事模型或想對標爆款時讀取
- `references/ai-watch-visual-styles.md`：**AI Watch 視覺風格手冊**（2.55.0）——AI 觀測站四大主力風格矩陣（AW-4 見 `references/character-quest-3d.md`；AW-1 深色立體科技 HUD／AW-2 清透工作檯實戰風／AW-3 暖米白雜誌榜單風），含雙軌錄屏與文件樹 Diff 批註、實測倍速膠囊、暖米白排名進度抬頭與單工具單隱喻分鏡規範；AI Watch 深度實戰或 Top N 盤點片必讀
- `scripts/build/narration_repeat_check.py`、`scripts/build/subs_phrase.py`：**所有影片必跑**（2.57.0）——前者比對聲音與逐字稿，找出重複唸、多唸與數字唸錯；後者產生並檢查字幕斷行
- `references/character-library.md`：**立體玩具角色素材庫**（2.58.0）——使用者核可的自有角色、呼叫方式、不可改的特徵、新增角色步驟；用立體玩具故事風、設計角色或請 Codex 做角色縮圖時必讀
- `references/character-quest-3d.md`：**立體玩具故事風**（2.56.0；2.57.0 補引擎 `scripts/clay3d/`、演技寫法、一鍵渲染與上架後改錯）——參考自有成片《暖暖包不用搓》：擬人主角、闖關結構、視覺規格、真實錄影放進玩具世界的方法、兩頻道右下角識別與驗收；新影片選風格時、或使用者要求暖暖包片風格時必讀
- `references/hud3d-motion.md`：**立體科技 HUD 動態影片**（2.54.0）——真實截圖取得與標註、畫面不寫「模擬／示意」時的誠實畫法、逐字對時、立體動畫引擎 `scripts/hud3d/`、抽格驗收與踩坑；AI Watch 選用 AW-1（工具、設定、資安、新聞題，或使用者要求深色科技感、絢麗、立體動畫）時必讀
- `references/science-animation-physics.md`：**科學動畫元件與物理原則驗證**（2.47.0）——旁白講到就演出、風流線／地球自轉與受光／3D 光錐／影子／寫實地形的正確畫法、`physics_checks.mjs` 自我測試、語音辨識分句對齊、Shorts 直式取景；所有科普影片製作與驗收必讀
- `references/finished-video-quality-review.md`：**成片逐段驗收、6+1 視角聯合審片與紅綠燈改片權限**（2.51.0）——主片與每支 Shorts 的旁白、科學動畫、字幕、手機可讀性、6+1 視角清單、🟢／🟡／🔴 改片權限與 `_backup/` 備份；搭配 `scripts/build/tech_qc.py` 毫秒級掃描單幀黑屏、無聲定格與響度。使用者要求檢查或「OK 才上架」時讀取。
- `scripts/asset_library.py`：**跨專案永久智能素材庫**（2.51.0）——`scan`／`annotate`／`search`／`html` 建立可檢索真實素材索引與離線總覽，對接 `rights-tiered-review.md` 的 T0/T1/T2 與雙頻道限制（見 `references/real-base-motion-layers.md`）。
- `references/chapter-production-loop.md`：**長片逐章製作與審片修正**（2.41.0）——每章擦聲關卡、快語速 Style 與鏡長規則、依旁白加動態元件、角色台詞配音（小熊 Laomedeia）；2.43.0 新增旁白與動畫逐字同步、畫面不留白、whisper 過慢時的配音流程（第七～九節）
- `references/rights-tiered-review.md`：**素材權利分級預審**（2.42.0）——T0 免審、T1 自動通過、T2 人工例外清單；`rights_precheck.py` 用法、人臉偵測門檻、從源頭減少例外的選材規則
- `references/fixed-settings.md`：**固定製作設定**——配音（Gemini Achird＋固定 Style；暫定只能用 Zhiwei）、黑熊老師片頭、原創 lo-fi 配樂、黑熊老師講課角色、片尾、Windows 一鍵檔與踩坑紀錄
- [youtube-thumbnail-strategist/SKILL.md](youtube-thumbnail-strategist/SKILL.md) 負責兩頻道成片後的主影片縮圖、Shorts 封面與 Facebook 分享圖（Codex × Images 2.6），或依需求改版既有縮圖。
- `references/channel-routing.md`：頻道判定、共用規則與優先順序
- `profiles/blackbear-science.md`：黑熊老師的自然教室受眾、選題、查證與品牌規則
- `profiles/ai-watch.md`：AI 觀測站（AI Watch）受眾、選題、查證與品牌規則
- `references/topic-radar.md`：選題雷達的來源清單、AI Watch 八類題材、自然教室五類延伸題材（節慶、天文大事、環境生態、最新研究、科學小故事）、需求端訊號、附加評分、量化來源備援、步驟與報告格式
- `scripts/topic_radar.py`：抓 GitHub、Hugging Face、Hacker News 的熱度原始資料
- `references/seo.md`：YouTube SEO 規範（關鍵字研究、標題、說明欄、章節、Hashtag、標籤、導流、發布後優化）
- `scripts/seo_keywords.py`：YouTube 搜尋建議（需求）＋搜尋結果競爭分析（供給）
- `references/intro-spec.md`：黑熊老師品牌片頭規格（分鏡、品牌音樂與音效、製作方式）
- `references/subtitle-style.md`：**字幕軌與字幕安全區**（2.10.0 定案；2.13.0 起不燒錄）——一行字幕、對齊旁白停頓、Shorts 規格、y 880–1000 不放內容、只交付成片＋SRT；製作任何畫面或輸出成片時必讀
- `references/build-pipeline.md`：**一鍵產生影片**（`scripts/build/build.py`）：畫面規格格式、41 種圖卡版型（含全幅照片 photo）、教學模擬動畫（anims_lib）、電影預告片風格（運鏡、轉場、黑邊、配樂剪接；第九節）、配音模式（Gemini API／Zhiwei／timing 預覽）、額度、輸出與品質報告。AI Studio 網頁版 TTS 若回「The caller does not have permission」，改請使用者建立免費 API 金鑰並設環境變數 GEMINI_API_KEY
- `references/production-notes.md`：自動粗剪流程（暫定配音、圖卡、組合）、浮水印規則、常見陷阱與品質檢查
- `references/style-guide.md`：完整風格規範（結構、語氣詞庫、觸動人心與留存的十條腳本規則與自我檢查表、標題、縮圖、畫面、音樂）。檢查表寫明長片與 Shorts 各自是否適用
- `references/longform-beat-sheet.md`：自然教室 15–18 分鐘長片的節拍表、字數預算、鉤子驗收與懸念兌現（2.45.0）
- `references/02_成效與復盤.template.md`：發布後成效表。數字只來自 YouTube 工作室 CSV 或老師授權的唯讀 Analytics
- `references/youtube-growth-experiment.md`：YouTube 流量分析、可重現三關實測、長短影片導流、四階段數據複盤及成長假設驗證；AI Watch 發布型影片必讀。
- `references/guided-production.md`：**逐步引導製作**——接受自訂或搜尋推薦題目，再選風格、形式與時長、確認故事腳本、代表預覽，最後製作。要求一起選擇或未提供完整製作需求時讀取；已明確授權自行完成時不增加逐關確認。
- `references/ui-narration-animation.md`：**UI元件與旁白對齊**——狀態與動作逐句演出、持續角色與機構、木質程式模擬、左側放大講者、Flow回退及實際影格驗收；製作動畫講解時讀取。
- `blackbear-science-video/SKILL.md`：**科普紀錄片前製證據關卡（V1.4）**——`scripts/workflow_v13.py` 的 init／complete／revise／status／checkpoint／restore／pack、`audit_v13.py` 的 handoff／production／release 三道關卡、`verify_zip_v13.py` 交接包校驗、`render_smoke_v13.py` 不可發布的技術煙霧片。15–18 分鐘長片先讀 `references/longform-beat-sheet.md`。已簽核的前製要改檔時用 `revise`，不要另開新專案。技術煙霧片不等於科學或授權核可，Claude Code／Codex 端到端與 Remotion 渲染須另有實際紀錄。
- `references/real-base-motion-layers.md`：**真實底圖＋程式動態層分工**——地圖、地景、天體、生物用真實或可商用素材，Claude Code 只畫動態元件；可商用來源清單、禁用來源、下載同意、`sources.json`／`CREDITS.md` 與畫面署名、驗收清單、場景規格格式。所有影片製作均適用。
- `references/image-led-motion-graphics.md`：**旁白完整視覺覆蓋與圖片／地圖動態圖文**——逐句畫面承載、照片／地圖推拉平移、遷徙路線、部位引線、授權記錄與示意合成標示；所有影片製作均適用。
- `references/narration-led-visuals.md`：**旁白驅動畫面設計**——把旁白句意轉成可見的構圖、動作、轉場與節奏，含逐句映射表、來源影片觀察與可複製的交接提示詞；需要設計「旁白帶動畫」時讀取。
- `motion-explainer-workflow/references/studio-style-production.md`：**風格導向動態圖文製作**——簡短 brief、風格卡、結構化分鏡、可尋幀時間軸、依分鏡規模審靜幀及成片驗收；製作程式化動態圖文、動態標題卡、片頭或循環動畫時和動態圖文子技能一併讀取。
- `motion-explainer-workflow/references/motion-graphics-ecosystem.md`：**25 個 Motion Graphics GitHub 專案目錄與整合選型**——星數快照、用途、安裝／參考方式、授權與維護注意事項；依畫面需求挑工具，不批次複製 repo 或混裝相依套件。
- `motion-explainer-workflow/references/code-motion-prompt-workflow.md`：**AI 程式動態圖形與動態簡報**——風格／技術／時間 brief、隔離試作、檢查迭代、配方泛化測試、模型比較和正式影片 renderer 交接。
- `motion-explainer-workflow/references/narration-sync-components.md`、`scripts/build/narration_word_timing.py`：**旁白逐字時間與同步元件**——whisper.cpp 逐字對齊產生 `words.json`、落點寫法（`S03@詞#2`）、兼作配音內容核對、同步元件庫與試片；配音到齊後與動畫對時都讀取。
- `motion-explainer-workflow/references/motion-showreel-integration.md`：**Motion Showreel 整合與三停點**——逐字稿分析與採納判斷、安裝（含上游 lockfile 踩坑）、與固定設定衝突時以誰為準、三停點流程、頻道風格候選、音效提示表、程式判定的成片硬指標、白板＋黑熊試跑紀錄；動態圖文類影片必讀。
- `motion-explainer-workflow/references/awesome-ai-motion-integration.md`：**Awesome AI Motion 雙 repo 整合**——guanmo-ai 用於作品／來源檢索，gongnyang 用於動效卡／配方／短片試作；安裝路徑、Windows 重複安裝腳本、素材授權與正式渲染交接規則。
- `references/music-video-workflow.md`：**音樂事件驅動的 MV 選用流程**——音樂／歌詞授權、節拍與人聲時間校準、歌詞語意分鏡、卡點表及成片驗收；製作音樂 MV、歌詞動畫或節拍同步視覺時讀取，並搭配 `video-editing-workflow/SKILL.md`；2.29.0 起附 mv-director 指令對照與 `check.py` 門檻。
- `motion-explainer-workflow/references/music-mv-tools-integration.md`：**mv-director、huashu-art-motion、lemo-opuscar 整合**——各自角色、安裝與釘選版、繁體字型補字、音樂授權、品牌接合、`film_gate.py` 反 PPT 門禁與 Windows 試跑紀錄；做 MV、借解說語法片段或跑成片門禁時讀取。
- `references/five-video-motion-analysis.md`：**五支參考影片的時間碼觀察**——對照實際抽看畫面與可用逐字稿，說明真實錄屏、概念圖與旁白落點如何配合，附擴充版製作提示詞；設計此類解說動畫時與上一份文件一併讀取。
- `references/advanced-animation.md`：**進階動畫模組**——溫馨材質、模板選擇、黑熊片頭變體、模組配置、代表片段、提示詞、分鏡與驗收。要求可重用動畫系統、材質模板、混合錄屏或片頭變體時讀取；新配置尚非 build.py 可執行輸入。
- `references/editing-workflow-methods.md`：**剪輯工作流銜接**——AI 輔助素材盤點與粗剪、分鏡與角色連續性、Remotion 動畫片段與 DaVinci 後製的分工及人工驗收；涉及大量素材、AI 時間軸剪輯或程式動畫時搭配 `video-editing-workflow/SKILL.md`。
- `references/three-video-editing-analysis.md`：三份使用者提供逐字稿的證據摘要與時間碼；作為方法來源與限制紀錄，不當成工具能力或成效的獨立驗證。
- `references/local-motion-pilot.md`：既有旁白或分鏡的本機短試片、視覺細修、對時與局部重渲染。
- `references/animation-handoff.md`：生活故事與可愛角色、動畫素材提示詞、未實測旁白分支、角色與場景預覽、素材清單、ZIP 與 Claude Code／Codex 交接。要求生動動畫、實測影片、分鏡圖或製作包時讀取。
- `references/real-test-workflow.md`：**實測錄屏影片**（AI 工具實測類）——判定前回看錄影、方案權限、實測當天準備、卡片框合成與片段表、Gemini 旁白在使用者電腦產生、交付節奏
- `references/ai-animation.md`：**AI 影片生成工具操作補充**（Google Flow／Veo 等）——建立角色、英文提示詞結構、挑選與命名；角色表與素材 ID 依 animation-handoff.md
- `scripts/pack_video_bundle.py`：以白名單清單打包，檢查缺件、CRC 與 SHA-256，附交接索引；只收錄實際存在且可交付的素材。
- `references/templates.md`：腳本、分鏡、說明欄、專案卡範本
- `references/prompts.md`：生圖、TTS、英文逐字稿提示詞

## 頻道選擇與規則優先順序

開始製作前，依 `references/channel-routing.md` 判定頻道，並讀取對應的 `profiles/` 設定檔。每支影片只能使用一個主要頻道設定檔；若主題仍無法判定，才詢問使用者。

規則優先順序為：使用者本次指示 → 固定製作設定（fixed-settings.md）→ 本次頻道設定檔 → 共用流程 → 原有 Papaya 教學結構分析。標題公式、片頭片尾、語氣、觀眾、選題來源和 CTA 都依優先順序處理；不可讓原有規則蓋過使用者目前指定的頻道需求。

## 工作流程

正式資料夾與命名以 `references/project-layout.md` 為準。以下專案路徑相對於單支影片資料夾；舊版腳本的硬編碼路徑依該文件的工具工作區相容方式處理，不直接假設新路徑可執行。

預設逐階段確認；若使用者要求完整交付或已授權自行完成，依所需範圍連續完成後再回報，不必在每個階段停下。

### 開始前：逐步引導選擇
使用者要求一起挑題、選風格、一步一步製作，或只說試做新版技能但尚未提供完整需求時，依 `references/guided-production.md`：頻道 → 自訂或推薦主題 → 材質風格 → 形式／時長／片頭 → 故事腳本 → 代表預覽 → 正式製作。每輪只處理目前決定；已選項直接沿用。推薦不等於定案，選題／風格前不生圖或配音，腳本與代表預覽確認前不製作全片。若本次要求最新AI題目，先完成來源查證與指定數量候選，再讓使用者選題。停下後保留決策，從下一個未解決項恢復。

### 0. 選題雷達（使用者還沒有確定題目時，一定要先做）
先依頻道設定檔調整來源、題材範圍與候選評分；自然教室增加科學教育與課堂需求查證，AI 觀測站聚焦 AI／軟體／開源專案及可重現實測。詳細規範見 `references/topic-radar.md` 與對應頻道設定檔。步驟：
1. AI Watch 執行 `python scripts/topic_radar.py --days 14 --out <工作區>/09_選題雷達/YYYY-MM-DD_raw.md`，取得 GitHub、Hugging Face、Hacker News 的量化熱度；輸出「抓取失敗」時依 `references/topic-radar.md`「量化來源備援」改在使用者電腦執行或以彙整來源補足，並在報告註明；自然教室以 `profiles/blackbear-science.md` 的自然月曆、時令與自然觀察、科學教育來源為主，並檢查五類延伸題材（自然科學相關節慶、天文大事、環境生態最新議題、自然科學相關最新研究、有趣的自然科學小故事），不以各校教科書版本或教學進度表排序選題，只有相關時才把此腳本當補充資料。
2. 依 `references/topic-radar.md` 和所選頻道設定檔補齊網路搜尋；只搜尋與本頻道受眾和本集問題相關的來源類別，不必湊滿 AI Watch 八類，但廣泛掃描至少檢查價格與方案、安全與爭議、教育與教師應用三類；每筆另找需求端訊號。
3. 去除雜訊，列出適量候選（廣泛趨勢掃描預設 15–25 筆；聚焦題目可更少），每一筆都附**來源連結與絕對日期**；不可以編造
4. 重複檢查：對照本頻道影片和選題庫，再搜尋同類中文內容；只把 PAPAYA 電腦教室作為 AI／軟體教學的參考案例之一，不作為自然教室的競品或必查對象。
5. 用階段 1 的 6 項指標評分（核心分 /12）；AI Watch 另加台灣可用性、需求證據、Shorts 延伸潛力三項附加評分（合計 /18），每筆標示時事或長青。推薦至多 3 名（聚焦型可更少；使用者要求更多選擇或指定數量時依要求增加），每一名附上一句話承諾、敘事模式、時效類型、需求證據、暫定標題、縮圖文案、Shorts 三個切點與風險
5.5 對前 3 名執行 `python scripts/seo_keywords.py "主題或工具" --top 20`，當工具適用且有 YouTube 搜尋意圖時補上需求判斷（🟢 高／🟡 中／⚪ 需求低／🔴 競爭高）；不適用時以受眾需求與教學價值說明選題理由。雲端無法連到 YouTube 時，附上指令請使用者在本機執行，欄位標【待補】
6. 寫入 `09_選題雷達/YYYY-MM-DD_選題雷達.md`；沒選中的好題目加到 `09_選題雷達/選題庫.md`
7. 讓使用者選定題目後，才進入階段 0.5

### 0.5 建立專案資料夾（題目選定後）
先讀 `references/project-layout.md`。以「主影片名稱」建立根目錄，下設 `01_主影片`、`02_Shorts_短片一名稱`、`03_Shorts_短片二名稱`、`04_Shorts_短片三名稱`；每支皆有 `製作前/`、`製作中/`、`製作後/`。正式 MP4、整合 `上架文案.txt`、獨立 `最終逐字稿.txt` 與字幕集中在該支 `製作後/`；縮圖與分享圖由接手上架的 Codex 後補。既有範本若仍是舊配置，依新規則調整後才使用；不要直接複製造成雙重交付目錄。

### 0.8 SEO 關鍵字研究（適用時寫入 製作前/05_SEO關鍵字研究.md）
僅在有明確搜尋意圖時執行；不適合工具名稱搜尋的題目以課堂、學習或工作需求等證據說明，不必使用 SEO 工具。
詳細規範見 `references/seo.md` 第一節。
1. 執行 `python scripts/seo_keywords.py "工具名" --top 20 --dates --out <專案>/製作前/05_SEO關鍵字研究.md`
2. 解讀：相關建議詞數（需求）、前 20 名中的繁中影片數與近 90 天影片數（供給）、機會判斷
3. 選出**主要關鍵字 1 個＋次要關鍵字 3–5 個**，用觀眾在搜尋建議中的原始寫法
4. 判斷為 🔴 時，必須寫出差異化角度（新版本、新手向、組合技、在地化），否則建議換題；⚪ 表示改走推薦流量，不要期待搜尋流量

### 1. 選題評估（寫入 01_選題評估.md）
- 題目來自階段 0 選題雷達時，沿用雷達報告的資料與來源；否則依既有材料確認主題、觀眾、觀看情境、觀眾問題、可檢查成果與時長；缺少影響製作的資訊時再詢問
- 6 項指標各 0–2 分：受眾需求、可信度／可查證性、具體成果、展示方式、差異化、製作可行性。分數用於比較，不是開拍保證；自然教室補充科學正確、時令契合、所屬內容系列與安全（年級只調整用語，不以教學進度選題），AI Watch 補充時效、安裝門檻與版本穩定度。
- 一句話承諾：「看完你將能夠＿＿，而且不需要＿＿」
- 敘事模式：共用模式 A 圖層巡禮（宏觀到微觀，最後切回台灣）/ B 技巧清單（TIP N）/ C 故事主角（虛構角色＋AI 插畫）/ D 從零建置（資料夾 → 金鑰 → 功能 → 打包成 App）；自然教室科普片優先另選 `references/science-storytelling-playbook.md` 的四大科普高留存模型：**S1 難度階梯遞增 / S2 路線站點 What-If 闖關 / S3 異常偵探破案 / S4 因果鏈奇觀巡禮**（2.53.0）

### 2. 收集可驗證的內容與操作步驟
**長篇科普紀錄片**（自然教室 10 分鐘以上、需逐句查證與素材授權紀錄者）：改用 `blackbear-science-video/SKILL.md` 的 A→C3 流程。15–18 分鐘長片同時依 `references/longform-beat-sheet.md`。B、C1、C2 還要讀 `profiles/blackbear-science.md` 與 `references/style-guide.md`。建立 `research/sources.csv`、`claims.csv`、`shots.csv`、`fact_review.csv` 與 `assets/rights_decisions.csv`，佔位內容不推進階段。已簽核後若要改前製檔，用子技能的 `revise` 留下原因、修改前後雜湊與審查者，不要另開新專案重跑。C3 交接包通過 `audit_v13.py --gate handoff` 後，配音、品牌片頭片尾、縮圖與上架仍回本技能各節處理。
優先使用使用者提供的材料；也可依公開官方文件、可存取的軟體或原始專案自行查證與實測。需要登入、私有資料或特定設備時，才請使用者提供操作結果。**不可以編造 UI 位置、功能、價格、科學證據或測試結果**，不確定的標示【待確認】。
實測類影片依 `references/real-test-workflow.md`：先確認使用者方案能用到該功能；判定 AI 的行為（守住限制、成功、失敗）之前**一定先回看完整錄影**，不能只看 git 紀錄或最後狀態；誤判一經發現立即告知使用者並更正所有文件。

### 3. 腳本（寫入 02_腳本.md）
先產出章節表（名詞片語），再寫逐句稿。語氣、生活案例、年齡與術語解釋、句長、語速、開場和結尾依本次頻道設定檔；共同要求為真實、清楚、可跟做且不編造。必須遵守：
- 片頭與片尾：片頭兩頻道都用黑熊老師片頭（fixed-settings.md），片尾依頻道核定版本；主講旁白依片頭設計銜接。自然教室現有片頭規格見 `references/intro-spec.md`，片尾及 AI Watch 品牌影音未在設定檔提供時，列為待補資產，不自行編造。
- 開場：採三拍開場（結果或衝突畫面 → 觀眾痛點 → 承諾與路線圖），再接該頻道設定檔的招呼方式；招呼與自我介紹放在三拍之後，不放第一句。自然教室長片的招呼是「哈囉，大家好，我是黑熊老師」。Shorts 不念這句，也不套用「考考你」、「黑熊觀察任務」與固定結語。長片節拍見 `references/longform-beat-sheet.md`。
- 句長、每分鐘字數、段落口頭禪依頻道設定檔、配音方式和使用者指定調整，不設所有題材共同的字數或語速預設。
- UI 名稱用「」；新名詞先白話例子再給正式名稱；等待與成果用本頻道自然語氣說明。
- 章節依學習或實作流程安排；結尾回到本集問題，展示或總結成果，再依頻道設定檔使用固定結語與 CTA。不要把「高潮放最後」當成所有教學影片的硬性敘事規則。
- 不複製 Papaya 的原句或專屬素材；僅參考公開可觀察的教學結構。
- 自我介紹與 CTA 依本頻道規範。自然教室長片在三拍之後才說「我是黑熊老師」，並保留固定結語；AI 觀測站與 Shorts 不套用這句。避免長篇閒聊與無證據的誇張形容。
- SEO 適用時自然提到主題與關鍵字，不硬塞或強制出現時點。
- 依 `references/style-guide.md`「觸動人心與留存的腳本規則」寫作：三拍開場、觀眾當主角、懸念並兌現、真實卡關、具體故事、`[節奏轉換]` 標註、情緒弧線、結尾回扣開場；寫完逐項核對自我檢查表。自然教室長片同時套用 `references/science-storytelling-playbook.md`：至少 4 處日常尺度換算（Scale-to-Life）、1 處中段自然互動鉤子、全片視覺錨點母圖與 10 秒懸念橋接下集結尾。所有戲劇化設計都必須建立在真實成果與證據上。
動畫解說採生活任務串聯，用角色反應說明概念，並標類比邊界；角色須有敘事功能，品牌黑熊沿用核定素材。尚未實測時，先寫成功／部分成功／失敗分支，配音前按證據只選一支；詳細流程見 `references/animation-handoff.md`。
每一段標出 `[畫面：…]`、`[標註：…]`。寫完後附上依實際配音估計的時長與待查證清單。
**動態圖文類影片**（畫面主要由程式產生的版面、卡片、圖表與攝影機運動構成）：腳本定稿後轉讀 `motion-explainer-workflow/SKILL.md`，以 `motion-explainer-workflow/references/awesome-ai-motion-integration.md` 找靈感與選動效，再依 `motion-explainer-workflow/references/motion-graphics-ecosystem.md` 選引擎，最後以 `motion-explainer-workflow/references/studio-style-production.md` 建立 brief、風格卡、分鏡與靜幀覆蓋；AI 程式動態圖形另依 `motion-explainer-workflow/references/code-motion-prompt-workflow.md` 做短片原型、迭代與配方轉移驗證；配音、品牌與上架仍回本技能。**動態圖文類影片採三停點**（2026-11-04 使用者決定）：① 需求確認（含腳本定稿版本）→ ② 風格幀 → ③ 匯出前工作區預覽，其餘自行完成並自查，依 `motion-explainer-workflow/references/motion-showreel-integration.md`。

### 3.5 同步英文逐字稿（寫入 02_腳本_中英對照.md）
是否需要英文逐字稿與字幕，依使用者要求及頻道設定檔決定；若需要，中文腳本定稿後產生：
- 輸出成表格 `| # | 中文 | English |`，**一行對一行，行數與中文完全相同**，不可以合併或拆行
- 語氣是 friendly, calm, clear tutorial English；顯示行長依字幕可讀性調整，不刪除必要資訊以硬湊字數
- UI 名稱用軟體的英文原始介面名稱，並加雙引號（點擊「儲存」→ click "Save"）；中文括號補充的內容要刪除
- 自然教室長片的固定句對照（AI Watch 與 Shorts 不用這四項）：哈囉，大家好，我是黑熊老師 → Hi everyone, I'm Black Bear Teacher（英文名稱暫定）。這句放在三拍之後，不放第一句｜好，那… → Alright, so…｜過了一會兒 → After a moment｜…就 OK 了 → …and you're all set｜也就是所謂的「X」→ which is what we call "X"｜你可以把它想成是… → Think of it as…｜結語 → That's all for today's introduction to X. I'm Black Bear Teacher, thank you for watching. If there's a video you'd like me to make next, let me know in the comments below. See you next time, bye!
- 台灣地名與機構使用官方英文名稱
字幕階段：由 `字幕/字幕_zh-TW.srt` 產生 `字幕/字幕_en.srt`（序號與時間碼完全不變）；另外輸出純文字 `製作後/英文逐字稿.txt`。英文標題與說明欄（選用）見 references/prompts.md。

### 4. 分鏡與素材清單（寫入 03_分鏡表.md）
所有影片分鏡都必須讀 `references/image-led-motion-graphics.md` 與 `references/real-base-motion-layers.md`（底圖用真實地圖或可商用圖片，Claude Code 只畫動態元件），將完整旁白逐句映射至主體／地點、實際畫面、視覺動作、素材來源、標註和驗收點；從開場到旁白結尾均要有具體視覺承載物，不能用長段純文字卡或數字動畫代替內容。可用實拍、授權照片、地圖、真實 UI、程式圖解、角色／插畫和有目的的推拉／平移／切換，依旁白選擇媒材；運鏡與標註不能遮住主體或字幕，示意合成要明確標示。
欄位：# | 時間 | 旁白句 ID／內容 | 畫面類型與素材來源 | 畫面目的／主體 | 主視覺動作 | 鏡頭 | 標註與字幕安全 | 實證／示意 | 音效 | 驗收
以理解為目的檢查節奏；40 秒是可選檢視提示，不應干擾持續觀察或必要實驗步驟。最後列出要錄的畫面、要生成的插畫（附英文提示詞）、要找的 B-roll。

### 4.5 動畫提示詞與角色預覽
依 `references/animation-handoff.md` 建立角色表、素材 ID 與逐鏡動畫提示詞。提示詞列共同美術設定、角色參考、動作、鏡頭、時長、留白與後製項目；長段落拆短片。需要分鏡圖時產生並檢查多格預覽，標明概念示意；它不能代替真實介面或實測成果，也不自動核定品牌角色。沒有生成工具時交付提示詞與缺件清單，不宣稱已完成動畫。使用者用 Google Flow 等影片生成工具時，依 `references/ai-animation.md` 準備角色參考圖、建立角色與英文提示詞，並以使用者截圖為準逐步帶操作；資訊動畫（計數、比對）仍由程式繪製。

### 4.6 進階動畫模組（按需求啟用）
要求溫馨動畫、材質模板、可重用模組或黑熊片頭選項時，讀 `references/advanced-animation.md`；涉及UI元件、角色／機關持續動作、旁白同步或講者位置時，同時讀 `references/ui-narration-animation.md`，先依頻道、用途與教學概念選模板與模組；以單集需求表、分鏡和代表片段確立方向，再擴充素材。
- 共用品牌與聲線依 fixed-settings；預設核定4秒片頭。新片頭只作變體提案，沿用核定Logo／角色，未選定前不自動替換。
- 六材質是美術模板；M01–M09是模組契約。新JSON欄位尚未被現有build.py支援，需實作並驗證轉接器或外掛渲染後才能宣稱可執行。
- 區分獨立成片與長片插段：插段不內嵌片頭片尾，主持只疊一次。保留字幕、主持安全區；真UI用錄屏，科學狀態變化依已查證規則。
- 時間以實際旁白校正；首尾可剪接、隨機效果固定種子，模板切換不改聲線。素材缺件與draft品牌不得進正式版。
- MVP先用紙藝與溫暖數位插畫，沿用現有管線；水彩、毛氈、木作與黏土依實際素材成本擴充。只要求規劃時交付規格，不自行生成大量素材或完整影片。

### 4.7 音樂事件驅動的 MV（按需求啟用）
使用者要求音樂 MV、歌詞動畫或按節拍同步的視覺時，讀取 `references/music-video-workflow.md`，並搭配 `video-editing-workflow/SKILL.md`。先核對音樂／歌詞來源與授權，再建立可覆核的節拍、小節頭、歌詞起音、段落和音樂事件資料；以歌詞語意決定畫面內容，以核對後的拍點／事件決定動作時機。先做代表片段，再依計畫事件表和成片回放檢查同步、敘事、字幕與授權。這是選用分支，不套用一般教學片背景配樂流程，也不宣稱 `build.py` 已支援音樂分析或音樂事件時間表。

### 5. 標題、縮圖、說明欄（SEO 版；寫入 04_標題與縮圖.md、製作後/上架文案.txt）
- 標題候選 × 5，優先清楚、準確、符合該頻道語氣；主要關鍵字自然放入標題，不為了 SEO 堆疊或硬拉長。原有鉤子句型只在符合當前頻道設定檔與使用者要求時使用；不採用聳動、恐嚇、誇大或未經量測的數字承諾。
- 可記錄縮圖構想，但 Claude Code 無須製作圖片或呼叫 Codex；Codex 上架時依成片和文案設計並製作。
- 說明欄：**開頭 1–2 句含關鍵字的摘要（簡短且準確反映本集內容）** → 🔹 內容綱要（章節名稱用觀眾的搜尋詞）/ 🔹 黑熊觀察任務（自然教室長片）/ 🔹 本集研究與實測說明（自然教室必附：假設與實驗邊界、重算方法、資料來源、畫面授權與示意標記，見 `references/science-storytelling-playbook.md`）/ 🔹 提示詞連結 / 🔹 網站連結 / 🔹 支持 / 🔹 會員目錄 / Hashtag 3–5 個（依重要性排序）
- 標籤：主要與次要關鍵字、工具名的中英文、簡體寫法、常見錯字，總長 500 字元以內
- 英文標題與英文說明欄摘要依需求提供；置頂留言（重點＋提示詞連結＋一個問題）
- 禁止關鍵字堆疊與誤導性標題
- **一律不用短網址**（2026-11-19 使用者指定，2026-12-11 擴大）：YouTube 說明欄、置頂留言、臉書文、Reels、LINE 分享等所有文案，一律放完整的 `https://www.youtube.com/watch?v=<影片ID>`，Shorts 也一樣。不用 `youtube.com/shorts/…`、`youtu.be/…`、TinyURL 或其他第三方短網址：使用者實測 Facebook 會封鎖這類連結。既有文案或已排程貼文出現這些網址時，改成完整 watch 網址；發文前用 `python3 youtube-publish/scripts/preflight.py --check-links <臉書文等文字檔>` 檢查，上架文案則由 `preflight.py` 一併擋下。
- **每支影片只交付一份 `製作後/上架文案.txt`**，按 `references/project-layout.md` 包含 YouTube 標題、說明欄、標記 Tags、置頂留言；逐字稿另存。舊工具自動產出的 MD／分項 TXT 留在內部工具工作區，合併核對後才正式交付。

### 6. 配音稿
一律依 `references/fixed-settings.md`：**AI Studio 產生與下載 WAV 一律由 AI 操作**（選 Achird、貼 Style、Run、下載、在使用者電腦確認檔案、改名 `Sxx-Syy.wav` 歸檔），不請使用者手動下載。正式配音 Gemini `gemini-3.8-flash-tts`／Achird＋固定 Style（只換最後一行術語清單）；暫定配音只能用 Windows Zhiwei，不得改用其他 TTS。畫面疊加核定黑熊老師講課角色（`scripts/build/bear_presenter.py` 預設右下）；動畫講解可採已確認的左側放大講者、右側動畫版型，依 `references/ui-narration-animation.md` 明確合成。雲端無法產生配音時，產生 `旁白資料.json`，連同 `scripts/build/make_narration.py`、`make_narration.bat` 放到使用者專案資料夾，請使用者雙擊產生 `配音/Sxx-Syy.wav`（見 `references/real-test-workflow.md` 第四節）。需要一句一檔（逐句排時間）時，在使用者 Windows 電腦用 `scripts/build/gemini_tts.py --lines 旁白逐句.json --out 配音/逐句`。
**配音到齊後先跟核定聲線比聽**（`assets/brand-approved/v1/blackbear-science/voice/achird_reference_2026-11-03.mp3`；語速不足時改 Style 重新產生，不可事後拉速）。**配音到齊後必做兩項檢核**（`references/fixed-settings.md` 第一節）：① `scripts/build/narration_noise_check.py <配音.wav> --fix <新檔.wav> --strict` 清除爆音與擦聲（Gemini WAV 檔尾常有比人聲還大、緊貼最後一個字的爆音），「檔尾中繼資料爆音」「摩擦／爆音」「句中換氣／擦聲」「疑似滿刻度雜訊」**都 0 處才能混音**；各段配音的原始檔和合成後的旁白總軌都要跑；② 用 `scripts/build/narration_word_timing.py` 語音辨識核對是否離稿（同時產生動畫對時用的 `words.json`）；③ `scripts/build/voice_consistency_check.py` 聲線一致性檢核（2.17.0），偏離句與接縫列成聆聽清單交給使用者確認，不一致就整幕重做直到一致。成片輸出前再對最終旁白軌跑一次 ① 和 ③。**長片逐章製作時，每章交片前都要過擦聲關卡**（逐檔＋整章人聲軌，「摩擦／爆音」「句中換氣／擦聲」都 0 處才做下一章，見 `references/chapter-production-loop.md`）。

### 7. 剪輯指示與發布檢查
提供剪輯規範摘要（軌道配置、推拉、標註、BGM ducking、禁忌），並列出輸出與發布檢查清單（字幕語言與是否製作英文版依頻道設定檔、觀眾和使用者要求決定）。
**音樂與音效**：只使用符合影片用途與授權條款的素材；記錄曲名、來源與授權，必要時標示作者。音樂情緒依頻道設定檔選擇。
**浮水印**：依所選頻道設定檔使用品牌浮水印；剪輯疊加或 YouTube 浮水印擇一。**自然教室右下角只放核定小熊掌、不疊黑熊老師講課角色**（2026-11-24 使用者指定，見 `references/fixed-settings.md` 第四節）；AI 觀測站的立體玩具故事風（AW-4）同樣只放小熊掌（2026-12-17 使用者指定，素材 `assets/common/paw/`），其他風格沿用講課角色，有講課角色時右下角不再疊浮水印（用透明 PNG）。
**字幕（2.13.0 起不燒錄）**：依 `references/subtitle-style.md`，字幕只輸出獨立字幕軌 `字幕_zh-TW_單行.srt`（一次一行、換行點對齊旁白停頓），成片不燒錄字幕，上傳時另上 SRT；使用者明確要求燒錄版時才用 `subs_oneline.py --burn`。製作畫面時 y 880–1000 仍不放重要內容（YouTube 字幕顯示在這一區；`build.py` 預設 `subtitle_safe: true` 自動處理圖卡與動畫，錄屏與自寫動畫要人工守）。
**一鍵產生（優先使用）**：Windows 上把 `scripts/build/build_video.bat` 複製到專案資料夾雙擊（build.py → bear_presenter.py → append_outro.py → subs_oneline.py 產生 SRT，進度寫入 `產生紀錄.log`）。片頭、配音、配樂依 fixed-settings.md。以下為 build.py 細節：腳本定稿後，AI 依腳本與所選頻道設定檔寫出 `製作中/畫面規格.yaml`。片頭、片尾、配音、浮水印與配樂只可引用該頻道核定資產；`video.intro`、`intro_audio`、`watermark`、`bgm` 都必須是存在的檔案，不能填文字佔位或省略。產生器沒有 `outro`／`outro_audio` 欄位；片尾影片可放最後一幕，但音訊與完整長度需後製接入（見 build-pipeline）。`thanks` 圖卡明確填本頻道 `name`，避免舊預設姓名。若 AI Watch 品牌影音尚未提供，在專案卡列待建立；要產生無品牌預覽，須先準備實際中性片頭、靜音 WAV、透明 1920×1080 PNG 和已授權 BGM 等必填檔案，否則只交付企劃與分鏡。（2026-10-06 起兩頻道都用黑熊老師片頭與講課角色，見 fixed-settings.md。）再執行 `python scripts/build/build.py <專案資料夾>`，一次產出影片、所需字幕、章節與品質檢查報告；沒有 Gemini 配音時自動用 Zhiwei 暫定配音，正式配音到齊後同一個指令重跑即可（見 references/build-pipeline.md）。
**成片硬指標（2.28.0，所有影片）**：最終檔（已接片頭、黑熊、片尾）交付前執行 Motion Showreel 的 `node <S>/inspect.mjs qa <成片.mp4> --out <qa資料夾> --expect-size 1920x1080 --expect-fps <幀率> --expect-duration <秒> --audio required`（Shorts 用 1080x1920），尺寸、幀率、時長、幀數、音軌、黑格、−14±1.5 LUFS、真峰值 ≤ −1 dBTP 任一項 FAIL 或 NOT CHECKED 都不交付；`<S>` 與安裝見 `motion-explainer-workflow/references/motion-showreel-integration.md`。尚未安裝時沿用 build.py 品質檢查報告並註明。
**沒有螢幕錄影時**：可以用「逐句暫定配音＋品牌圖卡＋自動組合」先做出粗剪，再替換正式配音（見 references/production-notes.md）。
**導流設定**：加入主題播放清單（標題含關鍵字）、結束畫面推薦 1 支相關影片、在提到其他工具時插入資訊卡。

### 7.1 成片後製作縮圖與分享圖（Codex × Images 2.6）

黑熊老師的自然教室與 AI 觀測站的完整影片交付，於主影片與三支 Shorts 正式成片驗收後、上架前，讀取 [縮圖子技能](youtube-thumbnail-strategist/SKILL.md)。Claude Code 在成片及上架文案完成後交付，不執行生圖；接手上架的 Codex 依各支成片、最終逐字稿和上架標題自行寫 `codex_images_brief.md`，調用 Images 2.6 生成 8 張圖：主影片 YouTube 縮圖 A/B/C 三款（1280×720）、三支 Shorts 封面（1080×1920）、主片 Facebook 分享圖（1200×630）、三支 Shorts Facebook 分享圖（1080×1350）。繁體中文標題由 Images 2.6 直接畫上並逐字核對。候選與檢核放在該支影片的 `製作後/縮圖候選/`，核定圖以 `製作後/縮圖.jpg` 交接，分享圖放 `製作後/臉書宣傳/`。Codex 或 Images 2.6 無法使用時只交付 brief（`planned`），不改用截幀或本機疊字成品。只要求企劃或剪輯時，依使用者指定範圍交付。

### 7.2 製作素材 ZIP 與代理交接
使用者要求壓縮、素材包或交給 Claude Code／Codex 時，完成腳本、分鏡、動畫提示詞、角色表、實測提示詞與驗收表（適用時），把已有圖片、前集結尾和錄屏一併收錄。按 `references/animation-handoff.md` 與 `references/templates.md` 產生 README、START_HERE、白名單素材清單，執行 `scripts/pack_video_bundle.py` 驗證並打包，提供 ZIP 下載。缺素材列待補，未選旁白分支不能送進 TTS；交接沿用 fixed-settings 與 build-pipeline，不自動發布或換聲線。專案及最終 ZIP 依當前環境的檔案保存規則處理，不把單集素材混入技能。

已有可播放試片、且要求接續製作或交接時，依 [本機動態試片](references/local-motion-pilot.md) 保留目前成片、可編輯畫面、旁白、字幕與驗收證據，沿用本節的白名單打包流程。

### 7.4 YouTube 成長驗證與實測門檻
涉及工具比較、成長計畫或上架優化時必讀 `references/youtube-growth-experiment.md`。先記錄推薦／搜尋／外部流量來源，任何工具勝負或節省時間宣稱均需實測證據。長影片規劃 3 支可獨立觀看的 Shorts；發布後記錄 24h、72h、7d、28d，按數據調整。

### 7.5 臉書宣傳文（主影片與每支 Shorts 完成時都要製作；放在該支 製作後/臉書宣傳/）
**Claude Code 交付文案即可；分享圖片由接手上架的 Codex 製作。**

**先讀 `youtube-publish/references/facebook-post-safety.md`（發布安全規範 V1.0）**：以下寫法與該規範衝突時以規範為準；每支都要附 G 節八項檢核並判定 READY／REVIEW／BLOCK（寫入 `製作後/臉書宣傳/發布檢核.md`）。依使用者先前的固定要求，每支影片完成時一併產出臉書宣傳素材，不需再次詢問；**三支 Shorts 也各自要有一套**（2026-11-03 使用者要求，規格見本節末「Shorts 臉書文」）。文案、圖卡、Hashtag 和 CTA 依所選頻道設定檔；AI Watch 不自動加自然教室品牌標籤。分享圖由 7.1 的 Codex × Images 2.6 流程生成；熊掌等自然教室識別只用於自然教室，AI Watch 使用核定品牌素材或無品牌設計。產出中文文案、分享圖與複製頁；英文文案按需求：
1. `臉書文_中文.txt`：活潑風格
   - 開頭一句「反差鉤子」（例：「一堂自然課用滿四套軟體，學生就會比較懂嗎？」），前兩句就給出科學問題、發現或讀者能得到的知識；不虛構事實
   - 「影片裡你會看到」列 4–6 點，寫「畫面」與知識點，不寫功能規格；emoji 少量點綴，不必每行都放
   - 一段「懶人版重點／認真版重點」對比
   - 點名適合誰看（輕輕帶過）
   - 結尾說明連結用途的 CTA（例：「👉 完整實驗過程在影片裡：【YouTube 連結】」）＋一個與內容相關的真實討論問題；不用強迫式按讚／分享／訂閱請求
   - 影片含寫實 AI 畫面或合成配音時，依規範 B 節確認平台 AI 標示，必要時加註「本影片部分畫面由 AI 輔助製作，僅供科學原理示意」
   - Hashtag 2～4 個、與內容高度相關；#黑熊老師 僅自然教室使用
2. `臉書文_英文.txt`（按需求）：用英語圈語感重寫（不逐句翻譯），連結佔位字 `[YouTube link]`，Hashtag 依本頻道與題目，不固定 #EdTech；**機構、地名的英文名稱不確定時不要猜**，改寫成城市名
3. `臉書分享圖_1200x630.png`：交由 Codex 調用 Images 2.6 生成（規格見 `youtube-thumbnail-strategist/references/codex-images-handoff.md`）。以主片核定縮圖的概念重新構圖成 1200×630，參考影格選最溫暖、有人物的畫面；小標、主標照本支臉書文案逐字寫進 brief。產生後用 Read 看一次，確認文字逐字正確、沒有跑版
4. `facebook-post.html`：`python scripts/fb_post.py <專案> --channel <blackbear-science或ai-watch> --title 影片名稱`（中英雙語、「複製」「複製全部」按鈕，雙擊用瀏覽器開啟即可）
- 影片上傳 YouTube 後：`python scripts/fb_post.py <專案> --channel <blackbear-science或ai-watch> --url <YouTube網址>`，會另存含連結的 .txt 並更新複製頁（原稿不覆寫）
- 回覆使用者時直接貼出中文文案全文、八項檢核與 READY／REVIEW／BLOCK 判定，並附上實際產出檔案的位置
- **提醒使用者貼文方式（2026-10-01 踩坑：貼出後沒有縮圖）**：臉書的連結預覽卡只在「發文前」產生，發出後編輯也補不回來。做法：①影片上傳後等幾分鐘，先到分享偵錯工具 https://developers.facebook.com/tools/debug/ 貼上 YouTube 網址按「再次抓取」，確認看得到縮圖；②發文時**先只貼網址**，等預覽卡出現，再貼上文案（不要按預覽卡上的 ✕）；③已經發出、沒有縮圖的貼文：刪掉重發，或編輯貼文加上 `臉書分享圖_1200x630.png`（只是圖片，點了不會連到影片）
- **Shorts 臉書文**（每支 Shorts 一套，放在 `02_/03_/04_Shorts_…/製作後/臉書宣傳/`；不需再次詢問）：
  1. `臉書文_中文.txt`：比主影片短（約 80–150 字）。第一行用該支 Shorts 的鉤子問句；2–3 行重點（每行一個事實，emoji 少量點綴，數字與日期照逐字稿，不新增查證外的說法）；`👉 30 秒看懂：【YouTube 連結】`；`完整比較看長片：【長片連結】`；一句與內容相關的留言提問；Hashtag 2～4 個，依頻道規則（AI Watch 不加 #黑熊老師）。三支的開頭和重點不可重複，各自對應該支主題
  2. `臉書分享圖_1080x1350.png`（直式 4:5）：交由 Codex 調用 Images 2.6 生成，以該支 Shorts 封面的概念重新構圖成 1080×1350；參考影格取資訊量最多的一格（標題＋重點卡片都已出現）。AI Watch 不加熊掌品牌；產生後用 Read 看一次，確認文字逐字正確、沒有半截角色或卡片被切
  3. `facebook-post.html`：`python scripts/fb_post.py <該支 Shorts 資料夾> --channel <頻道> --title <Shorts 標題>`；兩支影片都上傳後 `--url <Shorts網址> --long-url <長片網址>` 重跑，另存含連結的 .txt
  4. 發文建議：Shorts 網址的臉書預覽卡常是直式裁切或沒有縮圖，建議用「上傳分享圖＋文案（連結放文內）」的方式發；不同支間隔 1–2 天發，接在長片貼文之後
  5. 回覆使用者時貼出三支的中文文案全文，並附各支臉書宣傳資料夾的位置
- 檢查影片是否公開、縮圖是否就緒：`https://www.youtube.com/oembed?url=<影片網址>&format=json` 回 200 且有 thumbnail_url

### 8. 發布後 SEO 優化（寫入 製作後/02_成效與復盤.md）
空白表用 `references/02_成效與復盤.template.md`。24 小時、72 小時、7 天、28 天各記點閱率、曝光、平均觀看時長、留存曲線的 30 秒／1 分／一半／結尾，以及流量來源。

數字只有兩種合法來源：老師從 YouTube 工作室匯出 CSV，或老師授權的唯讀 YouTube Analytics。沒有拿到的格子寫「未取得」。不要編造基準，也不要引用外部平均。留存目標以本頻道自己日後累積的紀錄為準。

〈尼莫點〉與〈如果洋流停止了〉的復盤仍是待辦，空白檔在 `references/reviews/`。不要用公開觀看數充當留存。

依 `references/seo.md` 第五節：有了點閱率與 30 秒留存之後，才與本頻道自己的歷史比較；7 天看流量來源與「YouTube 搜尋字詞」報表，觀眾實際搜尋的詞與標題不一致時，提出新的標題與說明欄摘要；28 天把有效的關鍵字寫法回寫到選題庫與技能。另從「觀眾續看率」曲線找出下滑最多的時間點，對照當下的腳本句子與畫面，記錄有效與無效的寫法（`references/style-guide.md`）。

## 原則
- 繁體中文、台灣用語
- 只參考公開可觀察的教學結構，不使用 Papaya 的 Logo、片頭、音樂或縮圖素材
- 品牌（名稱、Logo、主色、聲線、吉祥物）尚未定案時，使用暫代方案，不要自行決定；見使用者工作區的 `04_品牌資產/品牌待建立清單.md`
- 每次復盤得到的心得，建議使用者回寫到 references/style-guide.md


**縮圖先選方向（2026-11-26 使用者指定）**：Codex 重畫主影片縮圖之前，先依成片和標題提出數個構圖與文案方向讓使用者選擇；取得選擇後才依選定方向生成圖片。不要把舊核定縮圖視為本次重畫的選擇；使用者明確要求重畫時保留舊檔作比較。其他封面與分享圖按本次指定範圍及已選方向處理。

## 技能版本更新與遠端核對

每次更新本技能版本，**一定同步更新 README.md**（2026-10-08 使用者固定要求）。在同一次提交中更新 README 的目前版本、日期、新功能與最近更新表，以及 VERSION、SKILL.md 與 CHANGELOG.md；歷史版本紀錄保留，不把所有舊版本字串一律替換。

提交前核對四處目前版本一致、新增資源與流程在 README 可見；README 的品牌與配音說明須符合 fixed-settings.md。推送後讀取遠端 main 的 README、VERSION、SKILL.md 與 CHANGELOG，確認首頁版本與提交一致，再回報完成。只更新 SKILL.md 或只建立提交，不能宣稱版本更新已完整完成。若另有 Release／tag，明確區分來源分支版本與已發布版本，不把舊 Release 當作此次已更新。
