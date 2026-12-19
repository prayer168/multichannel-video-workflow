# multichannel-video-workflow

2.59.1（2026-12-19） 證據角標等三個元件實作並經使用者核可（`motion-explainer-workflow/template/science-components/evidence-kit/`）。前一版 2.59.0（2026-12-19） 依七支高流量科普片拆解，新增 S5 任務倒數驚險型、證據角標系統、資料地圖冷開場、一手證據直出、10–12 分鐘短版節拍與三種科普標題句型（`references/seven-video-viral-science-analysis.md`）。前一版 2.58.2（2026-12-18） 於 `youtube-publish/SKILL.md` 與 `youtube-thumbnail-strategist/references/strategy-and-scoring.md` 新增主影片縮圖三款預設方案（極端左右對比／反直覺實測特寫／主持人情緒＋破除迷思）與「標題 × 縮圖不重複」互補格式。前一版 2.58.1（2026-12-17） 小熊掌列為兩頻道共用素材（`assets/common/paw/`），AI Watch 立體玩具故事風右下角改放小熊掌。前一版 2.58.0（2026-12-17） 新增立體玩具角色素材庫（`references/character-library.md`）與《滑鼠放假》Q版角色組。前一版 2.57.1（2026-12-17） 新增立體玩具故事風的直式 Shorts 工具（`scripts/clay3d/vertical/`）與上架後換片的實務。前一版 2.57.0（2026-12-17） 收錄立體玩具故事風的原始動畫引擎與 47 幕範例（`scripts/clay3d/`），並把「旁白重複唸檢查」「字幕照詞語斷行」列為成片關卡。前一版 2.56.0（2026-12-17） 新增兩頻道共用的「立體玩具故事風」（`references/character-quest-3d.md`，AI Watch 編號 AW-4）。前一版 2.55.0（2026-12-16）擴充雙頻道四種實證視覺風格：AI Watch 新增「清透工作檯實戰風（AW-2）」與「暖米白雜誌榜單風（AW-3）」（`references/ai-watch-visual-styles.md`），與深色「立體科技 HUD（AW-1）」組成三風格矩陣；自然教室於 `references/science-storytelling-playbook.md` 擴充「迷思翻案檔案模式」與「純淨全幅紀錄片模式」。前一版 2.54.1（2026-12-16）清除配音結尾爆音（產生、檢查、混音三道關卡）；2.54.0 新增立體科技 HUD 動態影片；2.53.0 納入科普高留存敘事與視覺製作手冊（S1–S4 與 T1–T4）。每次製片依 [跨頻道驗證](references/verify-video.md) 自動調用 Verify Content，沿用既有固定設定、審片與發布權限。

> 以案例式、生活化和可跟做的教學結構，規劃與製作「黑熊老師的自然教室」或「AI 觀測站（AI Watch）」影片。使用獨立的頻道設定檔管理受眾、選題、查證、語氣與品牌影音。
> A channel-aware YouTube production skill for Black Bear Teacher's Nature Classroom and AI Watch.

**Version:** 2.59.1（2026-12-19）

## 2.59.0：證據前置與爆款科普手法

- **拆解紀錄**：[references/seven-video-viral-science-analysis.md](references/seven-video-viral-science-analysis.md) 七支高流量科普片的數據與畫面觀察。
- **敘事與視覺**：[references/science-storytelling-playbook.md](references/science-storytelling-playbook.md) 第八節——S5 任務倒數驚險型、證據角標系統、資料地圖冷開場、一手證據直出。
- **短版長片**：[references/longform-beat-sheet.md](references/longform-beat-sheet.md) 加 10–12 分鐘節拍（實驗用，要用本頻道數據驗證）。
- **標題**：[references/seo.md](references/seo.md) 加三種科普標題句型；英文配音音軌列為待評估。
- **元件規格**：[motion-explainer-workflow/references/data-map-and-evidence-hud.md](motion-explainer-workflow/references/data-map-and-evidence-hud.md)（元件待建）。

## 2.58.0：立體玩具角色素材庫

- **角色素材庫**：[references/character-library.md](references/character-library.md) 收錄兩組核可角色、程式呼叫方式與不可改的特徵。
- **《滑鼠放假》範例**：`scripts/clay3d/examples/mouse-holiday/`，含官方文件畫重點。
- **旁白贅字檢查**：抓語音合成自己加的「哦、呢、哎、啊」。

## 2.57.0：立體玩具故事風引擎與兩道成片關卡

- **原始動畫引擎**：`scripts/clay3d/`，含《暖暖包不用搓》47 幕完整範例；規則見 [references/character-quest-3d.md](references/character-quest-3d.md)。
- **旁白重複唸檢查**：`scripts/build/narration_repeat_check.py` 用語音辨識比對聲音與逐字稿，抓重複、多唸與數字唸錯。
- **字幕照詞語斷行**：`scripts/build/subs_phrase.py make／check`，不切斷詞、短引號、數字與單位。

## 2.56.0：立體玩具故事風

- 參考自有成片《暖暖包不用搓》，把主題做成立體玩具主角，用闖關故事講解；真實錄影與截圖放進場景中的螢幕。
- 新影片選風格時優先列入候選，仍由使用者選定。
- 規則：[references/character-quest-3d.md](references/character-quest-3d.md)。

## 2.55.0：雙頻道四風格視覺矩陣擴充

- **AI Watch 三大主力風格**：新增 [references/ai-watch-visual-styles.md](references/ai-watch-visual-styles.md)，於既有深色立體科技 HUD（AW-1）外補齊「清透工作檯實戰風（AW-2）」與「暖米白雜誌榜單風（AW-3）」，涵蓋深度架構實作與 Top N 工具盤點。
- **自然教室進階視覺模式**：更新 [references/science-storytelling-playbook.md](references/science-storytelling-playbook.md)，新增「迷思翻案檔案模式」（膠捲劃線卡、雙視角動態圖解與雙線索驗證）與「純淨全幅紀錄片模式」（15–22 分鐘長片零 UI 雜訊留白與五層地理尺度推進）。

## 2.54.0：立體科技 HUD 動態影片

- 先找真實資料截圖，再用程式把截圖和立體元件做進畫面；畫面不出現「模擬」「示意」，改以來源標示和圖像化畫法維持誠實。
- 動畫落點直接取自旁白逐字時間，腳本唸到哪裡、元件就演到哪裡。
- 規則：[references/hud3d-motion.md](references/hud3d-motion.md)；工具與 11 幕完整範例：`scripts/hud3d/`。

## 2.53.0：科普高留存敘事與視覺製作升級（六支高流量科普實證提煉）

- **科普高留存製作手冊**：新增 [科普高留存敘事與視覺製作手冊](references/science-storytelling-playbook.md)，將六支高流量科普影片的實證亮點結構化為可重複套用的自然教室規則：四大科普敘事模型（S1 難度階梯／S2 路線站點 What-If 闖關／S3 異常偵探破案／S4 因果鏈奇觀巡禮）、反直覺數字日常尺度換算（Scale-to-Life）、全片視覺錨點母圖＋PiP 實拍小窗、中段輕量互動鉤子、10 秒懸念橋接結尾，以及公開假設邊界與資料來源的「誠實說明欄」。
- **節拍與畫面規範連動**：更新 [長片節拍規格](references/longform-beat-sheet.md) 與 [長片逐章製作與審片修正](references/chapter-production-loop.md)，納入 S1–S4 模型選擇、全片上限 3–5 次的「重大反轉極簡大字轉折卡」例外條款，以及與舊版素材分類標示區隔的左上角觀眾導航膠囊／右上角單行來源角標安全版位。
- **科普縮圖策略升級**：更新 [縮圖子技能](youtube-thumbnail-strategist/SKILL.md) 與 [strategy-and-scoring.md](youtube-thumbnail-strategist/references/strategy-and-scoring.md)，加入科普四大高點擊母型（T1 零字／少字視覺隱喻、T2 地圖／場域異常圈選、T3 科學剖面直視圖、T4 極端數值／實測雙邊對決）、標題－縮圖互補檢查與 AI 示意角標規則。

## 2.51.0：6+1 視角聯合審片、紅綠燈改片權限、永久智能素材庫與品味沉澱

- **毫秒級技術質檢與 6+1 視角審片**：新增 `scripts/build/tech_qc.py`（單幀黑屏 `blackdetect=d=0`、無聲定格 `freezedetect+silencedetect`、`ebur128` 響度與真峰值、異常／切點／大字高密度審片抽幀），並在 [成片逐段與科學動畫驗收](references/finished-video-quality-review.md) 新增 6+1 視角聯合審片清單（導演／剪輯師／音頻師／校對員／觀眾／技術質檢員，自然教室加掛「科學物理審核員」）。
- **紅綠燈自動改片與改前備份**：確立 🟢 綠燈直接修（改前自動備份至 `_backup/`、改後必複驗）、🟡 黃燈先出小樣確認再換、🔴 紅燈絕對禁碰（科學事實、已定稿口播、核定聲線與授權角標一律由使用者拍板）。
- **跨專案永久智能素材庫**：新增 `scripts/asset_library.py`（`scan`／`annotate`／`search`／`html`），建立可檢索 JSON 索引與離線 HTML 總覽，直接對接 `T0/T1/T2` 權利分級與雙頻道設定（見 [真實底圖＋程式動態層分工](references/real-base-motion-layers.md)）。
- **語意呼吸感與品味沉澱**：[長片逐章製作與審片修正](references/chapter-production-loop.md) 補上 `[停頓 Xs：懸念]` 留白保護與提示音不搶拍規則；[成效與復盤範本](references/02_成效與復盤.template.md) 新增「審片回饋與剪輯品味沉澱」表（經使用者確認才回寫全域規則）。

## 2.50.0：一律不用短網址

所有文案（YouTube 說明欄、置頂留言、臉書文、Reels、LINE）一律用完整的 `https://www.youtube.com/watch?v=<影片ID>`，Shorts 也一樣；`youtube.com/shorts/…`、`youtu.be/…`、TinyURL 等短網址都不用，Facebook 會封鎖。`preflight.py` 擋下上架文案裡的短網址，新增 `--check-links` 檢查臉書文等文字檔；`fb_post.py` 把 youtu.be 與 shorts 網址自動改成完整網址。

## 2.49.1：Shorts 置頂留言改在公開後 20:40

Shorts 排程公開後約 30 分鐘留言才開放，`youtube-publish` 的 Shorts 置頂留言提醒改排在公開日 20:40；仍停用時不改設定，等 30 分鐘再試，第二次仍停用就回報。

## 2.49.0：跨鏡旁白與辨識證據驗收

短片重組時核對句頭句尾與實際音訊；ASR 漏字視為疑點，波形相似不能證明文字內容。修補漏句後重新檢查聲畫與字幕，已上架內容先核對原影片狀態。

## 2.48.0：上架一次做完四支置頂留言、臉書與 LINE 主片介紹

`youtube-publish` 的預設範圍改為：四支影片都置頂留言（Shorts 排程中不能留言，公開當晚 20:40 由提醒補做）、Facebook 主片與 Shorts 宣傳文、三支 Facebook Reels 排程（開啟 AI 標示、上傳繁中字幕），以及把主影片介紹（只有主影片）傳到 LINE「無敵備份區」。另記錄大檔案分段上傳（瀏覽器單次上傳上限）與 Facebook 操作注意事項。

## 2.46.0：成片逐段與科學動畫驗收

2.47.0 新增 [科學動畫元件與物理原則驗證](references/science-animation-physics.md)：風流線、地球自轉與受光、3D 光錐、影子、寫實地形、手寫紀錄與原子筆動畫的共用元件（`motion-explainer-workflow/template/science-components/`），以及 `scripts/build/physics_checks.mjs` 物理自我測試、`scripts/build/asr_align_lines.py` 語音辨識分句對齊。

新增 [成片逐段與科學動畫驗收](references/finished-video-quality-review.md)，逐支檢查主片與 Shorts 的旁白、畫面、物理示意、字幕斷句和手機可讀性，記錄問題與修正後複驗；「檢查 OK 才上架」須先完成各支受影響影片的驗收。

## 2.45.0：長片節拍、成效復盤與修訂重簽

黑熊老師同意依標竿長片計畫調整技能。自然教室 15–18 分鐘長片用 `references/longform-beat-sheet.md`。開場招呼放在三拍之後；「考考你」改為建議；「黑熊觀察任務」在片尾口說並寫進說明欄；固定結語保留。這四項不套用到 Shorts。

成效表在 `references/02_成效與復盤.template.md`。數字只來自 YouTube 工作室匯出的 CSV，或老師授權的唯讀 Analytics。尼莫點與洋流的復盤是空白待辦，沒有填基準數字。

科普前製子技能升為 V1.4.0。已簽核的前製可以 `revise` 重簽單一階段，後續階段會標成需要重檢。靜默改檔仍會擋下。版本敘述從 `SKILL.md` 移到 `CHANGELOG.md`，原文保留。

## 2.44.0：Claude Code 製片、Codex 上架生圖

Claude Code 交付影片、字幕及上架文案，不生成或委外生成縮圖；Codex 上架時再依成片生成並驗收 YouTube 縮圖、Shorts 封面及 Facebook 分享圖，既有核定圖沿用；明確要求重畫時，先提出多個構圖與文案方向供使用者選擇，再生成。

## 2.40.0：真實底圖＋程式動態層分工

- 地圖、地景、天體、生物與實物一律用真實地圖或可商用圖片當底圖；找不到時才用標「示意」的 AI 生成圖。
- Claude Code 只畫隨旁白變化的動態元件（箭頭、定位點、路徑、高亮、長條、引線、淡出圖層、運鏡、字幕、角標）。
- 可商用來源清單、禁用來源、授權記錄與驗收見 `references/real-base-motion-layers.md`。

## 2.39.0：自然教室右下角改放小熊掌

- 黑熊老師的自然教室影片右下角只放核定熊掌 `assets/brand-approved/v1/blackbear-science/paw_approved.png`（約 104 px、右邊距 28 px、下邊距 24 px），不再疊黑熊老師講課角色；AI 觀測站不變。
- 規格與 ffmpeg 疊加指令見 `references/fixed-settings.md` 第四節；`scripts/build/build_video.bat` 尚未依頻道分流，自然教室改用時要先跳過講課角色步驟。

## 2.38.0：本機動態試片、畫面細修與交接

新增 [本機動態試片](references/local-motion-pilot.md)，可用現有旁白與分鏡製作可重渲染的短試片。流程涵蓋視覺修訂、關鍵詞對時、局部重渲染比對，以及把可播放版本和原始檔交接給 Claude Code／Codex。

## 2.37.0：收錄科普紀錄片前製子技能 BlackBear Science Video V1.3

- 新增子資料夾 [blackbear-science-video](blackbear-science-video/SKILL.md)：A 研究→B 腳本→C1 風格→C2 毫秒分鏡→C2.5 科學／權利審查→C3 交接 ZIP，每階段需有證據檔才能完成，不能跳關。
- `scripts/workflow_v13.py`（init／complete／status／checkpoint／restore／pack）、`audit_v13.py`（handoff／production／release 關卡）、`verify_zip_v13.py`（交接包校驗）、`render_smoke_v13.py`（720p 原創向量技術煙霧片，不可發布）。
- production／release 關卡維持 BLOCKED，直到逐鏡科學審查與素材權利有具名簽核；Claude Code／Codex 端到端與 Remotion 渲染仍標「未測試」，見 `blackbear-science-video/V13_TEST_REPORT.md`。
- 已知限制：A 階段目前會接受只寫「待撰寫」的佔位 brief；`point_nemo_claude_code_handoff_v1` 格式的交接包無法被 `audit_v13.py` 讀取。

## 2.34.0：逐句 Gemini 配音工具

- `scripts/build/gemini_tts.py`：黑熊老師聲線（Achird＋固定 Style）整組產生後切成一句一檔，去換氣／擦聲、偵測跳句。用法見 `references/fixed-settings.md` 第一節「逐句配音」。

## 2.33.0：上架流程加入 Facebook Reels

- [youtube-publish](youtube-publish/SKILL.md) 的完整批次（1 主片＋3 Shorts）在主片臉書宣傳貼文公開後，另把三支 Shorts 的直式影片發成三支 **Facebook Reels**，目的地為「陳無敵」個人檔案（2026-11-13 使用者指定）。
- 時程：以主片臉書貼文實際公開的台灣日期為 F，Reels 01、02、03 排在 F+1、F+2、F+3 的 20:00（Asia/Taipei），與 YouTube Shorts 同步。
- Reels 是影片，不以一般貼文、附圖或 YouTube 連結代替；操作前查重，儲存後逐支核實影片、目的地與排程時間，結果記入 `Facebook發布結果.md`。平台不支援排程或時間已過時標記待處理並回報，不擅自立即發布。細節見 [facebook-workflow.md](youtube-publish/references/facebook-workflow.md)。
- 上架 manifest 範例的三支 Shorts 加入 `thumbnail`（各支 `製作後/縮圖.jpg`），配合 2.31.0 的 Shorts 封面流程。
- 這些修改原本只存在使用者電腦的 Codex 技能副本，本版正式收進 repo，所有電腦同步。

## 2.32.0：旁白逐字時間與同步元件

- **`scripts/build/narration_word_timing.py`**：已知定稿旁白，用本機 whisper.cpp（medium）聽一次配音，把每個字對回旁白文字，輸出 `words.json`（每句、每字的開口秒數，精度約 0.1–0.2 秒）。畫面程式只寫落點（`S03@沉積物`、`S03@一層#2`），換配音後重跑就自動對齊。
- **兼作配音內容核對**：每句依序對上、結尾時間接近音檔長度就代表沒有離稿；「辨識差異」多半是同音字。整段辨識出現簡體、跳句或重複時，先切段帶時間碼重聽，不直接判定配音有問題（2026-11-16《臺灣天空的守望者》實例）。
- **`motion-explainer-workflow/template/narration-sync-components/`**：給時間 t 回傳 SVG 的同步元件庫（章節導覽、翻牌空位、標籤、印章、標註）與 21 秒試片；字型與逐幀渲染腳本不隨 repo 提供。
- 說明：[motion-explainer-workflow/references/narration-sync-components.md](motion-explainer-workflow/references/narration-sync-components.md)。動態圖文子技能升為 0.10.0。

## 成片後的 YouTube 縮圖

[YouTube 縮圖子技能](youtube-thumbnail-strategist/SKILL.md) v2.0 供黑熊老師的自然教室和 AI 觀測站使用。主影片與三支 Shorts 剪輯完成後，主影片縮圖 A/B/C 三款、三支 Shorts 封面、主片與三支 Shorts 的 Facebook 分享圖共 8 張，**一律交由 Codex 調用 Images 2.6 生成**，繁體中文標題直接畫在圖上並逐字核對。規劃端從成片取參考影格、寫 `codex_images_brief.md`，在 Claude Code 中以 `codex exec` 交給 Codex；候選和檢核放入 `製作後/縮圖候選/`，核定 JPEG 以 `製作後/縮圖.jpg` 交接，分享圖放 `製作後/臉書宣傳/`。不再用截幀或 `fb_cover.py` 當成品，Codex 不能用時只交付 brief。規格與指令見 [Codex 生圖交接](youtube-thumbnail-strategist/references/codex-images-handoff.md)。

## YouTube 上架技能

新增獨立技能 [youtube-publish](youtube-publish/SKILL.md)，承接各支 `製作後/` 的正式影片、上架文案、縮圖與字幕，預設直接公開 1 支長片與 3 支 Shorts。透過已登入的 YouTube Studio 執行，包含頻道核對、Shorts 相關影片連結、發布記錄與中斷續作。

將 `youtube-publish/` 複製到個人技能目錄後，可使用：`使用 $youtube-publish，將指定專案的長片和三支 Shorts 上架到指定頻道。` 首次需要登入並核實頻道；技能只在呼叫後執行，不在背景監看檔案。附離線預檢程式與 manifest 範例，尚未實測 YouTube 上傳。

## 2.28.0：整合 Motion Showreel，動態圖文改用三停點

- **本機安裝、叫用腳本**：把 [ConardLi/garden-skills](https://github.com/ConardLi/garden-skills) 的 Motion Showreel（MIT，釘選 `2b9a893`）裝到 `%USERPROFILE%\AI-Video-Tools\motion-explainer\ecosystem\garden-skills\`（`motion-explainer-workflow/scripts/install_motion_showreel.ps1`），叫用它的渲染、確定性檢查、文字框景、逐鏡動作報告、成片硬指標、工作區預覽與旁白混音；不複製上游原文。上游 lockfile 指向非公開鏡像，安裝腳本改走公開 npm registry。
- **三停點**：動態圖文類影片只在 ① 需求確認、② 風格幀、③ 匯出前停下來等使用者，其餘自己做完並自查。
- **成片硬指標**：最終檔交付前跑 `inspect.mjs qa`（尺寸、幀率、時長、幀數、音軌、黑格、−14 LUFS、真峰值），任一項 FAIL 不交付。
- **方法補強**：brief 增加對標（學什麼／不學什麼）、三種講法擇一、鉤子與記憶點、禁止清單；新增反 PPT 檢查（關字幕也看得懂）、轉場從上一鏡長出來、渲染層對照表（DOM／SVG／Canvas／WebGL／Three.js／p5.brush）、音效提示表、AI 觀測站開源專案片做法。
- **試跑**：白板手繪＋右下黑熊，14.6 秒 60 fps，用核定 Achird 樣本；確定性與 9 項硬指標全過（雲端）。新增 `motion-explainer-workflow/scripts/showreel_to_bear.py` 與 `template/showreel-whiteboard-pilot/`。Windows 本機安裝待實測。

細節見 [motion-explainer-workflow/references/motion-showreel-integration.md](motion-explainer-workflow/references/motion-showreel-integration.md)。

## 2.27.0：旁白同步動態圖文的程式實作要點

`references/image-led-motion-graphics.md` 新增「程式實作要點」：關鍵詞落點即鏡頭抵達點、快速列舉不逐詞跳鏡、引線隨運鏡換算且出框即隱藏、版位避開角色與字幕、Natural Earth 真實地圖與縮放限度、授權照片去背合成並標示示意、逐句靜幀條審查後再全片渲染。

## 2.26.0：旁白完整視覺覆蓋與圖片／地圖動態圖文

新增 `references/image-led-motion-graphics.md`，把逐句旁白覆蓋、圖片／地圖承載內容、遷徙路徑與地點運鏡、精準部位標註、免遮擋版位、免費授權素材記錄和示意合成標示列為往後影片的通用製作規格。附黑面琵鷺畫面的通用化分鏡例與可直接交接的提示詞；例子只呈現製作方法，不代替地理、生態與素材授權查證。

## 2.25.0：黑熊老師聲線定案

- 固定組合：`gemini-3.8-flash-tts`＋Achird＋固定 Style，Style 的語速改為**每分鐘約 270～290 字**（比舊的 240～260 快約 10–15%）。
- **禁止事後拉速**：用 rubberband 拉快 12～15% 雖然音高不變，亮度卻升高 8～13%，使用者聽出「不是黑熊老師的聲線」；改在 Style 寫語速讓模型直接講快。
- 新增核定參考樣本 `assets/brand-approved/v1/blackbear-science/voice/achird_reference_2026-11-03.mp3` 與量測範圍（音高約 120～145 Hz、亮度約 1200～1560），新片配音先比聽再檢核。

細節見 [references/fixed-settings.md](references/fixed-settings.md) 第一節。

## 2.24.0：Shorts 臉書宣傳文

三支 Shorts 每支都產出自己的臉書宣傳套件（中文文案、直式 1080×1350 分享圖、一鍵複製頁），文案導回長片。`scripts/fb_post.py` 新增 `--long-url`、直式分享圖支援，並優先讀新配置 `製作後/臉書宣傳/`。（原 `feat/shorts-facebook-posts` 分支的 2.19.0，與主線合併後改編為 2.24.0。）

## 2.23.0：AI 程式動態圖形提示詞與迭代

新增 `motion-explainer-workflow/references/code-motion-prompt-workflow.md`，把風格／技術／時間 prompt、5–10 秒隔離原型、可觀察問題迭代、專案配方跨題材驗證與模型公平比較接入製作流程。HTML 是互動預覽，不自動視為 MP4；正式影片仍由 HyperFrames／Remotion 匯出並走既有旁白、SRT、品牌和驗收。方法源自單一示範，模型差異未視為基準。

## 2.22.0：Awesome AI Motion 雙 repo 安裝與整合

安裝 `guanmo-ai/awesome-ai-motion` 作品索引與 `gongnyang/awesome-ai-motion` 動效卡／配方指南到 `%USERPROFILE%\AI-Video-Tools\motion-explainer\ecosystem\awesome-ai-motion\`。新增 `motion-explainer-workflow/scripts/install_motion_reference_repos.ps1` 與 `references/awesome-ai-motion-integration.md`：主影片流程可先查作品靈感，再查效果卡／配方並做獨立短片試作；第三方作品依原授權，不納入正式素材；上游 checkout 不複製進本 repo。

## 2.21.0：Motion Graphics 生態工具整合

新增 `motion-explainer-workflow/references/motion-graphics-ecosystem.md`，把 25 個 GitHub 專案依星數列出，並整理各自用途、安裝入口、授權與維護注意事項，以及在動態圖文流程中的選型位置。它們包含桌面軟體、程式庫、框架與參考型工作流，不能當成 25 個共用套件一鍵安裝；既有 Windows 安裝器仍安裝 Remotion／HyperFrames，不會靜默下載其他第三方程式。

## 2.20.0：風格導向動態圖文製作方法

新增 `motion-explainer-workflow/references/studio-style-production.md`：將風格選擇、數字化 brief、單集風格卡、結構化分鏡、可重現時間軸、靜幀審查與成片驗收整合至既有動態圖文子技能。吸收通用方法，不複製 Harry Video Studio 的程式、風格畫廊或個人素材；長短片的靜幀覆蓋按實際分鏡決定。

## 2.19.0：音樂事件驅動的 MV 選用流程

新增 `references/music-video-workflow.md`，將音樂 MV 的音樂事件分析、歌詞語意分鏡、節拍卡點、代表片段與成片驗收接入技能。這是只在音樂 MV／歌詞動畫等需求下啟用的分支；一般教學片仍使用既有旁白、配樂與剪輯流程。文件明確標示第三方工具細節需重新查證，且現有 `build.py` 尚未實作音樂分析。

## 2.18.0：自然教室選題雷達五類延伸題材

「黑熊老師的自然教室」選題雷達除了自然月曆，每輪再檢查五類題材：

| 類別 | 例子 |
|---|---|
| 🎐 自然科學相關節慶 | 中秋月亮、七夕織女星、世界濕地日、世界海洋日、黑琵保育季 |
| 🔭 天文大事 | 日月食、流星雨、行星合月、彗星、太空任務 |
| 🌏 環境生態最新議題 | 新種與新紀錄、外來種、珊瑚白化、保育成果 |
| 🧪 自然科學相關最新研究 | 近 90 天能連到國小自然概念的新論文 |
| 📚 有趣的自然科學小故事 | 科學史、生物奇聞、台灣自然史、迷思從哪裡來 |

另加入自然相關國際日月表、各類優先來源與查證規則（研究回到原始論文、預印本標示、軼事至少一個可靠來源）。細節見 [profiles/blackbear-science.md](profiles/blackbear-science.md) 與 [references/topic-radar.md](references/topic-radar.md)。

## 2.17.0：聲線一致性檢核

`scripts/build/voice_consistency_check.py` 逐句比對 Gemini 旁白的音高、亮度（頻譜重心）與音色（MFCC），標出偏離全片基準的句子，並把偏離句與不同次產生的接縫列成人工聆聽清單；是篩選工具，最後以使用者聆聽為準。

## 2.16.0：旁白驅動畫面設計

新增 `references/narration-led-visuals.md`：將定稿旁白逐句映射成畫面目的、主視覺動作、關鍵詞落點、停留與轉場，並附可直接交接動畫／剪輯代理的提示詞。文件含六支使用者提供影片的來源資訊與證據限制；以取得字幕或實際播放觀察的片段做深入分析，其他影片只列已核實的頁面資訊。

## 2.12.0：九套擴充材質

`references/advanced-animation.md` 新增 4.1 節：光影皮影戲、黑板粉筆、藍晒日光圖、立體翻翻書、桌面實物定格、燈箱沙畫、復古天文圖鑑、夜光星空、毛線刺繡。九套皆為**提案狀態**，配色、動作與成本為初估，第一次採用前先做一鏡測試，通過後再改為「已測試」。逐步引導的風格選單同步擴充為核心六套＋擴充九套。

## 2.11.0：黑熊老師的自然教室頻道定位

- 三句定位並存：主標語（頻道簡介）、身分標語（社群與片頭字卡）、選題標語（每次選題的檢核問句）
- 八個內容系列：黑熊實驗室、自然月曆、黑熊散步、一張白板看懂、自然故事屋、家裡的科學、黑熊的 AI 教具箱、老師的另一面
- 台灣自然月曆：每月季節錨點，選題先看接下來 1–2 個月
- 每月節奏（時令＋長青＋故事／老師／AI）與固定元素「考考你」「黑熊觀察任務」「迷思破解」
- 選題以時序與季節性為主，不以各校教科書版本或教學進度表排序

細節見 [profiles/blackbear-science.md](profiles/blackbear-science.md)。

## 2.13.0：動態圖文子技能與字幕改為不燒錄

新增子技能 [motion-explainer-workflow/SKILL.md](motion-explainer-workflow/SKILL.md)：旁白定稿後負責「畫面怎麼做」（定調風格卡與鎖定清單、委派任務卡、實證比例、靜幀條審片），渲染工具 Remotion 與 HyperFrames 都安裝，依分鏡選用。本版完成第 1 步：骨架、分工、`scripts/setup_windows.bat`（Windows 一次安裝）與 `scripts/preflight.py`（環境檢查）；方法文件、審片工具、樣片庫、實測與模板依建置順序補上。

| 項目 | 設定 |
|---|---|
| 分工 | 主技能：選題、腳本、配音、品牌、上架；本子技能：動態圖文畫面；`video-editing-workflow`：實拍剪輯 |
| 工作資料夾 | `%USERPROFILE%\AI-Video-Tools\motion-explainer\`（remotion／hyperframes／fonts） |
| 幀率 | 依風格在定調時鎖定：圖文與攝影機 60 fps、手作材質 30 fps、實拍為主跟隨素材 |
| 字幕 | **所有影片不燒錄**，只交付單行 SRT；`subs_oneline.py --burn` 僅在使用者要求時使用 |

## 2.10.0：嵌入字幕固定樣式與字幕安全區

字幕寫成固定設定，兩個頻道都照做，細節見 [references/subtitle-style.md](references/subtitle-style.md)：

| 項目 | 設定 |
|---|---|
| 行數 | 一次一行；橫式 ≤ 17 字、Shorts ≤ 12 字 |
| 樣式 | 白字＋黑框、淡陰影，不加底色；微軟正黑體粗體 58 級（Shorts 72 級） |
| 位置 | 水平置中、離下緣 96 px（Shorts 約在畫面高度 65%） |
| 時間 | 換行點對齊旁白停頓，每行至少 0.7 秒 |
| 字幕安全區 | y 880–1000 不放內容；`build.py` 預設 `subtitle_safe: true`，圖卡與動畫自動縮到 y 880 以上 |
| 程式 | `scripts/build/subs_oneline.py`；`build_video.bat` 最後自動產生單行 SRT 與 `_單行字幕.mp4` |
| 交付 | 無字幕版＋嵌入字幕版；YouTube 建議上無字幕版＋單行 SRT |

## 2.9.1：AI Studio 配音下載由 AI 操作

在 Google AI Studio 產生配音後，下載 WAV、確認檔案已存到電腦、改名 `S01-S02.wav` 並放進 `配音/Gemini/`，全部由 AI 操作，不再請使用者手動下載。流程與踩坑紀錄見 [references/fixed-settings.md](references/fixed-settings.md) 第一節。

## 2.9.0：觸動人心與留存的腳本規則

點閱率主要靠標題與縮圖，腳本負責讓觀眾看下去，留存再帶動推薦。新增 [references/style-guide.md](references/style-guide.md) 十條共用腳本規則與自我檢查表，並在 [profiles/ai-watch.md](profiles/ai-watch.md) 寫入 AI Watch 的套用方式：

| 規則 | 重點 |
|---|---|
| 三拍開場 | 前 30 秒：結果或衝突畫面 → 觀眾痛點 → 承諾與路線圖，招呼放在後面 |
| 觀眾當主角 | 功能是配角，「你終於可以＿＿」才是主角 |
| 懸念並兌現 | 章節結尾留鉤子；每個懸念都要在片中回答 |
| 真實卡關 | 「預期 → 實際 → 修正」段落，必須來自錄影或實驗紀錄 |
| 教學現場故事 | 有時間、地點、動作、情緒的真實小故事 |
| 節奏轉換 | 約每 45–60 秒換一次，腳本以 `[節奏轉換]` 標註 |
| 情緒弧線 | 好奇 → 期待 → 挫折 → 解決 → 成就感 |
| 結尾回扣 | 回到開場畫面、給今天能做的小行動、預告下一支 |
| 前 10 秒對上縮圖 | 縮圖承諾的東西，第一個畫面就給證據 |
| 具體留言問題 | 問得出答案的問題，回填選題雷達的需求證據 |

發布後用「觀眾續看率」曲線找下滑點，對照當下的腳本句子，把有效與無效的寫法回寫技能。這些是製作假設，不保證流量，也不能凌駕真實與可查證的原則。

---

## 2.8.0：AI 觀測站選題雷達擴充

依 2026-10-21 實際掃描的經驗，擴充 [references/topic-radar.md](references/topic-radar.md)：

| 項目 | 內容 |
|---|---|
| 新增三類題材 | 價格、方案與免費開放變動；安全、隱私與爭議澄清；教育與教師應用（AI Watch 由五類變八類） |
| 需求端訊號 | 本頻道留言、YouTube 搜尋建議、社群提問、Google Trends、研習問題；與 stars／新聞熱度分開記錄 |
| 附加評分 | 台灣可用性、需求證據、Shorts 延伸潛力各 0–2 分；核心 6 項 /12 保留，AI Watch 合計 /18 |
| 時效類型 | 每筆標示時事／長青，每輪保留 2–3 筆長青題 |
| 量化來源備援 | 雲端抓不到 GitHub／HF／HN／YouTube 時，改在使用者電腦跑腳本或用彙整來源補足，報告註明並標【待補】；`topic_radar.py` 失敗時自動附提示 |

---

## 2.7.0：AI 輔助剪輯與程式化動畫剪輯銜接

新增 `video-editing-workflow/SKILL.md` 作為可獨立使用的剪輯技能，並由本技能按素材量與剪輯任務路由。新增 [references/editing-workflow-methods.md](references/editing-workflow-methods.md) 與 [references/three-video-editing-analysis.md](references/three-video-editing-analysis.md)：彙整三份使用者提供逐字稿中的故事與分鏡設計、角色／場景連續性、素材盤點、AI 輔助粗剪、Remotion 動畫與 DaVinci 後製分工。

影片中的工具示範屬個別案例；技能把 AI 放在可檢查的粗剪和重複操作位置，保留人工確認鏡頭適用性、故事連貫、音訊與輸出的關卡。LibTV、DaVinci MCP、Remotion 等工具介面和可用能力須依當前官方資料與本機環境核對。

---

## 2.6.0：元件動畫與旁白逐句對齊

新增 [references/ui-narration-animation.md](references/ui-narration-animation.md)：UI 中有操作或教學用途的元件要有實際狀態變化；角色、鍵盤、螢幕、連動機關與遊戲角色各自有動作，語意事件依實際旁白時間觸發。加入木質程式模擬與真實錄屏的界線、左側放大黑熊講者／右側動畫版型、Flow 補段回退，以及逐句、逐元件與實際編碼影格驗收。解說文字以字幕為主。

此版整合製作與驗收契約；單集可外掛渲染。通用 JSON 轉接器和所有材質的共用渲染器尚未完成，不宣稱既有 build.py 能直接執行新契約。品牌造型、聲線及核定影音保持既有設定。

## 2.5.1：先選擇，再製作

新增 [references/guided-production.md](references/guided-production.md)：先選頻道，接受自訂題目或查證後推薦候選，再選材質、形式與時長、片頭，確認故事腳本及代表預覽後才製作完整影片。最新AI選題可依要求列10題附日期、來源、切入點與門檻。每輪只處理目前選擇，保留已選項；明確授權自行完成時不額外加關卡。未選風格不生成大量素材，預览未確認不製作全片。

## 2.5.0：進階動畫模組與溫馨材質模板

新增 [references/advanced-animation.md](references/advanced-animation.md)，整合雙頻道共用的導演、剪輯、動畫與教學規格：
- 六套核心材質：暖紙小劇場、晴日繪本、布布陪你學、木桌小世界、慢慢捏出來、暖光工作室。
- 九套擴充材質（2.12.0，提案狀態）：光影皮影戲、黑板粉筆、藍晒日光圖、立體翻翻書、桌面實物定格、燈箱沙畫、復古天文圖鑑、夜光星空、毛線刺繡。
- 九種動畫模組契約、資料分層與參數範例、字幕與主持安全區、錄屏混合、分鏡和品質驗收。
- 原版黑熊片頭繼續使用；繪本、紙藝、木作與科技桌片頭列為變體提案，保留核定Logo與角色。
- 同一18秒內容的三材質文字分鏡、相對成本、MVP及擴充順序。

**完成狀態：**工作流與規格已整合；新渲染器、JSON轉接器、新材質素材與片頭預覽尚未實作。不能直接把範例JSON送入既有build.py。片頭、配音、配樂、主持角色與頻道片尾沿用既有核定設定。

## 2.4.1：正式影片交付結構

主題根目錄下分主影片與三支Shorts，各有製作前／製作中／製作後；正式片使用台灣時間戳，上架文案整合為單一TXT，最終逐字稿獨立。詳見 [references/project-layout.md](references/project-layout.md)。

## 2.4.0：實測錄屏影片、AI 影片生成工具、旁白產生器

| 項目 | 內容 |
|---|---|
| 實測錄屏流程 | [references/real-test-workflow.md](references/real-test-workflow.md)：判定 AI 行為前一定回看錄影、先確認方案權限、實測當天檢查表、`--permission-mode default`、卡片框合成、片段表與抽格核對、分享版壓縮 |
| AI 影片生成工具 | [references/ai-animation.md](references/ai-animation.md)：Google Flow／Veo 等工具的建立角色、英文提示詞、挑選與命名；資訊動畫由程式繪製（角色表與素材 ID 依 animation-handoff.md） |
| 旁白產生器 | `scripts/build/make_narration.bat`＋`make_narration.py`：在使用者 Windows 依 `旁白資料.json` 以 Gemini Achird 兩幕一組產生 `配音/Sxx-Syy.wav`；只用標準函式庫、自動間隔 21 秒、額度用完可隔天接續 |
| 開發歷程 | [History.md](History.md)：每個版本的背景、實作案例與學到的事 |

實作案例：《AI 觀測站｜實測 Claude Mods》（2026-10-09～10）。

## 2.3.0：以證據驅動的 YouTube 成長與實測流程

新增 [references/youtube-growth-experiment.md](references/youtube-growth-experiment.md)，要求把「觀眾需求 → 產品能力查證 → 固定資料的三關公平實測 → 長片與 Shorts → 24h／72h／7d／28d 成效複盤」串成閉環。不得憑觀看數斷定推薦來源、虛構操作成果或預寫比較勝負；保留既有固定品牌與配音設定。

## 固定製作設定（2.1.0 起，兩頻道通用）

使用者 2026-10-06 定案，詳見 [references/fixed-settings.md](references/fixed-settings.md)：

| 項目 | 固定做法 |
|---|---|
| 片頭 | 黑熊老師片頭 4 秒＋定案片頭音訊（`assets/brand-approved/v1/blackbear-science/intro/`） |
| 配音 | Gemini `gemini-3.8-flash-tts`／**Achird**＋固定 Style（只換術語清單）；暫定只用 Windows Zhiwei，不用其他 TTS |
| 背景音樂 | 原創 lo-fi（`music/make_music.py` 產生），不用 Pixabay 曲當 BGM |
| 右下角識別 | **自然教室與 AI 觀測站立體玩具故事風：只放核定小熊掌**（不疊講課角色）；AI 觀測站其他風格：核定黑熊老師依配音對嘴，一般沿用右下，動畫講解可採左側放大講者／右側動畫 |
| 片尾 | AI Watch 四種主題核定片尾／自然教室熊掌片尾（`scripts/build/append_outro.py`） |
| 字幕 | 2.13.0 起不燒錄：只交付單行字幕軌 SRT（對齊旁白停頓）；y 880–1000 為字幕安全區（`scripts/build/subs_oneline.py`、`references/subtitle-style.md`） |
| 一鍵產生 | Windows：`scripts/build/build_video.bat` 複製到專案資料夾雙擊，進度寫入 `產生紀錄.log` |
| 只產生旁白 | Windows：`scripts/build/make_narration.bat`＋`旁白資料.json`（2.4.0 起） |

## 頻道模式

本技能保留原有選題、影片生成與發布流程，新增兩個互斥的頻道設定檔。每個專案先選一個頻道，避免品牌、受眾和語氣混用。

| 設定檔 | 主要內容 | 品牌規則 |
|---|---|---|
| `profiles/blackbear-science.md` | 自然科教學、AI 數位教材、教學紀錄、科展與 STEAM | 使用自然教室核定片頭片尾與黑熊老師品牌素材 |
| `profiles/ai-watch.md` | AI 趨勢、AI Coding、開源軟體、軟體／網站／App 開發 | 沿用固定設定的黑熊片頭、主持人、Achird 與原創配樂，片尾依 AI Watch 主題選擇 |

兩個頻道共用案例式教學、生活例子、術語白話解釋、操作查證、分鏡、製作與復盤。PAPAYA 電腦教室只作為公開教學結構的研究參考，不使用其 Logo、音樂、片頭、原句或縮圖素材。

## 這個技能能做什麼

從一個教學主題開始，一路帶你走完：

| 階段 | 產出 |
|------|------|
| 0. 頻道路由與選題雷達 | 先選頻道設定檔，再依自然教育或 AI／軟體內容調整來源與評分；AI Watch 掃描八類題材、加計台灣可用性／需求證據／Shorts 潛力；候選附來源、日期、時效類型、重複檢查與推薦理由 |
| 0.5 建立專案 | 主影片與三支Shorts各自的製作前／製作中／製作後；舊工具結構只留在內部工作區 |
| 0.8 SEO 關鍵字研究 | YouTube 搜尋建議（需求）＋搜尋結果競爭分析（供給）→ 機會判斷、主要與次要關鍵字 |
| 1. 選題評估 | 依頻道設定檔評估受眾需求、可信度、成果、展示、差異化與可行性，並提出一句話承諾和敘事模式 |
| 2. 操作步驟 | 收集真實操作步驟與踩坑紀錄（不編造功能） |
| 3. 腳本 | 章節表加上逐句稿（語氣、句長、語速、開場與結尾依頻道設定檔） |
| 3.5 英文逐字稿 | 依頻道與使用者需求產出中英逐字稿或字幕 |
| 4. 分鏡 | 畫面類型、鏡頭推拉、網址標籤、TIP 角標、音效；依內容調整節奏 |
| 4.5 動畫與角色預覽 | 生活例子、原創配角、逐鏡動畫提示詞與多格場景預覽；核定黑熊角色保持原設定 |
| 4.6 進階動畫模組 | 六材質、九模組、片頭變體提案、配置與驗收；獨立影片和插段分開；新渲染器待實作 |
| 4.6.5 動態圖文 | 腳本定稿後，動態圖文類影片轉讀 `motion-explainer-workflow/SKILL.md`、`references/awesome-ai-motion-integration.md`、`references/motion-graphics-ecosystem.md`、`references/studio-style-production.md`、`references/code-motion-prompt-workflow.md` 與 `references/image-led-motion-graphics.md`（作品參考、工具選型、旁白完整視覺覆蓋、圖片／地圖運鏡、prompt、分鏡與驗收） |
| 4.7 剪輯工作流 | 另用 `video-editing-workflow/SKILL.md` 處理大量素材、AI 輔助粗剪、動畫／錄屏混剪和成片驗收；本技能傳遞故事、旁白、分鏡、品牌和素材來源 |
| 5. 上架文案（SEO 版） | 依搜尋意圖與頻道語氣提出標題、說明欄、章節、Hashtag、標籤、需要時的英文文案、置頂留言與縮圖文案 |
| 6. 配音 | TTS 友善稿、固定 Achird 聲線與 Style；核定黑熊主持人依配音對嘴 |
| 6.5 一鍵產生影片 | `scripts/build/build.py`：依腳本＋畫面規格一次輸出影片（Gemini TTS 配音並自動清除頭尾雜訊、41 種圖卡含全幅照片、9 種教學模擬動畫、運鏡、7 種電影轉場、電影黑邊、配樂依相似度剪接、中英字幕、章節、品質報告）；`--voice timing` 可在沒有配音時先看畫面預覽 |
| 7. 發布 | 依頻道品牌與授權條款檢查配樂、字幕、播放清單、結束畫面導流與發布設定 |
| 7.2 製作素材包 | README、START_HERE、白名單素材清單、實測驗收資料與已有圖片；ZIP 附缺件清單、CRC 和 SHA-256 驗證 |
| 7.5 臉書宣傳文 | 影片完成時一併製作符合所選頻道品牌的宣傳文；分享圖由 Codex 調用 Images 2.6 生成，熊掌識別僅用於自然教室 |
| 7.1 成片後縮圖 | Codex 調用 Images 2.6 生成主片三款候選、三支 Shorts 封面與四張 Facebook 分享圖，逐字核對後交接上架 |
| 8. 發布後 SEO 優化 | 點閱率、流量來源、搜尋字詞報表 → 調整標題、說明欄、縮圖 |

## 共用教學方法與頻道識別

- 兩頻道片頭、配音、配樂與黑熊主持人依固定設定；片尾按頻道與 AI Watch 主題選核定素材
- 共同方法是白話、循序、帶觀眾完成一個具體成果；速度、句長、口頭禪依頻道和主題調整
- 依頻道設定檔使用自己的開場、結尾、CTA、縮圖色彩和品牌元素；不套用另一頻道的固定台詞或視覺模板

## 頻道設定檔與路由

- `references/channel-routing.md`：頻道判定、規則優先順序與共用品質要求
- `profiles/blackbear-science.md`：自然教室專屬規格
- `profiles/ai-watch.md`：AI 觀測站專屬規格
- 若兩個頻道片頭、片尾或聲音資產尚未備齊，技能仍可完成選題、腳本與分鏡，並將缺少的素材列入交付清單。
- 素材剪輯、AI 時間軸與程式動畫任務另讀 [video-editing-workflow/SKILL.md](video-editing-workflow/SKILL.md)；完整方法與三份字幕分析見 `references/editing-workflow-methods.md`、`references/three-video-editing-analysis.md`。

## 檔案結構

```
multichannel-video-workflow/
├── SKILL.md                 技能主檔（工作流程 + 核心規則）
├── video-editing-workflow/SKILL.md  獨立剪輯技能（與企劃技能共用交接契約）
├── youtube-thumbnail-strategist/   成片後縮圖、Shorts 封面與 Facebook 分享圖子技能（Codex × Images 2.6）
├── blackbear-science-video/         科普紀錄片前製子技能 V1.3：A→C3 證據關卡、檢查點還原、交接 ZIP 校驗、技術煙霧片
├── motion-explainer-workflow/       動態圖文子技能（目前 0.6.0）：SKILL.md、scripts/preflight.py、scripts/setup_windows.bat；references／template 依建置順序補上
├── README.md                本檔
├── CHANGELOG.md             版本紀錄（Keep a Changelog 格式）
├── History.md               開發歷程：每版的背景、實作案例與學到的事
├── VERSION                  目前版本號
├── tests/test_fb_post.py     Facebook 頻道隔離、選用英文與保留原稿的 CLI 回歸測試
├── tests/test_thumbnail_tools.py  縮圖 manifest（Codex × Images 2.6）與 8 種圖片尺寸檢查
├── scripts/
│   ├── topic_radar.py       抓 GitHub、Hugging Face、Hacker News 熱度原始資料
│   ├── seo_keywords.py      YouTube 搜尋建議＋競爭分析（SEO 關鍵字研究）
│   ├── pack_video_bundle.py 白名單素材 ZIP、缺件清單與完整性驗證
│   ├── md2txt.py            上架文案 .txt＋YouTube標記.txt＋置頂留言.txt
│   ├── fb_post.py           臉書文一鍵複製頁（中英雙語；上傳後可代入 YouTube 網址）
│   └── build/               一鍵產生影片：build.py、cards_lib.py（41 種圖卡版型）、anims_lib.py（教學模擬動畫）、say_batch.ps1、
│                            bear_presenter.py（黑熊老師講課）、append_outro.py（接片尾）、subs_oneline.py（單行字幕軌；--burn 才燒錄）、narration_noise_check.py（去除摩擦聲／爆音／句中換氣檢核）、voice_stem_from_timing.py（整章人聲軌）、rights_precheck.py（素材權利分級預審）、build_video.bat、make_narration.bat／make_narration.py（Gemini 旁白）
├── profiles/              自然教室與 AI 觀測站頻道設定
│   ├── blackbear-science.md
│   └── ai-watch.md
└── references/
    ├── build-pipeline.md    一鍵產生影片：指令、畫面規格格式、版型一覽、配音與額度、電影預告片風格、雜音／晃動／重疊的檢查方法
    ├── intro-spec.md        黑熊老師品牌片頭規格（含透明版、縮到角落版、浮水印）
    ├── production-notes.md  自動粗剪、浮水印規則、常見陷阱與品質檢查
    ├── topic-radar.md       選題雷達：來源清單、八類題材、需求訊號、附加評分、備援、報告格式
    ├── seo.md               YouTube SEO 規範
    ├── style-guide.md       完整風格規範（定位、標題、縮圖、片頭、結構、語氣詞庫、畫面、音樂）
    ├── fixed-settings.md    固定製作設定（片頭、Achird 配音、原創配樂、講課角色、片尾、一鍵檔、字幕）
    ├── subtitle-style.md    單行字幕、字幕安全區與 Shorts 字幕（2.10.0；2.13.0 起不燒錄）
    ├── real-test-workflow.md 實測錄屏影片流程（錄影為準、卡片框合成、片段表、旁白產生）
    ├── ai-animation.md      AI 影片生成工具操作（Google Flow 建立角色、英文提示詞、挑選命名）
    ├── guided-production.md 逐步引導選題、風格、形式、腳本、預覽與製作
    ├── advanced-animation.md 進階動畫模組：六材質、九模組、片頭選項、配置、分鏡、驗收與MVP
    ├── project-layout.md    正式主片與Shorts目錄、時間戳與整合上架文案
    ├── local-motion-pilot.md 本機動態試片、局部重渲染與成片交接
    ├── animation-handoff.md 生活化角色動畫、實測旁白分支、素材包與代理交接
    ├── templates.md         專案卡、選題、腳本、分鏡、剪輯、上架、發布、復盤範本
    └── prompts.md           縮圖與插畫生圖、TTS 聲線、英文逐字稿、選題雷達、SEO 提示詞
```

## 技能名稱與既有安裝遷移

自 2.0.0 起，GitHub repo、SKILL.md 的 `name`、新安裝資料夾與技能呼叫名稱統一為 **`multichannel-video-workflow`**。請以新名稱呼叫技能；具體呼叫語法依所用工具而定。

先前技能識別為 `papaya-style-video`；此名稱只保留在歷史紀錄與遷移說明，不再作為有效技能識別。改名不會自動搬動既有本機資料夾。

既有安裝遷移：
1. 檢查舊資料夾 `~/.claude/skills/papaya-style-video`（或專案 `.claude/skills/papaya-style-video`）的 git status，保留未提交變更與自訂素材。
2. 確認目的資料夾 `multichannel-video-workflow` 尚不存在，將原資料夾改名；若目的地已有安裝，先比對／備份，不覆蓋或直接刪除。
3. 將 remote 設為 `https://github.com/prayer168/multichannel-video-workflow.git`，以 `git pull --ff-only` 更新。遇到本地變更或分歧時先處理，不能 reset 丟棄工作。
4. 更新提示詞、快捷指令及外部引用為新技能名稱；Claude Code 重新開啟工作階段後確認新技能可用。其他工具同樣更新其 skills 根目錄中的資料夾名稱。
5. 不同時保留兩份完整技能供自動發現；舊呼叫不設隱藏別名，改用新呼叫方式。

本 repo 沒有 agents metadata、套件 manifest 或 CI 設定；SKILL metadata、安裝指令和 topic_radar.py 的 User-Agent 已同步使用新名稱。工作用 clone 的本機資料夾可以保留原路徑，不影響新安裝的技能名稱。

## 品牌素材與程式限制

2026-10-02 使用者已核定 AI Watch 四種主題片尾與自然教室熊掌片尾。正式檔案、核定範圍與來源見 [已核定片尾](assets/brand-approved/v1/README.md)，五支正式影片皆移除 DRAFT。片尾核定範圍不推導到其他資產；2026-10-06 新增的片頭、聲線、原創配樂與主持人固定設定以 `references/fixed-settings.md` 為準。歷史草案保留在 assets/brand-drafts/。

`build.py` 實際要求 `intro`、`intro_audio`、`watermark`、`bgm` 檔案，不支援 `outro`／`outro_audio` 或自動讀取 profiles。片尾可作最後一幕的畫面，但完整影音／長度需後製接入。無品牌預覽也須建立真實中性或靜音／透明檔案；不能拿待建立文字當路徑。詳見 `references/build-pipeline.md`。

臉書分享圖改由 Codex 調用 Images 2.6 生成（`fb_cover.py` 已於 2.31.0 移除）；熊掌識別只用於自然教室。`fb_post.py --channel ai-watch`／`--channel blackbear-science` 指定頁尾；不指定為中性頁尾，英文文案可省略。之後用 `--url` 更新時仍帶相同 channel。所有宣傳文案、標籤與 CTA 依本頻道。

## 安裝

**Claude Code（全域）**
```bash
git clone https://github.com/prayer168/multichannel-video-workflow.git ~/.claude/skills/multichannel-video-workflow
```

**Claude Code（單一專案）**：clone 到專案的 `.claude/skills/multichannel-video-workflow`

**Claude.ai / Claude 桌面版**：把整個資料夾壓縮成 zip → 設定 → Capabilities → Skills → 上傳

**ChatGPT GPTs / Gemini Gem / Coze / Dify**：把 `SKILL.md` 的內容貼到指令欄，`profiles/` 兩個設定檔與 `references/` 需要的文件上傳到知識庫，保留相對路徑關係

## 使用範例

```
幫我為「黑熊老師的自然教室」設計一支四年級月相教學影片，生活例子要多，確認科學說法和適用年級。
```
```
幫我為「AI 觀測站（AI Watch）」評估這個開源專案，實際檢查 GitHub README、授權、安裝步驟和限制，再設計一支白話實測影片。
```

```
幫我跑一輪選題雷達，看看最近兩週有什麼值得拍的。
```
```
帶我一步一步實測 Claude Code 的這個新功能，錄下來剪成 AI 觀測站影片；結論要以錄影為準。
```
```
幫我把這幾段角色動畫的參考圖和 Google Flow 提示詞準備好。
```
```
幫我做「Claude Skills」的 SEO 關鍵字研究，看看有沒有機會。
```
```
幫我為「AI 觀測站（AI Watch）」規劃一支 Obsidian 教學影片，用生活工作案例帶觀眾完成一個可用的筆記流程。
```
```
幫我為「黑熊老師的自然教室」把月相觀察教材寫成逐句腳本，適合四年級學生，加入生活例子與科學查證。
```
```
幫這支影片產生 5 個標題、說明欄和 3 組縮圖文案。
```
```
用電影預告片的風格，加上教學模擬動畫，把這份腳本和分鏡圖做成影片。
```
```
影片做好了，幫我做臉書宣傳文。
```
```
把定稿腳本同步產生中英對照逐字稿，再把 zh-TW.srt 轉成英文 SRT。
```

## 聲明

本技能只歸納公開影片的**結構、節奏與風格規律**，供學習與創作參考。
不包含也不應使用 Papaya 電腦教室的 Logo、片頭動畫、音樂或縮圖素材；請建立自己的品牌資產。

## 最近更新

- **2.54.1（2026-12-16）**：清除配音結尾爆音（Gemini 音檔尾端的 C2PA 標記），產生、檢查、混音三道關卡。
- **2.54.0（2026-12-15）**：立體科技 HUD 動態影片（真實截圖、逐字對時、立體動畫引擎、畫面文字關卡）。

- **2.51.0（2026-12-14）**：6+1 視角聯合審片、`tech_qc.py` 毫秒級硬檢（單幀黑屏／無聲定格／響度）、紅綠燈改片權限與自動備份、`asset_library.py` 跨專案永久智能素材庫、呼吸感停頓與品味沉澱表。

- **2.50.0（2026-12-11）**：所有文案一律使用完整 YouTube watch 網址，禁用短網址與 `/shorts/` 網址。

- **2.49.0（2026-12-10）**：跨鏡句尾、辨識結果與波形證據判讀，修復後逐支複驗。

- **2.46.0（2026-12-09）**：逐段成片、科學動畫、Shorts 手機可讀性與字幕驗收；未測項不可冒稱通過。

- **2.45.0（2026-12-06）**：長片節拍規格、長片固定元素、空白成效復盤、前製修訂重簽。子技能 V1.4.0。

| 版本 | 日期 | 重點 |
|------|------|------|
| 2.59.1 | 2026-12-19 | 證據角標、資料地圖冷開場、一手證據筆圈三個元件實作（`evidence-kit`），樣片經使用者核可 |
| 2.59.0 | 2026-12-19 | 七支高流量科普片拆解；S5 任務倒數驚險型、證據角標、資料地圖冷開場、一手證據直出、10–12 分鐘短版、科普標題句型 |
| 2.58.2 | 2026-12-18 | 主影片縮圖三方案與標題互補規則 |
| 2.58.1 | 2026-12-17 | 小熊掌列為兩頻道共用素材；AI Watch 立體玩具故事風右下角改放小熊掌 |
| 2.58.0 | 2026-12-17 | 立體玩具角色素材庫；旁白贅字檢查 |
| 2.57.1 | 2026-12-17 | 立體玩具風直式 Shorts；上架後換片實務 |
| 2.57.0 | 2026-12-17 | 立體玩具故事風引擎 `clay3d`；旁白重複唸檢查、字幕照詞語斷行 |
| 2.54.0 | 2026-12-15 | 立體科技 HUD：真實截圖＋程式動畫、畫面不寫模擬／示意、逐字對時、絢麗立體元件 |
| 2.52.0 | 2026-12-14 | Verify Content 3.2、G1–G8、科普簽核連動與複驗 |
| 2.51.0 | 2026-12-14 | 6+1 視角聯合審片、`tech_qc.py` 毫秒級硬檢、紅綠燈自動改片與備份、`asset_library.py` 跨專案永久素材庫、呼吸感與品味沉澱 |
| 2.50.0 | 2026-12-11 | 所有文案一律使用完整 watch 網址，禁用短網址與 `/shorts/` 連結 |
| 2.49.0 | 2026-12-10 | 跨鏡旁白、辨識與波形證據判讀；修復後逐支複驗 |
| 2.46.0 | 2026-12-09 | 成片逐段、科學動畫、字幕斷句及 Shorts 手機可讀性驗收 |
| 2.45.0 | 2026-12-06 | 15–18 分鐘節拍表、固定元素裁定、成效復盤範本、V1.4 修訂重簽。不預填觀眾數據 |
| 2.44.0 | 2026-11-26 | 調整製片與上架分工，Claude Code 不生圖；Codex 上架時負責圖片 |
| 2.40.0 | 2026-11-25 | 真實底圖＋程式動態層分工：底圖用真實地圖或可商用圖片，Claude Code 只畫動態元件（real-base-motion-layers.md） |
| 2.39.0 | 2026-11-24 | 自然教室右下角改放核定小熊掌，不疊黑熊老師講課角色（fixed-settings.md 第四節） |
| 2.38.0 | 2026-11-24 | 本機動態試片、畫面細修、局部重渲染與 Claude Code／Codex 交接 |
| 2.37.0 | 2026-11-24 | 收錄科普紀錄片前製子技能 BlackBear Science Video V1.3（A→C3 證據關卡、handoff／production／release 稽核、檢查點還原、技術煙霧片） |
| 2.34.0 | 2026-11-17 | 收錄逐句 Gemini 配音工具 `scripts/build/gemini_tts.py`（一句一檔、去擦聲、跳句偵測） |
| 2.33.0 | 2026-11-16 | 上架流程加入三支 Facebook Reels（陳無敵個人檔案，與 Shorts 同步排程）；manifest 範例 Shorts 加縮圖 |
| 2.32.0 | 2026-11-16 | 收錄旁白逐字時間 `narration_word_timing.py`（兼作配音內容核對）與旁白同步元件庫；新增說明文件 |
| 2.31.0 | 2026-11-15 | 主影片縮圖、三支 Shorts 封面與四張 Facebook 分享圖全部交由 Codex 調用 Images 2.6 生成；移除本機截幀渲染與 `fb_cover.py` |
| 2.30.0 | 2026-11-14 | 整合 YouTube Thumbnail Strategist V1.1，兩頻道的成片縮圖、Shorts 封面與核定稿交接 |
| 2.29.0 | 2026-11-10 | 整合 mv-director、huashu-art-motion 與 lemo-opuscar |
| 2.28.0 | 2026-11-04 | 整合 Motion Showreel（本機安裝、叫用腳本）；動態圖文三停點；成片硬指標關卡；brief 對標／三講法／記憶點／禁止清單；反 PPT 檢查、渲染層對照表、音效提示表；白板＋黑熊試跑 |
| 2.27.0 | 2026-11-04 | 旁白同步動態圖文程式實作要點：關鍵詞抵達運鏡、引線換算、版位避讓、真實向量地圖、去背合成、逐句靜幀審查 |
| 2.26.0 | 2026-11-04 | 所有影片旁白逐句視覺覆蓋；圖片／地圖運鏡、遷徙路徑、部位引線不遮主體、授權與示意合成規則 |
| 2.25.0 | 2026-11-03 | 黑熊老師聲線定案：Achird＋Style 語速 270～290 字／分、禁止事後拉速、核定參考樣本與量測範圍 |
| 2.24.0 | 2026-11-03 | Shorts 臉書宣傳文：每支 Shorts 一套臉書文案、直式分享圖與複製頁；`fb_post.py` 支援 `--long-url`、直式分享圖與新資料夾配置 |
| 2.23.0 | 2026-11-03 | AI 程式動態圖形與互動簡報：提示詞骨架、短片原型、具體迭代、配方轉移驗證、公平模型比較與正式 MP4 交接 |
| 2.22.0 | 2026-11-03 | 安裝並整合兩個 Awesome AI Motion repo：作品／來源索引與動效卡／配方指南；加入本機 checkout 安裝腳本、工作流路由及素材授權界線 |
| 2.21.0 | 2026-11-03 | 整合 25 個 Motion Graphics 開源／參考 repo：依星數列出用途、安裝入口、授權注意事項與動態圖文選型路由；不把不同類型專案混裝為共用相依套件 |
| 2.20.0 | 2026-11-03 | 動態圖文加入風格 brief／風格卡／結構化分鏡／靜幀覆蓋與成片驗收方法；只採通用流程，不複製第三方程式或個人素材 |
| 2.19.0 | 2026-11-03 | 新增選用音樂 MV 流程：音樂事件分析、歌詞語意分鏡、節拍卡點、同步驗收；明確標示工具查證與既有產生器界線 |
| 2.18.0 | 2026-10-31 | 自然教室選題雷達五類延伸題材：自然科學相關節慶、天文大事、環境生態最新議題、自然科學相關最新研究、有趣的自然科學小故事；國際日月表、來源與查證規則 |
| 2.17.0 | 2026-10-30 | 聲線一致性檢核：`voice_consistency_check.py` 逐句比對音高、亮度與音色，列出偏離句與接縫交使用者聆聽 |
| 2.16.0 | 2026-10-23 | 旁白驅動畫面設計：`references/narration-led-visuals.md` 逐句映射畫面動作與交接提示詞 |
| 2.42.0 | 2026-11-25 | 素材權利分級預審：`rights_precheck.py` 自動核對指紋、授權、人物、標誌與第三方，只把例外交給使用者 |
| 2.41.0 | 2026-11-25 | 長片逐章製作與擦聲關卡：句中換氣偵測、整章人聲軌複檢、`gemini_tts.py --pace fast／--speaker cub`、依旁白加動態元件 |
| 2.15.0 | 2026-10-22 | 去除摩擦聲／爆音檢核：`narration_noise_check.py`，配音到齊與成片前必跑 |
| 2.14.0 | 2026-10-22 | 動態圖文第一支實作（地球近日點）：Remotion／HyperFrames 同鏡實測與選用原則、實作經驗；TTS 產生後用語音辨識核對、使用者不在時改用 make_narration.bat |
| 2.13.0 | 2026-10-21 | 新增子技能 motion-explainer-workflow（動態圖文；Remotion＋HyperFrames、Windows 安裝檔、preflight 環境檢查）；所有影片改為不燒錄字幕，只交付成片＋單行 SRT |
| 2.12.0 | 2026-10-21 | 九套擴充材質（提案狀態）：皮影、黑板粉筆、藍晒、立體翻翻書、桌面實物定格、沙畫、復古天文圖鑑、夜光星空、毛線刺繡；風格選單同步 |
| 2.11.0 | 2026-10-21 | 自然教室頻道定位：三句定位標語、八個內容系列、台灣自然月曆、每月節奏與固定趣味元素；選題改以時序與季節性為主 |
| 2.10.0 | 2026-10-21 | 嵌入字幕固定樣式（一行、白字黑框、置中離下緣 96 px、對齊旁白停頓）、Shorts 字幕規格、字幕安全區（圖卡與動畫自動縮到 y 880 以上）、`subs_oneline.py` 與一鍵檔串接 |
| 2.9.1 | 2026-10-21 | AI Studio 產生與下載 WAV 一律由 AI 操作：五步流程、下載後確認檔案、改名歸檔；記錄 Run 被停用、下載位置等踩坑 |
| 2.9.0 | 2026-10-21 | 觸動人心與留存的十條腳本規則、腳本自我檢查表、AI Watch 套用範例、續看率曲線復盤；階段 3 開場改為三拍開場 |
| 2.8.0 | 2026-10-21 | AI Watch 選題雷達擴充：新增價格方案、安全爭議、教育應用三類；需求端訊號；台灣可用性／需求證據／Shorts 潛力附加評分；時事／長青標示；量化來源備援 |
| 2.7.0 | 2026-10-17 | 新增影片剪輯技能；整合素材盤點、AI粗剪、角色／場景連戲、Remotion與DaVinci分工及三份逐字稿時間碼分析 |
| 2.6.0 | 2026-10-15 | 元件狀態與旁白逐句對齊、持續角色與機關、木質UI模擬、左講者／右動畫、Flow回退與影格驗收 |
| 2.5.1 | 2026-10-14 | 加入逐步引導：頻道、自訂或推薦主題、風格、形式與時長、腳本、代表預覽，確認後製作；保留已選設定 |
| 2.5.0 | 2026-10-13 | 整合進階動畫規格：六種溫馨材質、九種模組契約、黑熊片頭變體提案、三材質文字分鏡、字幕與主持安全區、驗收與MVP；新渲染器待實作 |
| 2.4.1 | 2026-10-11 | 主片與三支Shorts交付結構、台灣時間戳、單一上架文案TXT與獨立最終逐字稿 |
| 2.4.0 | 2026-10-10 | 實測錄屏影片流程（錄影為準、卡片框合成、片段表與抽格核對）、AI 影片生成工具補充（Google Flow）、Windows 旁白產生器 `make_narration.bat`；新增 History.md；修正 2.3.0 字面 `\n` 換行；實作《AI 觀測站｜實測 Claude Mods》 |
| 2.3.0 | 2026-10-10 | YouTube 成長與實測驗證：流量來源、三關公平任務、短長影片導流、四時間點複盤 |
| 2.2.0 | 2026-10-08 | 生活化角色動畫、逐鏡動畫提示詞、分鏡預覽、實測旁白分支、Claude Code／Codex 製作交接與 ZIP 打包驗證 |
| 2.1.0 | 2026-10-06 | 固定製作設定寫入技能：黑熊老師片頭、Achird 固定 Style、原創配樂、右下角黑熊老師講課（bear_presenter.py）、片尾後製（append_outro.py）、Windows 一鍵檔；AI Watch 改用黑熊品牌；首支實作《Claude Mods vs ChatGPT Dots》 |
| 2.0.0 | 2026-10-02 | 技能識別與安裝資料夾統一改名 multichannel-video-workflow；提供既有安裝遷移說明 |
| 1.14.3 | 2026-10-02 | 五支片尾經使用者核定，正式版移除 DRAFT 並更新路徑 |
| 1.14.2 | 2026-10-02 | 依影片截圖完成熊掌片尾重建草案，待核定 |
| 1.14.1 | 2026-10-02 | AI Watch 四種主題片尾；自然教室改用原熊掌，等待素材 |
| 1.14.0 | 2026-10-02 | 新增分頻道原創品牌素材草案與重製腳本；待核定，保留正式素材缺口 |
| 1.13.1 | 2026-10-02 | 完成多頻道規則查漏、製作器實際素材欄位與片尾限制、品牌缺口及改名相容說明；Facebook 複製頁支援頻道識別與選用英文 |
| 1.13.0 | 2026-10-02 | 新增自然教室與 AI 觀測站兩個頻道設定檔、頻道路由與品牌資產隔離規則；標題、旁白節奏與英文素材改為依頻道設定，不再一律套用同一品牌 |
| 1.12.1 | 2026-10-01 | 臉書發文方式說明（避免貼出後沒有縮圖） |
| 1.12.0 | 2026-10-01 | 臉書宣傳文：影片完成時一起產生中英文案、分享圖、一鍵複製頁 |
| 1.11.1 | 2026-10-01 | 修正 TTS 頭尾雜訊、轉場凍結造成的頓挫、字卡與動畫重疊；配樂依頻譜相似度跳接 |
| 1.11.0 | 2026-10-01 | 電影預告片風格（運鏡、轉場、黑邊）、全幅照片版型、9 種教學模擬動畫、timing 預覽 |

實作範例：《讓數位工具走進科學探究》（2026-10-07 蓮潭國小研習引起動機影片）

## 版本

請見 [CHANGELOG.md](CHANGELOG.md)。

## 本版檢查

2.28.0：在雲端實際安裝釘選版 Motion Showreel 並跑上游測試（105 項：101 通過、3 略過、1 項唯讀資料夾測試因 root 權限失敗）；白板＋黑熊試跑確定性與 `inspect.mjs qa` 9 項硬指標全過，疊黑熊後再驗一次全過；`showreel_to_bear.py` 與 preflight 新檢查實跑通過；核對 README／SKILL.md／CHANGELOG.md／VERSION 版本一致與 `git diff --check`。Windows 本機安裝與 `editor.mjs` 工作區尚未實測；未複製上游 SKILL、風格檔或程式碼進本 repo。

2.26.0：核對新視覺規格含全片旁白覆蓋、圖片／地圖動作、精準不遮擋標註、來源授權與示意／實證辨別；主技能和動態圖文子技能路由、新版本摘要、更新表及四處版本字串一致；`git diff --check`。沒有把案例地點或遷徙細節寫成已查證事實。

2.23.0：核對 AI 動態圖形參考文件的來源、章節分析、雙技能路由、HTML／MP4 交付界線及模型比較限制；確認新文件與 README／SKILL.md／CHANGELOG.md／VERSION 的版本一致；檢查 `git diff --check`。未新增套件或 renderer；逐字稿包含平台自動轉錄，模型／功能描述按影片當時陳述記錄，不當作現行規格。

2.22.0：核對雙 repo 路由、安裝路徑、LICENSE／第三方素材界線與 README／SKILL.md／CHANGELOG.md／VERSION 版本一致；`git diff --check` 通過；本機淺層 checkout 需完成後確認兩 repo 的 README、LICENSE 與提交識別。沒有複製第三方 repo 進主技能 repo，也沒有把範例宣稱為已在正式片中驗證。

2.21.0：核對生態參考文件含 25 項且星數由高至低、主技能與動態圖文子技能均有路由、README 最近更新與摘要可見、README／SKILL.md／CHANGELOG.md／VERSION 版本一致；`git diff --check` 通過。只納入 repo 連結、用途與安裝／授權路由；未將 25 個第三方 repo 原始碼複製進技能，也未宣稱未安裝或未實測的工具已安裝／通過測試。

2.20.0：核對動態圖文子技能與新增參考文件的路由、README 新版摘要與最近更新表，以及 README／SKILL.md／CHANGELOG.md／VERSION 版本一致；`git diff --check` 通過。此版僅新增製作方法文件，未複製第三方程式或素材，也未新增畫廊、轉接器或檢查程式。

2.19.0：核對 `music-video-workflow.md`、SKILL.md 路由、README 新版摘要與更新表，以及 README／SKILL.md／CHANGELOG.md／VERSION 版本一致；`git diff --check` 通過。此版只新增規劃與驗收文件，未新增音訊分析程式、第三方依賴或渲染器，尚未製作完整 MV 實測。

2.12.0：核對 advanced-animation.md 4.1、guided-production.md 階段 3 與 README 的材質清單一致，以及 README／SKILL.md／CHANGELOG.md／VERSION 版本；`git diff --check` 通過。九套擴充材質只有文字規格，尚未產生代表預覽或渲染測試。

2.11.0：核對 blackbear-science.md、topic-radar.md 與 SKILL.md 階段 0／1 的選題規則一致（不再以教學進度表排序、改看自然月曆與內容系列），以及 README／SKILL.md／CHANGELOG.md／VERSION 版本；`git diff --check` 通過。此版為頻道定位與選題規則，沒有新增程式；月曆中的確切日期每年選題時重新查證。

2.9.0：核對 style-guide.md、ai-watch.md、SKILL.md 階段 3／8 與 History.md 的規則一致，確認新開場規則與既有「不把高潮放最後當硬性規則」「頻道招呼方式」沒有衝突，以及 README／SKILL.md／CHANGELOG.md／VERSION 版本；`git diff --check` 通過。此版為寫作規則與檢查表，沒有新增程式，尚未用於完整影片並以續看率資料驗證。

2.8.0：核對 topic-radar.md、ai-watch.md、SKILL.md、History.md 階段 0 的規則一致，以及 README／SKILL.md／CHANGELOG.md／VERSION 版本；`topic_radar.py` 通過語法檢查，並在雲端（GitHub／HF／HN 皆 403）實跑確認輸出附加備援提示；既有單元測試通過；`git diff --check` 通過。新評分欄位已用於 2026-10-21 AI 觀測站選題雷達的規則設計，但尚未以新格式完整重跑一輪。

2.7.0：核對三份 SRT 摘要與時間碼、技能路由、參考連結及 README／SKILL.md／CHANGELOG.md／VERSION 版本；`git diff --check` 通過。此版新增的是工作流程文件與技能說明，沒有新增程式或渲染功能，也未執行程式測試或完整影片剪輯驗收。

2.5.1：檢查技能格式、版本與新增參考鏈結；以不同階段的使用者訊息檢查流程銜接。未製作新的完整影片，2.5.0渲染器仍為待實作設計。

2.5.0：規格、路由與參考鏈結整合；核對既有產生器和品牌檔案，檢查版本一致性、技能格式與新JSON示例。未執行新動畫渲染或服務API，不將設計版宣稱為可執行模組庫。

2.4.0：`make_narration.py` 已做語法檢查與無金鑰路徑測試；同一份程式（固定路徑版）已交付使用者 Windows 使用，實際呼叫 Gemini 待使用者執行後確認。卡片框合成、片段表與分享版壓縮流程已用於《實測 Claude Mods》預覽 v0.1～v0.4（7:14，1920×1080）。Google Flow 流程為首次導入，以使用者截圖為準逐步帶操作。

2.2.0：素材打包已測試中文檔名、ZIP CRC 與 SHA-256、待補清單、必填缺件、危險路徑與符號連結拒絕；以 Docker 題目完成流程驗證。未執行本版完整影片渲染或平台發布。首頁版本、VERSION、SKILL.md 與 CHANGELOG 已同步。

2.1.0：`bear_presenter.py` 已在雲端容器以 45 秒片段實測（對嘴、手勢、片頭不出現角色）；`build_video.bat` 的 build／配音流程已在使用者 Windows 實跑。

執行 `python -X utf8 -m unittest discover -s tests -v` 驗證 Facebook 頻道頁尾、無英文輸入、HTML 跳脫、連結更新與原稿／多次匯出保留；執行 `python -X utf8 -m compileall -q scripts tests` 檢查 Python 語法。文件以版本比對、資源路徑／連結、表格欄位、程式碼區塊、舊規則搜尋與 `git diff --check` 檢查。

1.13.1 更新未執行 Gemini API 配音、完整教學影片渲染或平台發布；1.14.0 已實際生成並驗證三支品牌短片草案，未執行旁白 API 或發布。外部品牌素材未找到實檔，素材狀態已據實標示。原有 build、TTS、字幕、SEO、上架文字轉換與熊掌分享圖程式均保留。
