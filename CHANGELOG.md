# Changelog

## 2.59.1 — 2026-12-19

依使用者核可，把三個元件收進動態圖文子技能（0.11.1）：
- 新增 `motion-explainer-workflow/template/science-components/evidence-kit/`：`components.mjs`（EvidenceHUD、資料卡、小熊掌、手繪筆圈）、`render.mjs`（逐格送 ffmpeg、`--stills` 靜幀）、三支樣片程式、README 與樣片授權紀錄。
- `motion-explainer-workflow/references/data-map-and-evidence-hud.md`：狀態改為已實測，補試作紀錄與實作重點；`gap`／`section` 版型待做。

## 2.59.0 — 2026-12-19

依使用者指示，拆解七支高流量科普片並把可轉用的手法寫進技能：
- 新增 `references/seven-video-viral-science-analysis.md`：數據快照、逐片畫面觀察、可轉用與不採用的手法（抽樣分析，未取得逐字稿與留言）。
- `references/science-storytelling-playbook.md`：敘事模型擴為 S1–S5（新增 S5 任務倒數驚險型）；新增第八節「證據前置與任務敘事」——證據角標系統、資料地圖冷開場、一手證據直出；原第八節品牌界線改為第九節。
- `references/longform-beat-sheet.md`：敘事模型加 S5；新增 10–12 分鐘短版節拍表（11:00、約 2,730 字，實驗用）。
- `references/seo.md`：新增自然教室三種科普標題句型（故事懸念＋具體數字、為什麼不可能／為什麼不、如果……會怎樣）；英文配音音軌列為待評估。
- `motion-explainer-workflow`（0.11.0）：新增 `references/data-map-and-evidence-hud.md`，EvidenceHUD、DataMapOpener、SourcePen 三個元件規格；元件與樣片待建。

## 2.58.2 — 2026-12-18

依使用者指示，將主影片高點擊縮圖三方案與標題互補格式寫入上架與縮圖子技能：
- `youtube-publish/SKILL.md`（v1.0.1）：新增主影片縮圖三款預設方案（方案 1 極端左右對比型、方案 2 反直覺實測特寫型、方案 3 主持人情緒＋破除迷思型）、共同排版鐵律（4–8 字、手機 200px 可讀、右下角淨空）及「標題 × 縮圖不重複」互補格式，可直接用於 YouTube A/B 測試。
- `youtube-thumbnail-strategist/references/strategy-and-scoring.md`：將 A/B/C 候選分工對齊方案 1、2、3 構圖骨架與排版規則。

## 2.58.1 — 2026-12-17

依使用者指示，右下角改用小熊掌並收進素材：
- 新增 `assets/common/paw/`：小熊掌原檔、1920×1080 疊加圖與用法。
- `references/fixed-settings.md` 第四節、`character-quest-3d.md`、`character-library.md`、`subtitle-style.md`、`ai-watch-visual-styles.md`、`profiles/ai-watch.md`：AI Watch 立體玩具故事風（AW-4）改放小熊掌，不疊講課角色；AW-1～AW-3 不變。
- `scripts/clay3d/examples/mouse-holiday/`：範例改用小熊掌，移除講課角色與嘴型檔。

## 2.58.0 — 2026-12-17

依使用者指示，把核可的角色寫進素材庫：
- 新增 `references/character-library.md`：《滑鼠放假》Q版角色組與《暖暖包不用搓》角色組的呼叫方式、代表意義、不可改特徵、使用規則、新增步驟。
- 新增 `scripts/clay3d/cast.js`（Q版角色）、`scripts/clay3d/examples/mouse-holiday/`（演出範例）、`assets/characters/clay3d/`（角色一覽與定裝圖）。
- `scripts/build/narration_repeat_check.py`：語音自己加的贅字列為不通過；支援 sense-voice 模型，沒有逐字時間的模型會直接說明。
- `scripts/build/subs_phrase.py`：英文結尾的字幕延到人聲停，不再提早消失。
- `tests/test_narration_filler.py`：贅字檢查測試。

## 2.57.1 — 2026-12-17

把《暖暖包不用搓》三支 Shorts／Reels 的做法與換片經驗寫回技能。
- 新增 `scripts/clay3d/vertical/`：用主片的 3D 場景重新取景成 1080×1920，標籤自動移進直式安全範圍；附剪輯、混音範例。
- `scripts/clay3d/lib.js`、`kit2.js`：加入 `view(cam)` 掛點，橫式輸出不變。
- `references/character-quest-3d.md`：第十二節補換片順序，新增第十三節直式 Shorts。
- `youtube-publish/references/studio-workflow.md`：補分頁休眠、使用者自行貼路徑選檔、上傳後再回填文案的做法。

## 2.57.0 — 2026-12-17

依使用者指示，把《暖暖包不用搓》的做法與上架後的修正寫進技能（接在 2.56.0 的風格規格之後，補上它標示「待補」的原始程式）。
- 新增 `scripts/clay3d/`：three.js 角色動畫引擎、演技與道具、逐字對時、抽格與可續跑的一鍵渲染、音效自動落點，附 47 幕完整範例。
- `references/character-quest-3d.md`：補第九～十二節（把腳本變成戲、引擎與全片流程、三條成片硬規則、上架後改錯）。
- 新增 `scripts/build/narration_repeat_check.py`：語音辨識比對旁白與逐字稿，抓重複唸、多唸、數字唸錯。
- 新增 `scripts/build/subs_phrase.py`：字幕照標點與詞語斷行，並檢查切斷的詞、短引號、重疊、過長。
- `references/subtitle-style.md`、`fixed-settings.md`、`finished-video-quality-review.md`、`youtube-publish/SKILL.md`：兩道關卡列為必做。
- `tests/test_subs_phrase.py`：字幕斷行測試。

## 2.56.0 — 2026-12-17

依使用者指定，以自有成片《暖暖包不用搓》作為之後新影片可參考的風格：
- 新增 `references/character-quest-3d.md`：立體玩具主角、闖關結構、視覺規格、動作節奏、真實錄影放進場景的方法、與固定設定的關係、流程與驗收。依據為成片靜止畫面取樣；聲音與原始場景程式待補。
- `references/ai-watch-visual-styles.md`、`profiles/ai-watch.md`：AI Watch 風格矩陣擴為四種，新增 AW-4。
- `references/guided-production.md`：第 3 階段優先把本風格列入候選，仍由使用者選定。
- 右下角識別依頻道分流不變：自然教室小熊掌、AI Watch 講課角色。

## 2.55.0 — 2026-12-16

依使用者核定之 Phase 1 升級計畫（實證拆解四支高表現參考影片後擴充雙頻道視覺風格矩陣）：
- **新增 `references/ai-watch-visual-styles.md`**：為 AI 觀測站建立三大主力風格選型矩陣（AW-1 深色立體科技 HUD、AW-2 清透工作檯實戰風、AW-3 暖米白雜誌榜單風），納入淺色文件樹＋紅綠 Diff 批註、實測倍速膠囊、暖米白紙底＋立體紅字排名轉場、固定頂部進度／星數抬頭、單工具單隱喻四拍分鏡與中段里程碑卡，並遵守不寫「模擬／示意」、獨立 SRT 與安全區規則。
- **更新 `references/science-storytelling-playbook.md`**：新增第七節「兩種進階視覺模式」——「迷思翻案檔案模式」（雙線索交叉驗證骨架、舊迷思復古膠捲劃線卡、檔案座標抬頭、側視＋俯視雙視角動態圖解與實測進度條）與「純淨全幅紀錄片模式」（15–22 分鐘長片零 UI 雜訊留白與五層地理尺度推進）。
- **同步更新** `SKILL.md`、`profiles/ai-watch.md`、`references/guided-production.md`、`VERSION`、`README.md` 與 `CHANGELOG.md`。

## 2.54.1 — 2026-12-16

依使用者指示，把「清除爆音」寫進技能。
- `scripts/build/narration_noise_check.py`：新增「檔尾中繼資料爆音」，依 C2PA 標記的起訖位元組精準切除，緊貼人聲也抓得到；新增只列出不自動修的「疑似滿刻度雜訊」；新增 `--strict` 與修後自動複檢。
- `scripts/build/make_narration.py`、`gemini_tts.py`、`build.py`：寫檔前先拿掉標記。
- `scripts/hud3d/mix.py`：旁白還有可修雜音就停止混音。
- `references/fixed-settings.md`、`hud3d-motion.md`、`chapter-production-loop.md`、`SKILL.md`：列為必做。
- `tests/test_narration_metadata.py`：4 項測試。

## 2.54.0 — 2026-12-15

依使用者指示，把《Muse 可以放心用嗎？》的做法加入技能。
- 新增 `references/hud3d-motion.md`：先找真實資料截圖再用程式寫畫面、畫面不出現「模擬」「示意」、動畫逐句對齊腳本、絢麗立體科技感；附截圖規則、流程、版面、驗收與踩坑。
- 新增 `scripts/hud3d/`：`kit.js` 立體動畫引擎、`align_narration.py` 逐字對時、`capture.py` 抽格與輸出、`mix.py` 混音、`check_screen_text.py` 畫面文字關卡、場景範本與 11 幕完整範例。
- `references/image-led-motion-graphics.md`、`references/chapter-production-loop.md`、`references/guided-production.md`、`references/finished-video-quality-review.md`、`profiles/ai-watch.md`：銜接新規則，說明與既有標示規則的分工。

## [2.53.0] - 2026-12-15
依使用者核定之五步升級計畫（實證拆解六支高流量科普長片後提煉七大亮點，全面融入自然教室製片流程）：
- **新增 `references/science-storytelling-playbook.md`**：收錄四大科普高留存敘事模型（S1 難度階梯遞增、S2 路線站點／What-If 闖關、S3 異常現象偵探破案、S4 因果鏈奇觀巡禮）、反直覺數字日常尺度換算（Scale-to-Life）對照與視覺對比規則、全片視覺錨點母圖＋PiP 實拍小窗＋左上角章節進度膠囊、重大反轉極簡大字轉折卡、中段自然互動鉤子、10 秒懸念橋接結尾，以及公開假設邊界／重算方法／資料來源的「誠實說明欄」範本。
- **更新 `references/longform-beat-sheet.md`**：於節拍表與 B／C1／C2 交付項整合 S1–S4 模型、日常尺度換算（至少 4 處）、視覺錨點母圖、中段互動鉤子與 10 秒懸念橋接下集。
- **更新 `references/chapter-production-loop.md`**：明訂「重大反轉極簡大字轉折卡」（全片上限 3–5 次、單句 ≤18 字、停留 2–3 秒）為純文字卡禁止條款的明確例外，並區分正式版拿掉的「內部鏡號／分類標示」與選用的「左上角觀眾導航膠囊／右上角單行來源角標」安全版位。
- **更新 `youtube-thumbnail-strategist/SKILL.md` 與 `references/strategy-and-scoring.md`**：新增自然教室四大高點擊科普縮圖母型（T1 視覺隱喻、T2 地圖／場域異常圈選、T3 科學剖面直視圖、T4 極端數值／實測雙邊對決）、標題－縮圖互補檢查、不恐嚇語氣紅線與 AI 概念圖誠實角標。
- **同步更新 `VERSION`、`SKILL.md`、`README.md`、`CHANGELOG.md`**。

## 2.52.0 — 2026-12-14

整合 Verify Content 逐鏡查證與八關驗收。保留原有流程。

## [2.51.0] - 2026-12-14
依使用者核定之三階段升級計畫（整合自審片工程化、紅綠燈權限、跨專案素材庫與品味沉澱）：
- **階段一（技術質檢與紅綠燈審片）**：
  - 新增 `scripts/build/tech_qc.py`：以 FFmpeg 執行單幀黑屏偵測（`blackdetect=d=0` 抓 33ms 單幀黑屏）、畫面定格與靜音交集偵測（`freezedetect`＋`silencedetect`）、響度與真峰值檢查（`ebur128=peak=true`），支援異常段／切點前後各 3 幀／大字秒數高密度抽幀，輸出 JSON 與 6+1 視角聯合審片清單 Markdown。
  - 更新 `references/finished-video-quality-review.md`：加入 6+1 視角聯合審片清單（導演、剪輯師、音頻師、校對員、觀眾、技術質檢員，自然教室加掛第 7 視角「科學物理審核員」）與 🟢／🟡／🔴 紅綠燈改片權限表＋改前自動備份至 `_backup/` 規範。
- **階段二（跨專案永久智能素材庫）**：
  - 新增 `scripts/asset_library.py`：提供 `scan`、`annotate`、`search`、`html` 四個子指令，建立可跨專案複用的真實素材 JSON 索引與離線可篩選 HTML 總覽，整合雙頻道標記與 `rights-tiered-review.md` 的 T0/T1/T2 權利分級與使用限制，並強制區分 `needs_description` 與 `ready`。
  - 更新 `references/real-base-motion-layers.md` 接入永久智能素材庫指令與複用限制規範。
- **階段三（語意呼吸感與品味沉澱）**：
  - 更新 `references/chapter-production-loop.md`：明確規範 `[停頓 Xs：懸念]` 刻意留白不可被靜音裁切誤刪，且提示音／轉場音／卡點音不得早於對應口播字或畫面出現。
  - 更新 `references/02_成效與復盤.template.md`：新增「審片回饋與剪輯品味沉澱」對照表，結案時整理改前／改後規則草案，須經使用者確認後才回寫至頻道設定檔或風格指南。
- 同步更新 `VERSION`、`SKILL.md`、`README.md`、`CHANGELOG.md`。

## [2.50.0] - 2026-12-11
依使用者指示（2026-12-11）：Facebook 會封鎖短網址，**一律不用短網址**。
- `SKILL.md`、`youtube-publish/SKILL.md`、`youtube-publish/references/facebook-post-safety.md`：原「不使用 TinyURL」擴大為所有短網址，包含 `youtube.com/shorts/…`、`youtu.be/…`；所有文案（說明欄、置頂留言、臉書文、Reels、LINE）一律放 `https://www.youtube.com/watch?v=<影片ID>`，Shorts 也一樣；已排程貼文出現短網址要改掉。
- `youtube-publish/scripts/preflight.py`：上架文案含短網址列為錯誤；新增 `--check-links <文字檔…>`，發臉書文前檢查。
- `scripts/fb_post.py`：`--url`／`--long-url` 的 youtu.be 與 shorts 網址自動改成完整 watch 網址，其他短網址直接拒絕。
- 測試：`tests/test_youtube_publish_preflight.py` 新增短網址案例，`tests/test_fb_post.py` 改驗完整網址。

## [2.49.1] - 2026-12-10
- `youtube-publish/SKILL.md`：Shorts 置頂留言的補做提醒從公開日 20:05 改為 20:40。《消失的冬天》Shorts 1 於 20:00 公開後，Studio 顯示留言開啟，但 Shorts 頁面到 20:05 仍是「留言功能已停用」，20:38 才開放。新增處理方式：仍停用時不改影片設定，等 30 分鐘再試，第二次仍停用就回報使用者。

## [2.49.0] - 2026-12-10
補強跨鏡旁白剪接驗收：依實際音訊核對句頭句尾，辨識漏字只列疑點，波形相似只證明音訊相似；重複同模型辨識非獨立確證。短片若漏句，優先從原始人聲恢復，重排畫面和字幕並複驗；已上架先核對 ID 與狀態，避免重複上傳。

## [2.48.0] - 2026-12-09
依使用者在《消失的冬天》上架後的指示，把上架的配套動作寫成預設：
- `youtube-publish/SKILL.md`：上架預設包含四支置頂留言、Facebook 宣傳貼文、三支 Facebook Reels 排程與 LINE「無敵備份區」主影片介紹，不再逐項詢問。排程中的 Shorts 是私人影片，YouTube 不開放留言，改在各自公開日 20:05 以提醒補做；state 新增 `pinned_comment`。新增「LINE 無敵備份區」一節：只傳主影片介紹（標題、說明欄開頭、網址），其他都不放；用剪貼簿貼上整則訊息，避免換行即送出。
- `youtube-publish/references/studio-workflow.md`：新增「大檔案分段上傳」，瀏覽器擴充功能單次上傳上限約 3.8 MB 時，切塊送入頁面、比對 SHA-256 後再交給上傳欄位；字幕與縮圖直接送隱藏 input；元素參照一律用剛查到的。
- `youtube-publish/references/facebook-workflow.md`：新增實作注意：沒有交付臉書文時的改寫方式、用貼上事件保留分段、排程 Shorts 宣傳文要移除顯示 404 的連結預覽、Reels 的字幕檔名與 AI 標示（Meta 對寫實 AI 旁白的要求）、Content Library 核對排程。
- `youtube-publish/references/facebook-groups.md`：AI 實作與創作社群完成查核（使用者為管理員、無社團規則、說明歡迎分享作品），狀態改為可發。

## [2.47.0] - 2026-12-09
依《消失的冬天》審片回饋（地球沒自轉、亮面沒對太陽、手電筒方向錯、風用直線箭頭、山太粗糙、影子方向錯、日記與紀錄表空白）新增：
- `references/science-animation-physics.md`：旁白講到就演出；各現象禁止與正確畫法對照表；物理驗證流程；語音辨識分句；Shorts 直式取景。
- `motion-explainer-workflow/template/science-components/science_components.js`：`windFlow`、`pressureCell`、`islandObstacle`、`terrainFlow`、`flashSetup`／`camera`、`shadowOffset`、`earthLightBucket`、`writeText`／`penLoop`／`ballpoint`。
- `scripts/build/physics_checks.mjs`：21 項物理自我測試（高低壓旋向、島嶼繞流、迎風坡上升、光斑 1/cosθ、影子方向與長度、地球受光）。
- `scripts/build/asr_align_lines.py`：sherpa-onnx 中文語音辨識＋動態規劃對齊逐字稿，修正句尾跨鏡頭導致 Shorts 漏句。
- `SKILL.md`、`README.md`、`references/finished-video-quality-review.md` 接入。

## [2.46.0] - 2026-12-09
新增成片逐段與科學動畫驗收參考：主片及每支 Shorts 對照實際版本檢查畫面、旁白、物理示意、字幕斷句、手機可讀性與修正後複驗；剪輯及上架技能接入。未實測項不可標為通過；使用者要求檢查 OK 才上架時，未完成或失敗的受影響影片不可公開或排程。

## [2.45.0] - 2026-12-06
黑熊老師同意依 2026-12-06〈自然教室標竿長片〉計畫第 7 節修改技能，並加上第 15 條修訂重簽。沒有填寫任何觀眾數據或新的科學事實。沒有改已公開的影片。

### 建議對照
1. 新增 `references/longform-beat-sheet.md`（計畫第 5 節）。子技能 `blackbear-science-video/SKILL.md` 的 B、C1、C2 連到這份節拍表、`profiles/blackbear-science.md` 與 `references/style-guide.md`。根 `SKILL.md`「收集可驗證的內容」改為指向該檔。
2. 長片固定元素寫進 `profiles/blackbear-science.md` 與 `references/style-guide.md` 自我檢查表，並註明長片適用、Shorts 不適用。開場招呼放在三拍之後；「考考你」是建議項；「黑熊觀察任務」片尾口說並寫進說明欄；固定結語保留。`references/intro-spec.md` 同步。
3. 新增 `references/02_成效與復盤.template.md`。數據只來自 YouTube 工作室 CSV 或老師授權的唯讀 Analytics。尼莫點與洋流的復盤是空白待辦：`references/reviews/待辦-尼莫點-成效與復盤.md`、`references/reviews/待辦-如果洋流停止了-成效與復盤.md`。不預填基準數字。`references/youtube-growth-experiment.md` 第 5、7 節與根 `SKILL.md` 第 8 節已改。
4. `references/style-guide.md` 自我檢查表加入可量測項：主題名詞與標題承諾在 30 秒內、10 秒內一個真實畫面、靜音看 30 秒能懂主題。
5. 同一份風格指南補上節奏轉換類型（小熊吐槽、反問觀眾、比喻、換真實資料、互動比對）。長片約每 5 分鐘一個重啟點，並寫進節拍表。
6. `blackbear-science-video/scripts/audit_v13.py` 新增旁白空白、單鏡超過 8 秒、字數與時長偏差超過 10%、chapter 不足、語速超出 270–310 字／分。全部是 WARNING，不是 BLOCKER。
7. `shots.csv` 選用 `speaker`、`beat_id`、`retention_device`、`sync_keyword`、`reality_label`。缺欄的舊專案照樣通過。見 `workflow_v13.py` 與 `references/handoff_spec.md`。
8. manifest 選用 `timing_source`（`planned` 或 `tts_actual`）。`recalc-timing` 記錄配音後時長，不改 `original/` 與 `shots.csv`。
9. 子技能接受 `自動預審（分級規則 v1，使用者授權）` 作為 T0／T1 審查者。T2 不能用這句充當審查者。`rights_decisions.csv` 選用 `tier`、`attribution_required`、`modifications`。
10. `templates/TASKS.md`、`templates/CLAUDE.md`、`templates/AGENTS.md`、`CLAUDE_HANDOFF.md` 改為逐章循環，引用 `narration_noise_check.py`、`check_sync.py`、`rights_precheck.py`、`inspect.mjs qa`。預設 1920×1080。`references/master_prompt.md` 標明 4K 不是預設。
11. `init --channel blackbear-science` 使用 1080p、990000 毫秒與章節範本。科學與幽默比例改讀頻道設定檔的「科學與幽默比例：70:30」。不帶頻道時仍是 20 秒、3840×2160。
12. `references/seo.md`：片頭併入第一章，片尾不列章。`references/subtitle-style.md` 與 `scripts/build/subtitle_gap_check.py`：旁白時段字幕空白超過 3 秒要說明。
13. `claims.csv` 選用 `confidence_wording`。有填但主張沒有保留該用語時只警告。只改範本、頻道查證說明與檢查，不改已公開影片。
14. 根 `SKILL.md` 開頭的版本敘述移到本檔下方「自 SKILL.md 移入的版本敘述」。原文沒有刪句。
15. `workflow_v13.py revise`：可重簽單一階段，記錄原因、審查者、修改前後雜湊；後續已簽核階段改為 `NEEDS_RECHECK`。`state/phase_revisions.jsonl` 只追加。靜默改檔仍由 `PHASE_EVIDENCE_DRIFT` 或修訂鏈不符擋下。

子技能版本升為 V1.4.0，見 `blackbear-science-video/CHANGELOG.md`。

## 自 SKILL.md 移入的版本敘述（2.45.0，建議 #14）

以下是 2026-12-06 從根 `SKILL.md` 開頭移出的原文，包含當時的「目前版本」行與 2.44.0 到 2.6.0 的敘述。結構化條目仍在本檔後續各版。兩邊都保留。

目前版本：2.44.0（2026-11-26）。**分工更新**：Claude Code 完成影片、字幕、逐字稿、權利紀錄及上架文案後即可交付，不生成縮圖、Shorts 封面或 Facebook 分享圖，也不在製作階段呼叫 Codex 生圖；使用者交給 Codex 上架後，由 Codex 讀取成片與文案，依縮圖子技能生成、驗收並上架所需圖片，沿用已核定圖片。kwAt 最小回傳第 1 格、快彈簧需留間距（2.43.1）。2.43.0：**旁白與動畫要同步、畫面不可留白**：時間軸存每個字的實際發音影格（`scripts/build/char_marks.py`），`kwAt()` 提前 10 格觸發、彈出動畫約 8 格到位、場景內延遲 ≤5 格，成片用 `scripts/build/check_sync.py` 互相關驗配音位置；非實拍鏡頭一律墊動態底層（`assets/remotion-kit/ambience.tsx`：光束、焦散、海洋雪、氣泡、海帶珊瑚、遠景生物），概念卡內要有會動的小場景，抽象量畫成過程，不可只有方框與文字。本機 whisper 太慢時改走 `tts_raw.py`＋有提示對齊＋`resplit_voice.py`。見 `references/chapter-production-loop.md` 第七～九節。2.42.2：**旁白畫面不可只有文字、方框、箭頭**：每句旁白講到的東西與過程都要畫成細緻、會動的圖像（細緻太空器、碎片粒子、電漿尾焰、軌道變化、解體），放在真實底圖上，文字只留關鍵詞；抽影格時主畫面是文字或流程圖就重做，見 `references/chapter-production-loop.md` 第三節。2.42.1：**正式版不放左上角素材分類標示與鏡號**（必要的「實拍：…非○○」「示意」說明留在各鏡角標與說明欄）；**鏡頭節奏再收緊**：配音後留白 ≤0.35 秒、頭 0.15／尾 0.25 秒、轉場淡入淡出 4 影格、純畫面鏡 60%（至少 4 秒）。見 `references/chapter-production-loop.md` 第二、六節。2.42.0：**素材權利分級預審**：成片後用 `scripts/build/rights_precheck.py` 自動重查檔案指紋、原頁授權、人物（含人臉偵測）、標誌、第三方署名，T0 免審／T1 自動通過直接標 APPROVED，只把 T2 例外附建議交給使用者（`references/rights-tiered-review.md`）。2.41.3：Shorts 說明欄的完整版連結交付時寫 `{{LONG_VIDEO_URL}}`，上架時由 `youtube-publish`（Codex）在主片公開後補上實際網址（見 `youtube-publish/SKILL.md`）。2.41.2：**縮圖在 Claude Code 直接調用 Codex**：`codex exec` 在本機純英文路徑工作資料夾執行（雲端硬碟路徑會讓沙箱失敗）、先測額度、產出後回 Claude Code 驗收再複製回交付資料夾，不必切換視窗，見 `youtube-thumbnail-strategist/references/codex-images-handoff.md`。2.41.1：whisper 對齊加逾時、整片逐章製作踩坑（漏念整句、整章人聲軌、public 同步）見 `references/chapter-production-loop.md` 第五節。2.41.0：**長片逐章製作與擦聲關卡**：每章做完先跑擦聲檢核（逐檔＋`voice_stem_from_timing.py` 整章人聲軌），「摩擦／爆音」「句中換氣／擦聲」都 0 處才交片、才做下一章；`narration_noise_check.py` 新增句中換氣偵測與爆音併段，`gemini_tts.py` 新增 `--pace fast`（約 300 字／分）、`--speaker cub`（小熊 Laomedeia）並自動清理；依旁白關鍵詞加動態元件、角色台詞要配音。見 `references/chapter-production-loop.md`。2.40.1：照片與影片素材一律先找可商用的真實檔案（由 Claude 自行決定），真的找不到才回報「沒有」，再調用 Codex API 生成標「示意」的圖。2.40.0：**真實底圖＋程式動態層分工**：地圖、地景、天體、生物與實物一律用真實地圖或可商用圖片當底圖（Copernicus Sentinel、NASA、Natural Earth、GEBCO、OpenStreetMap、國土測繪中心開放圖層、CC0／CC BY 照片），找不到時才用標「示意」的 AI 生成圖；Claude Code 只畫隨旁白變化的動態元件（箭頭、定位點、路徑、高亮、長條、引線、淡出圖層、運鏡、字幕、角標），不從零畫地圖或地景。素材由 Claude 自行挑選下載（使用者授權），`assets/licensed/sources.json`＋`CREDITS.md` 記錄授權，畫面標來源。見 `references/real-base-motion-layers.md`。

2.39.0（2026-11-24）：**自然教室右下角改放小熊掌**：黑熊老師的自然教室影片右下角只放核定熊掌 `paw_approved.png`（約 104 px、右下各留 28／24 px），不再疊黑熊老師講課角色；AI 觀測站不變。規格與 ffmpeg 疊加指令見 `references/fixed-settings.md` 第四節；`build_video.bat` 尚未依頻道分流。

2.38.0（2026-11-24）：新增本機動態試片的畫面驗收、局部重渲染及成片後代理交接。見 [本機動態試片](references/local-motion-pilot.md)。

2.37.0（2026-11-24）：**收錄科普紀錄片前製子技能 BlackBear Science Video V1.3**：`blackbear-science-video/` 提供 A→C3 階段關卡（不能跳關）、來源／主張／鏡頭／素材 ID 對應、逐鏡科學審查與權利決定、`original/` 雜湊鎖、檢查點與還原、交接 ZIP 校驗及 720p 原創向量技術煙霧測試；production／release 關卡一律維持 BLOCKED 直到具名審查者簽核。入口見 `blackbear-science-video/SKILL.md`。

2.36.1（2026-11-19）：**不使用 TinyURL 短網址**（2026-11-19 使用者指定）：YouTube 說明欄、置頂留言、臉書文、Reels、LINE 分享等所有文案一律放原始完整網址（例如 `https://www.youtube.com/watch?v=…`），其他第三方短網址也不用；既有文案出現 tinyurl.com 時改回原網址。

2.36.0（2026-11-19）：**多社團發布**：安全規範新增 D2 節，同一支影片發到多個臉書社團時，依社團讀者改寫（不是換字躲偵測）、依建議間隔分散發布；社團規則統一記在 `youtube-publish/references/facebook-groups.md`。

2.35.1（2026-11-19）：**與 Codex 副本對齊**：安全規範移到 `youtube-publish/references/facebook-post-safety.md`（單獨安裝的 youtube-publish 也讀得到）；`youtube-publish` 收錄 AI Watch 的 LINE 群組清單，以及兩頻道 Shorts 一律設為「非兒童專屬」的規則。

2.35.0（2026-11-19）：**Facebook 科普貼文發布安全規範 V1.0**：所有臉書貼文（主片、Shorts、Reels、社團）先依 `youtube-publish/references/facebook-post-safety.md` 撰寫並判定 READY／REVIEW／BLOCK；社團每次查核規則，無法查核即暫停；內容以知識價值優先，Hashtag 2～4 個、少量 emoji、不用強迫式分享請求；附八項發布檢核（2026-11-19 使用者提供）。

2.34.0（2026-11-17）：**逐句 Gemini 配音工具收錄**：`scripts/build/gemini_tts.py` 以黑熊老師核定聲線（`gemini-3.8-flash-tts`／Achird＋固定 Style）整組產生旁白，用 whisper.cpp 對齊後切成「一句一檔」，自動去除換氣與擦聲、偵測沒念到的句子；給需要把每句放在指定秒數的剪輯使用（見 `references/fixed-settings.md` 第一節「逐句配音」）。

2.33.0（2026-11-16）：**上架流程加入 Facebook Reels**：`youtube-publish` 完整批次在主片臉書宣傳貼文公開後，另把三支 Shorts 的直式影片發成三支 Facebook Reels（「陳無敵」個人檔案），以主片臉書貼文公開日 F 為準，F+1、F+2、F+3 台灣時間 20:00 排程，與 Shorts 同步；Reels 是影片，不以一般貼文或附圖代替，逐支查重並核實排程（2026-11-13 使用者指定，見 `youtube-publish/references/facebook-workflow.md`）。上架 manifest 範例的 Shorts 加入 `thumbnail`（各支 `製作後/縮圖.jpg`）。

2.32.0（2026-11-16）：**旁白逐字時間與同步元件正式收錄**：`scripts/build/narration_word_timing.py` 用本機 whisper.cpp 把定稿旁白逐字對回配音，輸出 `words.json`（每句、每字開口秒數），讓動作落在關鍵詞開口那一刻；同一支工具兼作配音內容核對（整段辨識出現簡體、跳句或重複時先切段重聽，不直接判定配音離稿）。`motion-explainer-workflow/template/narration-sync-components/` 是「給時間 t 回傳 SVG」的同步元件庫與試片。說明見 `motion-explainer-workflow/references/narration-sync-components.md`。

2.31.0（2026-11-15）：**縮圖全面改由 Codex 調用 Images 2.6**：主影片與三支 Shorts 剪輯完成後，主影片 YouTube 縮圖（A/B/C 三款）、三支 Shorts 封面、主片與三支 Shorts 的 Facebook 分享圖共 8 張，一律由 Codex 調用 Images 2.6 生成，繁體中文標題直接畫在圖上並逐字核對；不再用截幀或 `fb_cover.py` 當成品，也沒有本機備援。流程見 `youtube-thumbnail-strategist/SKILL.md` 與 `youtube-thumbnail-strategist/references/codex-images-handoff.md`。

2.30.0（2026-11-14）：兩個頻道的成片後縮圖由 `youtube-thumbnail-strategist/SKILL.md` 處理，含長片三款候選、Shorts 封面影格與上架檔交接。

2.29.0（2026-11-10）：**整合音樂 MV 與藝術動畫工具**：核對並在 Windows 本機安裝〈AI 寫程式做音樂 MV〉影片推薦的三個 repo（皆 MIT，釘選版本）——mv-director 負責音樂 MV 的分軌、測拍、逐字對齊、卡點表與 `check.py` 成片量測；huashu-art-motion 提供 9 種解說語法片段與 `film_gate.py` 反 PPT 成片門禁；lemo-opuscar 只當 66 種風格的參考。都不裝成 skill，只叫用腳本；繁體字型、音樂授權、品牌接合與試跑紀錄見 `motion-explainer-workflow/references/music-mv-tools-integration.md`；`references/music-video-workflow.md` 新增 mv-director 指令對照與驗收門檻。完整 MV 試跑待使用者提供有授權的歌曲。

2.28.0（2026-11-04）：**整合 Motion Showreel 與動態圖文三停點**：本機安裝 ConardLi/garden-skills 的 Motion Showreel（MIT，釘選 `2b9a893`）並叫用其渲染、確定性、文字框景、成片硬指標、工作區預覽與混音腳本；動態圖文類影片只在需求確認、風格幀、匯出前三處停下；brief 增加對標／三種講法／鉤子與記憶點／禁止清單；新增反 PPT 檢查、渲染層對照表、音效提示表、AI 觀測站開源專案片做法；白板＋黑熊雲端試跑通過（`motion-explainer-workflow/references/motion-showreel-integration.md`）。

2.27.0（2026-11-04）：**旁白同步動態圖文實作要點**：鏡頭在旁白關鍵詞抵達、快速列舉時保持全景依序標註、引線隨運鏡換算且不遮主體／角色／字幕、Natural Earth 真實地圖、授權照片去背合成並標示示意、全片渲染前先審逐句靜幀條（`references/image-led-motion-graphics.md`「程式實作要點」）。

2.26.0（2026-11-04）：**旁白完整視覺覆蓋定案**：全片依旁白逐句安排具體畫面，圖片、地圖、實物、UI、程式圖解與有目的的推拉平移共同承載內容，不以長段純文字／數字動畫代替；部位標示不遮主體，示意合成清楚標示。詳見 `references/image-led-motion-graphics.md`。

2.25.0（2026-11-03）：**黑熊老師聲線定案**：Achird＋Style 語速改為 270～290 字／分，由模型直接講快、禁止事後拉速；新增核定參考樣本與量測範圍（`references/fixed-settings.md` 第一節「聲線定案與參考樣本」、`assets/brand-approved/v1/blackbear-science/voice/`）。

2.24.0（2026-11-03）：新增 **Shorts 臉書宣傳文**：三支 Shorts 每支都要有自己的臉書宣傳套件（`製作後/臉書宣傳/`：中文文案、直式分享圖 1080×1350、一鍵複製頁），文案導回長片；`fb_post.py` 支援新資料夾配置、`--long-url` 與直式分享圖，詳見階段 7.5。

2.23.0（2026-11-03）：新增 `motion-explainer-workflow/references/code-motion-prompt-workflow.md`，把 AI 程式動態圖形提示詞、短片原型、具體迭代、專案配方轉用測試及正式渲染交接接入動態圖文製作；模型比較視為需重複驗證的實驗，不把單次展示當成效能基準。

2.19.0（2026-11-03）：新增選用的音樂事件驅動 MV 流程：`references/music-video-workflow.md`，涵蓋音樂事件分析、歌詞語意分鏡、節拍卡點與成片驗收；不代表現有產生器已支援音樂分析。

2.18.0（2026-10-31）：擴充**自然教室選題雷達**：除自然月曆外，每輪再檢查五類延伸題材——自然科學相關節慶、天文大事、環境生態最新議題、自然科學相關最新研究、有趣的自然科學小故事；新增國際日／節慶月表、各類來源與查證規則（`profiles/blackbear-science.md`、`references/topic-radar.md`）。

2.17.0（2026-10-30）：新增**聲線一致性檢核**：`scripts/build/voice_consistency_check.py` 逐句比對音高、亮度與音色，列出偏離句和不同次產生的接縫給使用者聆聽，不一致就整幕重做直到一致（`references/fixed-settings.md` 第一節）。

2.16.0（2026-10-23）：新增旁白驅動畫面設計參考：`references/narration-led-visuals.md`，說明如何從旁白語意選畫面、動作、鏡頭與節奏，附可直接交給動畫／剪輯代理的提示詞。

2.15.0（2026-10-22）：新增**去除摩擦聲／爆音檢核**：`scripts/build/narration_noise_check.py` 找出旁白中不在說話卻很大聲的短促雜音並可自動靜音；配音到齊與成片前各跑一次（`references/fixed-settings.md` 第一節）。

2.14.0（2026-10-22）：本版以《地球離太陽最近，為什麼是冬天？》完成動態圖文子技能第一支實作：Remotion／HyperFrames 同鏡實測（`motion-explainer-workflow/references/tool-choice.md`），並在 `references/fixed-settings.md` 加入「TTS 產生後用語音辨識核對」與「使用者不在時改用 make_narration.bat」。

2.13.0（2026-10-21）：本版新增子技能 `motion-explainer-workflow/`（動態圖文剪輯：旁白定稿後的畫面製作，Remotion 與 HyperFrames 雙工具、Windows 安裝檔與 `preflight.py` 環境檢查），並依使用者決定**所有影片改為不燒錄字幕**，只交付成片＋單行 SRT（`subs_oneline.py` 需 `--burn` 才燒錄），詳見 `references/subtitle-style.md`。

2.12.0（2026-10-21）：本版新增九套擴充材質（光影皮影戲、黑板粉筆、藍晒日光圖、立體翻翻書、桌面實物定格、燈箱沙畫、復古天文圖鑑、夜光星空、毛線刺繡），皆為提案狀態、首次採用前先做一鏡測試，詳見 `references/advanced-animation.md` 4.1。

2.11.0（2026-10-21）：本版重定「黑熊老師的自然教室」頻道定位：三句定位標語並存、八個內容系列、台灣自然月曆時序錨點、每月節奏與「考考你」「黑熊觀察任務」「迷思破解」固定元素；選題改以時序與季節性為主，不再以各校教學進度表排序，詳見 `profiles/blackbear-science.md`。

2.10.0（2026-10-21）：本版把嵌入字幕寫成固定設定：一次一行、白字黑框無底色、水平置中離下緣 96 px、換行點對齊旁白停頓，並新增字幕安全區（圖卡與動畫自動縮到 y 880 以上）、Shorts 字幕規格與 `scripts/build/subs_oneline.py`，詳見 `references/subtitle-style.md`。

2.9.1（2026-10-21）：本版規定 AI Studio 配音的產生、下載 WAV、確認檔案與改名歸檔一律由 AI 操作，並記錄播放器擋住 Run、下載位置等踩坑，詳見 `references/fixed-settings.md` 第一節。

2.9.0（2026-10-21）：本版新增「觸動人心與留存」腳本規則：三拍開場、觀眾當主角、懸念兌現、真實卡關、教學現場故事、節奏轉換、情緒弧線、結尾回扣、前 10 秒對上標題縮圖、具體留言問題，附腳本自我檢查表與續看率曲線復盤，詳見 `references/style-guide.md` 與 `profiles/ai-watch.md`。

2.8.0（2026-10-21）：擴充 AI 觀測站選題雷達：新增價格與方案、安全與爭議、教育與教師應用三類題材，加入台灣可用性、需求證據、Shorts 延伸潛力附加評分與時事／長青標示，並寫入量化來源備援流程，詳見 `references/topic-radar.md`。以下版本敘述保留歷史功能紀錄。

2.7.0（2026-10-17）：新增剪輯技能銜接與三份影片逐字稿分析，詳見 `video-editing-workflow/SKILL.md`、`references/three-video-editing-analysis.md`、`references/editing-workflow-methods.md`。

版本：2.6.0（2026-10-15）；新增元件動畫、旁白逐句對齊及左講者／右動畫版型（references/ui-narration-animation.md）。2.5.1（2026-10-14）：新增逐步引導製作（references/guided-production.md）：先選頻道與主題，再選風格、形式、腳本和代表預覽，確認後才製作。2.5.0（2026-10-13）：新增進階動畫模組規格（references/advanced-animation.md）：六種材質、九種模組、片頭變體提案、提示詞與驗收。規格已整合，新渲染器與新片頭尚未實作。2.4.1（2026-10-11）：新增主影片＋三支 Shorts 的四資料夾交付規則、台灣時間正式輸出檔名、整合上架文案 TXT 與獨立最終逐字稿（`references/project-layout.md`）。2.4.0：新增**實測錄屏影片流程**（`references/real-test-workflow.md`：結論只能來自錄影、卡片框合成、片段表、抽格核對）、**AI 影片生成工具補充**（`references/ai-animation.md`：Google Flow 建立角色與英文提示詞）、**Windows 旁白產生器**（`scripts/build/make_narration.bat`／`make_narration.py`）。2.3.0：加入 YouTube 成長追蹤與公平實測流程；新增生活化角色動畫、實測分支、分鏡預覽與可驗證的 ZIP 製作交接（`references/animation-handoff.md`、`scripts/pack_video_bundle.py`）。保留 2.1.0 的固定製作設定：黑熊老師片頭、Achird 固定 Style、原創配樂、右下角黑熊老師講課與 Windows 一鍵檔。repo、技能識別與安裝資料夾為 `multichannel-video-workflow`。


## [2.44.0] - 2026-11-26
### Changed
- Claude Code 交付成片、字幕與上架文案，不生成縮圖或呼叫 Codex 生圖；接手上架的 Codex 自行產生與驗收縮圖、Shorts 封面及 Facebook 分享圖，保留已核定圖。
- 更新主技能、發布子技能、縮圖子技能及交接文件；主片重畫前先提出多個方向供使用者選擇。

## [2.43.1] - 2026-11-26
### Fixed
- `assets/remotion-kit/sync_and_guard.tsx`：`kwAt()` 最小回傳第 1 格（句首關鍵詞提前 10 格後變 0，`interpolate(f, [0, kw, …])` 區間不遞增會中止渲染；《如果洋流停止了》CH05 S054 實例）；`usePop` 範本同步 stiffness 190。
- `references/chapter-production-loop.md` 第七節補註：最小第 1 格、快彈簧回彈需留 ≥40 px 間距。
- `SKILL.md`、`README.md`、`VERSION` 同步。

## [2.43.0] - 2026-11-26
### Added
- `scripts/build/char_marks.py`：把旁白每個字的實際發音影格寫進時間軸（`ct`），來源可為成片混音或整組原始配音的 whisper 對齊。
- `scripts/build/check_sync.py`：逐句配音與成片混音互相關，量配音實際位置（≤0.05 s PASS），不需 whisper。
- `scripts/build/tts_raw.py`、`scripts/build/resplit_voice.py`：只產生 Gemini 原始配音＋以有提示對齊重切（避開無提示 whisper 切偏與 900 s 逾時）。
- `assets/remotion-kit/`：`ambience.tsx`（動態海底底層）、`sealife.tsx`（多物種真實配色海洋生物）、`sync_and_guard.tsx`（逐字同步 kwAt、LEAD、快速彈出、文字重疊守門員）。
### Changed
- `references/chapter-production-loop.md` 新增第七～九節：旁白與動畫同步（使用者審《如果洋流停止了》CH06：旁白比畫面早約 1 秒）、畫面不留白不可只有方框與文字、whisper 過慢時的配音流程。
- `SKILL.md`、`README.md`、`VERSION` 同步。

## [2.42.2] - 2026-11-25
### Changed
- `references/chapter-production-loop.md` 第三節：旁白畫面不可只靠文字卡、方框、箭頭、流程圖（使用者審《尼莫點》7:40–8:15）。主角物件要細緻（太空器格線、金箔、天線、桁架等）；過程用物理動態（碰撞閃光與上百片碎片、燒毀電漿與火花、推進器噴焰與軌道變化、解體與弓形震波）；放在真實底圖上並可加放大小窗與真實照片小窗；文字只留關鍵詞；抽影格時主畫面是文字或流程圖就重做。
- `SKILL.md`、`README.md`、`VERSION` 同步。

## [2.42.1] - 2026-11-25
### Changed
- `references/chapter-production-loop.md` 第二節：鏡頭節奏再收緊（使用者嫌畫面切換停頓太長）——配音後留白上限 1.0→0.35 秒、鏡頭頭 0.25→0.15 秒、尾 0.4→0.25 秒、轉場淡入淡出 8→4 影格、純畫面鏡 70%／5 秒 → 60%／4 秒。
- 新增第六節：正式版不放左上角「實拍素材／科學示意／原創動畫／史料畫面」分類標示、鏡號與先導字樣；誠實說明改由各鏡角標（「實拍：…非○○」「示意」）與說明欄承擔。
- `SKILL.md`、`README.md`、`VERSION` 同步。

## [2.42.0] - 2026-11-25
### Added
- `scripts/build/rights_precheck.py`：素材權利分級預審。對 `rights_audit.csv` 的 HOLD 列重算 SHA-256、以 Commons／NASA API 重查原頁授權、用文字線索與 OpenCV 人臉偵測找人物、標誌與第三方署名、辨識「非政府作者標公有領域」與「政府圖庫裡的非政府作者」；分成 T0 免審、T1 自動通過、T2 人工；`--apply` 寫回審查表（自動備份）。
- `references/rights-tiered-review.md`：分級規則、工具用法、人臉偵測門檻、例外清單寫法、從源頭減少例外的選材規則、《尼莫點》實績（34 項 → 例外 11 項）。
### Changed
- `SKILL.md`、`references/real-base-motion-layers.md`、`README.md`、`VERSION` 指向新流程。

## [2.41.3] - 2026-11-25
### Changed
- `youtube-publish/SKILL.md`：Shorts 的完整版連結在上架時才補。製作端交付的 Shorts 說明欄一律以 `{{LONG_VIDEO_URL}}` 預留；使用者在 Codex 上架時，主片公開並核實網址後替換為完整原始網址；舊交付的「連結待填」等字樣視同預留位置一併替換；主片未公開不上傳帶預留字樣的 Shorts。
- `references/project-layout.md`：完整片連結未知時寫 `{{LONG_VIDEO_URL}}`，不寫「連結待填」（`preflight.py` 會判為錯誤）。
- `SKILL.md`、`README.md`、`VERSION` 同步。

## [2.41.2] - 2026-11-25
### Changed
- `youtube-thumbnail-strategist/references/codex-images-handoff.md`「從 Claude Code 交給 Codex」改寫：在 Claude Code 直接以 `codex exec` 調用 Codex（不必切換視窗）；必須在本機純英文路徑的工作資料夾執行（Google 雲端硬碟路徑會讓 Codex 沙箱 `setup refresh had errors`），參考圖用無字原圖；先用一行測試確認額度，額度用完記 `planned` 並在恢復後於本對話重跑、不另開排程；背景執行、同批不重複下指令；驗收後依相對路徑複製回交付資料夾。註明不採用直接呼叫 OpenAI 圖像 API（需另外的金鑰與付費）。
- `youtube-thumbnail-strategist/SKILL.md`、`SKILL.md`、`README.md`、`VERSION` 同步。

## [2.41.1] - 2026-11-25
### Changed
- `scripts/build/gemini_tts.py`：whisper 對齊加 900 秒逾時，逾時時提示把該組 raw 移到 `_rejected/` 重產生（《尼莫點》一組漏念三句的配音讓 `-dtw` 卡住 46 分鐘以上）。
- `references/chapter-production-loop.md` 第五節：整片逐章實作踩坑——Gemini 整句漏念、整章人聲軌才抓得到的換氣、配音同步到 Remotion public 的核對、整章語音辨識會漏句、影片素材倍速長度、shot_list 畫面文字錯鏡。

## [2.41.0] - 2026-11-25
### Added
- `references/chapter-production-loop.md`：長片逐章製作與審片修正——每章擦聲關卡（逐檔＋整章人聲軌，兩類都 0 處才做下一章）、快語速 Style 與鏡長規則、依旁白關鍵詞加動態元件、角色台詞配音（小熊 Laomedeia，混音約 0.63，字卡保留）。
- `scripts/build/voice_stem_from_timing.py`：依 Remotion 時間軸把一章的配音疊成純人聲軌，給擦聲檢核用。
### Changed
- `scripts/build/narration_noise_check.py`：相隔 ≤ 60 ms 的爆音併成一段再判斷（舊版漏抓夾一格靜音的檔尾爆音）；新增「句中換氣／擦聲」類別，`--fix` 一併靜音（不剪長度）；新增 `mute()`、`clean()` 給其他程式呼叫。
- `scripts/build/gemini_tts.py`：切句後自動跑 `narration_noise_check.clean()`（`report.json` 記 `muted`）；新增 `--pace fast`（約 300 字／分）、`--speaker cub`（Laomedeia＋小熊 Style）。
- `SKILL.md`、`references/fixed-settings.md`、`motion-explainer-workflow/SKILL.md`、`README.md`、`VERSION` 指向新規範。

## [2.40.1] - 2026-11-25
### Changed
- `references/real-base-motion-layers.md`：真實素材規則擴及所有照片與影片（不只地圖）；一定要先找到可商用的真實照片或影片，真的找不到時先回報「沒有」並列出查過的來源，之後才調用 Codex（OpenAI 圖像）API 生成並標「示意」；同類事件真實畫面替代時標「實拍：○○，非△△」。
- `SKILL.md` 版本說明、`VERSION`、`README.md` 版本號。

## [2.40.0] - 2026-11-25
### Added
- `references/real-base-motion-layers.md`：地圖、地景、天體、生物與實物一律以真實地圖或可商用圖片當底圖，Claude Code 只畫動態元件。收錄可商用來源清單與署名格式、不使用的來源、下載前同意、`assets/licensed/sources.json`＋`CREDITS.md` 授權記錄、畫面署名、驗收清單與底圖／動態層分開的場景規格。
### Changed
- 素材由 Claude 自行挑選下載，不必逐張徵求同意（使用者 2026-11-25 授權）；Wikimedia 限流時改用 NASA 原站與 iNaturalist；非現場照片標拍攝地。
- `SKILL.md`（description、版本說明、參考檔清單、第 4 步分鏡）、`references/image-led-motion-graphics.md`、`README.md` 指向新規範。

## [2.39.0] - 2026-11-24
### Changed
- `references/fixed-settings.md` 第四節：黑熊老師的自然教室影片右下角只放核定小熊掌 `paw_approved.png`（約 104 px、右邊距 28 px、下邊距 24 px、不透明度約 0.92；片頭片尾不疊），不再疊黑熊老師講課角色；附 ffmpeg 疊加指令。AI 觀測站沿用講課角色。第六節註明 bat 尚未分流。
- `profiles/blackbear-science.md`、`SKILL.md`（版本說明與浮水印段）、`README.md`（版本、摘要、固定設定表、最近更新）同步。
### Known issues
- `scripts/build/build_video.bat` 仍固定執行 `bear_presenter.py`，尚未依頻道改疊熊掌。

## [2.38.0] - 2026-11-24
### Added
- `references/local-motion-pilot.md`：本機試片、視覺細修、語音對時、分段重渲染驗收與可重現的代理交接。
### Changed
- 主技能、交接指南與 README 接入新增流程。

## [2.37.0] - 2026-11-24
### Added
- `blackbear-science-video/`：收錄 BlackBear Science Video Skill V1.3.0（原為獨立技能 `~/.claude/skills/blackbear-science-video`），含 `SKILL.md`、`scripts/`（workflow_v13、audit_v11–v13、verify_zip_v13、render_smoke_v13、validate_handoff、complete_missing_prompts）、`references/`、`templates/`、`tests/`、`examples/` 與 V1.3 測試報告；內容未改寫。
### Changed
- `SKILL.md`：description、版本說明、參考文件清單與第 2 節加入長篇科普紀錄片轉讀子技能的路由；配音、品牌與上架仍由本技能處理。
- `README.md`：版本、2.37.0 摘要、檔案結構與最近更新表。
### Known issues
- 子技能 A 階段會接受佔位 brief；`test_v13.py`／`test_v12.py` 需外部 demo 與《尼莫點》V1.2／V1.3 專案路徑，未提供時整組跳過。

## [2.36.1] - 2026-11-19
### Changed
- 不使用 TinyURL 短網址（2026-11-19 使用者指定）：`SKILL.md` 版本說明與第 5 節、`youtube-publish/SKILL.md` 置頂留言與 Facebook 宣傳段、安全規範 C.4 加入規則；所有文案放原始完整網址，其他第三方短網址也不用，既有 tinyurl.com 連結改回原網址。

## [2.36.0] - 2026-11-19
### Added
- `youtube-publish/references/facebook-post-safety.md` 新增 D2 節「多社團發布」：改寫目的、發布前檢查、建議發布間隔（內部建議：同片一天最多 2 個新社團、間隔 3 小時、3～7 天內發完、同社團每 7 天最多一篇自己的影片）、發布紀錄與被限制時的處理。
- `youtube-publish/references/facebook-groups.md`：社團規則紀錄表（欄位說明＋紀錄），先列入「AI 實作與創作社群」，狀態 REVIEW。
### Changed
- `facebook-workflow.md`：預設兩處以外的社團依 D2 節處理；規範 G 節第 6 項對照紀錄表。

## [2.35.1] - 2026-11-19
### Added
- `youtube-publish/SKILL.md`：AI Watch 的 LINE 群組清單（分享前讓使用者勾選，不自動傳送）；兩頻道每支 Shorts 選「否，這不是兒童專屬的影片」並儲存後核對，主影片仍依內容判定；Facebook 段落改為先過安全閘門。三項原本只在 Codex 副本，未提交。
### Changed
- 安全規範由 `references/facebook-post-safety.md` 移到 `youtube-publish/references/facebook-post-safety.md`，單獨安裝的 youtube-publish 也能讀到；主技能與 `facebook-workflow.md` 的連結同步更新。Codex 副本另寫的 `facebook-safety-v1.md` 由此檔取代。

## [2.35.0] - 2026-11-19
### Added
- `references/facebook-post-safety.md`：Facebook 科普貼文發布安全規範 V1.0（2026-11-19 使用者提供）：內容、AI 揭露、商業連結、社團審查、Hashtag、READY／REVIEW／BLOCK 閘門、八項輸出檢核與遭移除處理。
### Changed
- `SKILL.md` 7.5：臉書文先讀新規範；前兩句給知識、CTA 說明連結用途、移除「呼籲分享的玩笑話」、Hashtag 改 2～4 個、emoji 少量點綴、加 AI 揭露；每支附 `發布檢核.md`。
- `youtube-publish/references/facebook-workflow.md`：發布前逐處判定，既有上架授權只適用 READY；社團每次查核規則；新增遭移除處理。

## [2.34.0] - 2026-11-17
### Added
- `scripts/build/gemini_tts.py`：逐句 Gemini 配音（`gemini-3.8-flash-tts`／Achird＋固定 Style）。整組請求後以 whisper.cpp（`narration_word_timing.py`）對齊，在句間音量最低處切成一句一檔；`tidy()` 去除換氣與唇齒擦聲；`report.json` 記錄語速、對齊率、離稿字與沒念到的句子。新增命令列 `--lines／--out／--terms`，Style 由 `style(terms)` 產生，只換術語行。原本只存在《水裡的橋》幕後教學專案（2026-11-17 使用者要求收進技能）。
### Changed
- `references/fixed-settings.md` 第一節新增「逐句配音」用法；`SKILL.md` 配音段落指向新工具。

## [2.33.0] - 2026-11-16
### Added
- `youtube-publish`：完整批次在主片 Facebook 宣傳貼文公開後，另將三支 Shorts 的直式影片發布為三支 Facebook Reels（「陳無敵」個人檔案），F+1、F+2、F+3 台灣時間 20:00 排程，與 YouTube Shorts 同步（2026-11-13 使用者指定）。`references/facebook-workflow.md` 新增「Facebook Reels 影片」一節：素材對應、文案來源、時程、查重、核實與待處理規則。
### Changed
- `youtube-publish/SKILL.md` 描述與預設範圍加入 Facebook Reels。
- `youtube-publish/assets/publish-manifest.example.json`：三支 Shorts 加入 `thumbnail`（`製作後/縮圖.jpg`）。
### Notes
- 上述修改先前只存在使用者電腦的 Codex 技能副本（`~/.agents/skills/multichannel-video-workflow`、`~/.codex/skills/youtube-publish`），未提交；本版收進 repo 後各處同步。

## [2.32.0] - 2026-11-16
### Added
- `scripts/build/narration_word_timing.py`：whisper.cpp 逐字對齊定稿旁白，輸出 `words.json`；`--cue` 查落點秒數（`S03@詞#2`）。原本只存在本機、未提交。
- `motion-explainer-workflow/template/narration-sync-components/`：旁白同步元件庫 `components.js`（tabs、slots、tag、stamp、label）與試片 `index.html`。原本只存在本機、未提交。
- `motion-explainer-workflow/references/narration-sync-components.md`：上述兩者的用法、落點語法、時間規則、配音內容核對（含 whisper 辨識假象的切段重聽做法），以及未隨 repo 提供的字型與逐幀渲染腳本說明。兩個檔案原本就引用這份文件，但文件不存在。
### Changed
- `SKILL.md` 階段 6 的語音辨識核對改為指定使用 `narration_word_timing.py`，並同時產生動畫對時用的 `words.json`；參考清單加入新文件。
- 動態圖文子技能升為 0.10.0。

## [2.31.0] - 2026-11-15
### Changed
- 主影片與三支 Shorts 剪輯完成後，主影片 YouTube 縮圖（A/B/C 三款）、三支 Shorts 封面、主片 Facebook 分享圖、三支 Shorts Facebook 分享圖共 8 張，全部交由 Codex 調用 Images 2.6 生成（使用者 2026-11-15 定案）。
- 繁體中文標題由 Images 2.6 直接畫在圖上，逐字核對，不符就重生成，最多 3 次。
- `youtube-thumbnail-strategist` 升為 v2.0：新增 `references/codex-images-handoff.md`（8 張圖規格、brief 與提示詞範本、`codex exec` 交接指令、重生成規則）；manifest 改為 schema 2.0（`video_kind`、`generator`、`attempts`、`facebook_image`），Shorts 也有自己的 manifest 與 `製作後/縮圖.jpg`。
- `inspect_images.py` 同時檢查 16:9 縮圖、9:16 Shorts 封面與兩種 Facebook 分享圖尺寸。
### Removed
- `youtube-thumbnail-strategist/scripts/render_thumbnails.py`、`references/v1_1-rendering.md`、`assets/v1_1-concepts-example.json` 與 `scripts/fb_cover.py`。不再以截幀或本機疊字當成品，也沒有本機備援；Codex 或 Images 2.6 不能用時只交付 brief（`planned`）。

## [2.30.0] - 2026-11-14
- 整合 YouTube Thumbnail Strategist V1.1，兩個頻道在成片驗收後製作三款長片縮圖、手機預覽和各支 Shorts 的封面影格。
- 保留本機 FFmpeg／Pillow 渲染和可選示意圖功能，加入依概念選用指定時間碼、候選資料夾及核定 JPEG 交接。

## [2.29.0] - 2026-11-10
### Added
- `motion-explainer-workflow/references/music-mv-tools-integration.md`：〈AI 寫程式做音樂 MV〉影片推薦三個 repo 的核對結果與整合方式——mv-director（`79af43a`，叫用腳本做音樂 MV）、huashu-art-motion（`8a0d7d7`，解說語法片段與 `film_gate.py`）、lemo-opuscar（`143f387`，只讀選中的 `STYLE.md`）；安裝路徑、踩坑、衝突時以誰為準、繁體字型、音樂授權、品牌接合、驗收、Windows 試跑紀錄與授權排除項。
- `motion-explainer-workflow/scripts/install_mv_tools.ps1`：釘選安裝三個 repo、建立共用 Python 3.12 venv（uv）、Playwright Chromium；`-WithStems`／`-WithAligner` 選裝 demucs、torch、transformers 5；不自動下載 1.8 GB 對齊模型。
- `references/music-video-workflow.md`「用 mv-director 執行」：步驟與指令對照表、`check.py` 驗收門檻。
- `motion-graphics-ecosystem.md` 補充第 26–28 列。
### Changed
- `motion-explainer-workflow/scripts/preflight.py` 新增 MV 工具選用檢查（釘選版、venv 套件、逐字對齊、分軌）。
- `motion-showreel-integration.md` 反 PPT 檢查加入 `film_gate.py` 程式門禁；子技能升 0.9.0。
### Known issues
- huashu 與 mv-director 內建中文字型都是簡體子集，繁體字會退回系統字型（huashu 已實測），需先補字或改用 Noto Sans TC。
- 上游指令的 `-I` 會讓 `PYTHONUTF8` 失效，繁中 Windows 要加 `-X utf8`。
- uv 0.13.7 在本機 `uv python install` 報次版本連結錯誤，直譯器仍可用；安裝腳本已繞過。

## [2.28.0] - 2026-11-04
### Added
- `motion-explainer-workflow/references/motion-showreel-integration.md`：Motion Showreel 影片逐字稿分析與採納判斷、安裝與路徑、與固定設定衝突時的優先規則、三停點流程、頻道風格候選、音效提示表、成片硬指標與審片材料、試跑紀錄、來源與授權。
- `motion-explainer-workflow/scripts/install_motion_showreel.ps1`：釘選 `2b9a893` 安裝 ConardLi/garden-skills；不覆寫既有 checkout；修正上游 lockfile 指向 `bnpm.byted.org` 的問題，改走公開 registry。
- `motion-explainer-workflow/scripts/showreel_to_bear.py`：把 Showreel 成片疊上核定黑熊老師講課角色（建立 bear_presenter 需要的最小配置）。
- `motion-explainer-workflow/template/showreel-whiteboard-pilot/`：白板手繪＋右下黑熊試跑範本（index.html、timeline.js、score.mjs、抽幀表、README）。
- `motion-explainer-workflow/references/motion-graphics-ecosystem.md`「渲染層對照表」；`tool-choice.md`「第三條路線：Motion Showreel」試跑紀錄。
- `profiles/ai-watch.md`「開源專案／產品介紹片」：在 repo 內讀程式碼、真實素材、游標點擊回饋。
### Changed
- 動態圖文類影片改用三停點：需求確認 → 風格幀 → 匯出前（使用者 2026-11-04 決定）；主技能階段 3 與子技能流程總覽同步。
- 主技能階段 7 新增成片硬指標關卡（`inspect.mjs qa`，任一項 FAIL 或 NOT CHECKED 不交付）。
- `studio-style-production.md` brief 增加對標、三種講法、鉤子與記憶點、禁止清單、聲音來源五欄。
- `references/image-led-motion-graphics.md` 新增反 PPT 檢查與「轉場從上一鏡長出來、同時只有一個焦點」。
- `motion-explainer-workflow/scripts/preflight.py` 新增 Motion Showreel 選用檢查；子技能升 0.8.0。

## [2.27.0] - 2026-11-04
### Added
- `references/image-led-motion-graphics.md`「程式實作要點」八條：關鍵詞落點＝鏡頭抵達點（只在抵達前 1～2 秒移動）、快速列舉時保持全景依序標註、引線錨點隨運鏡換算並在出框時隱藏、版位避開角色與字幕安全區、Natural Earth 10m 向量地圖與推近限度、rembg 去背合成並標示示意、合成圖的 CSS 隔離、全片渲染前審逐句靜幀條並先交代表段。

## [2.26.0] - 2026-11-04
### Added
- `references/image-led-motion-graphics.md`：定義所有影片的旁白逐句視覺覆蓋、避免長段純文字／數字動畫、照片／地圖運鏡、遷徙路線、部位標註不遮主體，以及素材授權與示意合成標示。
- 將黑面琵鷺畫面作為通用範例，加入區域遷徙圖、照片部位引線、地點推近和河口示意合成的分鏡映射與交接提示詞；不把範例中的事實當作已查證結論。
### Changed
- 主技能與動態圖文子技能預設讀取新視覺規格，涵蓋全片旁白至結尾，支持 Remotion、HyperFrames、Python 或其他可重現程式工具。

## [2.25.0] - 2026-11-03
### Added
- `assets/brand-approved/v1/blackbear-science/voice/achird_reference_2026-11-03.mp3`（＋README）：使用者核定的黑熊老師聲線參考樣本（《黑面琵鷺為什麼選台南過冬》S01，33 秒，未後製）。
- `references/fixed-settings.md` 第一節「聲線定案與參考樣本」：定案組合、量測範圍（語速 265～305、音高約 120～145 Hz、亮度約 1200～1560）、禁止事後拉速的踩坑紀錄、AI Studio 貼稿罕用字檢查、多個 Chrome 時的下載確認。
### Changed
- `references/fixed-settings.md`：語速由每分鐘 240～260 字改為 270～290 字；固定 Style 的語速句改為「語速稍快、輕快有精神（每分鐘約 270 到 290 字）」。
- `SKILL.md` 階段 6：配音到齊後先與核定聲線比聽；語速不足時改 Style 重新產生，不可事後拉速。

## [2.24.0] - 2026-11-03
### Added
- Shorts 臉書宣傳文：三支 Shorts 每支各一套 `製作後/臉書宣傳/`（`臉書文_中文.txt`、直式 `臉書分享圖_1080x1350.png`、`facebook-post.html`），文案規格、分享圖裁切與發文建議寫入 `SKILL.md` 7.5。
- `scripts/fb_post.py`：`--long-url` 替換【長片連結】／[Full video link]；複製頁支援直式分享圖 `臉書分享圖_1080x1350.png`。
- `tests/test_fb_post.py`：Shorts 新配置、長片連結與直式分享圖的回歸測試。
### Changed
- `scripts/fb_post.py` 優先讀新配置 `製作後/臉書宣傳/`，找不到才用舊的 `3_製作後/臉書宣傳/`。
- `references/project-layout.md`：每支 Shorts 的 `製作後/` 也列出 `臉書宣傳/`。
- 版本號：此項原為 `feat/shorts-facebook-posts` 分支的 2.19.0，與主線 2.19.0–2.23.0 合併後改編為 2.24.0。

## [2.23.0] - 2026-11-03
### Added
- `motion-explainer-workflow/references/code-motion-prompt-workflow.md`：整合影片示範的風格／技術／時間 prompt 結構、短片原型、可觀察問題迭代、專案配方跨題材驗證，以及模型公平比較方法。
- 主技能與動態圖文子技能加入 AI 程式動畫與互動簡報路由；明確 HTML 預覽不等同正式 MP4，成片仍回到 HyperFrames／Remotion、SRT、品牌與成片驗收流程。
### Changed
- 主版本升至 2.23.0，動態圖文子技能升至 0.6.0；不引入新套件、renderer 或未經重複驗證的模型效能結論。

## [2.22.0] - 2026-11-03
### Added
- 安裝 `guanmo-ai/awesome-ai-motion` 與 `gongnyang/awesome-ai-motion` 至本機動態圖文工具資料夾；新增 `motion-explainer-workflow/scripts/install_motion_reference_repos.ps1`，存在非 Git 目標或不符 origin 時停止，不覆寫。
- `motion-explainer-workflow/references/awesome-ai-motion-integration.md`：定義作品索引、動效卡／配方、短片試作、正式 renderer 交接及素材授權流程。
### Changed
- 主技能與動態圖文子技能把雙 repo 接入動態分鏡的參考／選型步驟；主技能 repo 不 vendoring 上游作品、提示詞、影片或 source checkout。

## [2.21.0] - 2026-11-03
### Added
- `motion-explainer-workflow/references/motion-graphics-ecosystem.md`：整理 25 個 Motion Graphics GitHub repo（依 2026-11-03 API 星數快照排序），含用途、工作流入口、安裝方式及授權／維護注意事項。
- 主技能與動態圖文子技能接入工具選型路由；依分鏡挑選引擎，外部技能／模板只作參考並核對程式與素材授權。
### Changed
- 明確說明 Windows 安裝器目前只安裝已支援的 Remotion／HyperFrames，不批次 clone／安裝其他異質專案或把未實測工具當作 production renderer。

## [2.20.0] - 2026-11-03
### Added
- `motion-explainer-workflow/references/studio-style-production.md`：新增風格導向的動態圖文製作方法，涵蓋 brief、風格卡、結構化分鏡、同一時鐘／可尋幀時間軸、按分鏡規模審靜幀及成片驗收。
- `motion-explainer-workflow/SKILL.md` 接入新參考，明確 3 張靜幀只適用短片代表審查，長片按分鏡覆蓋主要狀態。
- 記錄來源 repo 的 MIT 程式／文件授權與 Harry 個人素材的保留權利；只吸收方法，不複製程式碼、畫廊、風格檔或個人素材。

## [2.19.0] - 2026-11-03
### Added
- `references/music-video-workflow.md`：新增選用的音樂事件驅動 MV 流程，涵蓋音樂／歌詞授權、音軌與節拍資料、歌詞對齊、語意分鏡、卡點表、代表片段及成片驗收。
- `SKILL.md` 加入音樂 MV 路由，明確區分音樂事件流程與一般旁白／背景音樂流程，並說明現有 `build.py` 尚未具備音樂分析功能。
- 記錄來源影片及觀察限制；第三方工具規格、量化成效與授權均須獨立核對，不視為效能保證。

## [2.18.0] - 2026-10-31
### Added
- `profiles/blackbear-science.md`「自然教室五類延伸題材」：自然科學相關節慶、天文大事、環境生態最新議題、自然科學相關最新研究、有趣的自然科學小故事；每類列出找什麼、常接系列、時效類型與查證重點。
- `profiles/blackbear-science.md`「自然相關國際日與節慶」月表（日期每年選題當下重新核對）。
- `references/topic-radar.md`：五類題材的時間窗、優先來源與「只當線索」來源表、執行步驟第 0 步，以及五類覆蓋、最新研究不誇大、小故事要可查三條品質規則。
### Changed
- 自然教室「每月節奏」：時令題可來自節慶或天文大事、長青題可為科學小故事；環境議題與最新研究可替換其中一支或做成 Shorts。
- `SKILL.md` 階段 0 與參考文件說明同步加入五類題材。

## [2.17.0] - 2026-10-30
### Added
- `scripts/build/voice_consistency_check.py`：聲線一致性檢核。逐句（`--timing` JSON 或 `--srt`）計算音高 F0（librosa.yin）、亮度（頻譜重心）、音色（MFCC 1–7）的穩健 z 分數，偏離分數 > 2.5 標記；`--joints` 把不同次產生的接縫前後句列入人工聆聽清單；`--offset` 換算成片時間；`--report` 輸出 Markdown、`--json` 機器可讀；有偏離句時回傳 1。
### Changed
- `references/fixed-settings.md` 第一節、`SKILL.md` 階段 6：配音到齊與成片前加做聲線一致性檢核；工具只負責篩選，聆聽清單交使用者確認，不一致就整幕重新產生，直到使用者確認一致。記錄限制：《免費 AI 大洗牌》使用者聽出的三處不一致，工具未標出。

## [2.16.0] - 2026-10-23
### Added
- `references/narration-led-visuals.md`：旁白語意到畫面動作的設計規則、逐句映射表、可直接交接動畫／剪輯代理的提示詞，以及六支使用者提供影片的資料與觀察限制。
- `SKILL.md` 將新參考文件接入主流程；`README.md` 更新目前版本與新功能摘要。

格式參考 [Keep a Changelog](https://keepachangelog.com/)，版本號遵循 [SemVer](https://semver.org/)。

## [2.15.0] - 2026-10-22
### Added
- `scripts/build/narration_noise_check.py`：去除摩擦聲／爆音檢核。找出旁白中前後安靜、短促（0.04–0.6 秒）卻很大聲的聲響，依高頻占比分為「摩擦／爆音」與「其他」；`--fix` 只把「摩擦／爆音」靜音（20 ms 淡入淡出）另存，`--json` 機器可讀。
### Changed
- `references/fixed-settings.md` 第一節、`SKILL.md` 階段 6、`motion-explainer-workflow/SKILL.md` 流程第 1、7 步：配音到齊後與成片前必跑去除摩擦聲檢核，拼接配音只取到最後一句後約 0.2 秒。
### Fixed
- 《地球離太陽最近，為什麼是冬天？》主片與兩支 Shorts：移除三段 Gemini 配音檔尾的爆音（1:03.8、1:59.1、3:39.6）及 1:30.6 的句間雜音，重新混音、對嘴與輸出。

## [2.14.0] - 2026-10-22
### Added
- `motion-explainer-workflow/references/tool-choice.md`：Remotion 4.0.537 與 HyperFrames 0.8.183 同鏡實測（7 秒 60 fps；41 秒 vs 47 秒；畫面差異平均 1.0/255），選用原則與雲端容器指定 Chromium 的方法。
- `motion-explainer-workflow/SKILL.md`「第一支實作的經驗」：可尋幀單檔畫面、卡片疊放順序、靜幀表、第三方看片、實證比例補法、公開素材取得、C2PA 交付注意事項；子技能升 0.2.0。
### Changed
- `references/fixed-settings.md` 第一節：Gemini TTS 產生後一定要用語音辨識核對內容（實例：S05-S06 開頭 74 秒離稿）；使用者不在電腦前時改用 `make_narration.bat`（Gemini API）從檔案總管雙擊產生。

## [2.13.0] - 2026-10-21
### Added
- 子技能 `motion-explainer-workflow/`（v0.1.0，建置第 1 步）：`SKILL.md`（分工、何時使用、固定原則、依風格決定幀率、流程總覽、Remotion／HyperFrames 暫定選用、建置進度、來源）。
- `motion-explainer-workflow/scripts/preflight.py`：檢查 Node ≥22、FFmpeg／FFprobe、專案內 Noto Sans TC 與 OFL.txt、Remotion 4 專案、HyperFrames 固定版本與渲染用無頭 Chrome；`--json`、`--root`、`--skip-hyperframes-doctor`。
- `motion-explainer-workflow/scripts/install_windows.ps1`：PowerShell 版安裝（與 setup_windows.bat 同流程；已裝好就跳過、不刪檔、失敗即停並提示修法），UTF-8 BOM 以相容 Windows PowerShell 5.1。setup_windows.bat 加上 `PYTHONUTF8=1`，避免 preflight 輸出中文與符號時在 cp950 主控台出錯。
- HyperFrames 外掛市集 Git LFS 補抓：`install_windows.ps1`、`setup_windows.bat` 安裝外掛後自動執行 `git -C <市集資料夾> lfs pull`（失敗不中斷）；SKILL.md 記錄手動指令與時機。
- `motion-explainer-workflow/SKILL.md`「安裝與環境檢查」：一鍵複製安裝提示詞（貼進 Windows 上的 Claude Code／Codex 執行，與 setup_windows.bat 同流程）及 PowerShell 一行指令。
- `motion-explainer-workflow/scripts/setup_windows.bat`：Windows 一次安裝（Remotion `npm install`、`remotion browser ensure`、`hyperframes@0.8.183 browser ensure`、選擇性安裝 HyperFrames Claude Code 外掛、跑 preflight），寫入 `安裝紀錄.log`。
### Changed
- **所有影片改為不燒錄字幕**（使用者決定）：`subs_oneline.py` 預設只產生 SRT／ASS，新增 `--burn`（`--no-burn` 保留相容）；`build_video.bat` 最後一步不再輸出 `_單行字幕.mp4`。
- `references/subtitle-style.md`、`fixed-settings.md` 第九節、`build-pipeline.md` 第十二節、`SKILL.md`、README 同步為「成片＋單行 SRT」交付；字幕安全區 y 880–1000 保留。
- `SKILL.md` 階段 3：動態圖文類影片轉讀 `motion-explainer-workflow/SKILL.md`。

## [2.12.0] - 2026-10-21
### Added
- `references/advanced-animation.md` 4.1 節：九套擴充材質模板（shadow 光影皮影戲、chalk 黑板粉筆、cyanotype 藍晒日光圖、popup 立體翻翻書、tabletop 桌面實物定格、sand 燈箱沙畫、atlas 復古天文圖鑑、nightglow 夜光星空、stitch 毛線刺繡），沿用核心模板欄位並加「狀態」欄；全部標為提案，成本為初估，首次採用前須做一鏡測試。
### Changed
- `references/guided-production.md` 階段 3 風格選單擴充為核心六套＋擴充九套。
- `SKILL.md`、`README.md`、`VERSION` 版本同步。

## [2.11.0] - 2026-10-21
### Added
- `profiles/blackbear-science.md`：頻道定位三句標語（主標語、身分標語、選題標語）並存及各自用途。
- 八個內容系列：黑熊實驗室、自然月曆、黑熊散步、一張白板看懂、自然故事屋、家裡的科學（新）、黑熊的 AI 教具箱、老師的另一面，附既有作品對照。
- 台灣自然月曆（1–12 月季節錨點）、每月節奏建議、固定元素「考考你」開場、「黑熊觀察任務」片尾、「迷思破解」標記，以及選題界線。
### Changed
- 自然教室選題改以時序與季節性加頻道定位為主；不以各校教科書版本或教學進度表決定選題或評分，年級只調整用語與安全說明。
- `references/topic-radar.md`：自然教室時間窗、來源表（新增時令與季節來源，課綱改為核對正確性用）、評估理由加註時令契合度與所屬系列、報告「類別」欄填內容系列。
- `SKILL.md` 階段 0、1 同步；README、VERSION 版本同步。

## [2.10.0] - 2026-10-21
### Added
- `references/subtitle-style.md`：嵌入字幕固定樣式（一次一行、橫式 ≤17 字、白字黑框無底色、微軟正黑體粗體 58 級、水平置中離下緣 96 px）、斷句規則、對齊旁白停頓、字幕安全區、Shorts 規格（72 級、≤12 字、畫面高度約 65%）、兩版交付與驗收。
- `scripts/build/subs_oneline.py`：讀逐句字幕與旁白音軌，找句中停頓切成一行一行，輸出 `字幕_zh-TW_單行.srt／.ass` 並燒錄 `_完整版_單行字幕.mp4`；支援 `--format shorts`、`--no-burn`。
- `references/fixed-settings.md` 第九節「嵌入字幕與字幕安全區」。
### Changed
- `cards_lib.py`：新增 `safe_fit`，`render` 預設把圖卡縮到 y 880 以上（深色卡補格線、淺色卡延伸邊緣）；`photo` 的 lines／plate 上移，新增 `fit: safe`。
- `build.py`：`video.subtitle_safe`（預設 true）傳入圖卡與動畫；`type: anim` 畫面同樣縮到安全區。
- `build_video.bat`：最後一步執行 `subs_oneline.py`。
- `SKILL.md`、`build-pipeline.md`（第十二節）、README 同步。

## [2.9.1] - 2026-10-21
### Changed
- `references/fixed-settings.md`：AI Studio 配音的產生、下載 WAV、確認檔案已存到電腦、改名 `Sxx-Syy.wav` 與歸檔一律由 AI 操作（使用者固定要求），寫出五步流程。
- `SKILL.md` 階段 6 同步加入此規則。
### Added
- 踩坑紀錄：播放器停在中途時 Run 會被停用、選單未開導致文字誤入旁白框、Chrome 沿用上次存檔位置、重開 Playground 需重選 Achird 與 Style。

## [2.9.0] - 2026-10-21
### Added
- `references/style-guide.md`：新增「觸動人心與留存的腳本規則」十條：三拍開場、觀眾當主角、懸念並兌現、真實卡關與失敗、具體教學現場故事、`[節奏轉換]` 標註、情緒弧線、結尾回扣開場＋下一步、前 10 秒對上標題縮圖、具體留言問題。
- 腳本自我檢查表（10 項），以及用「觀眾續看率」曲線找下滑點、對照腳本句子的復盤方法。
- `profiles/ai-watch.md`：AI Watch 套用方式，含三拍開場範例、實測翻車段落、黑熊老師教學現場、常用懸念形式、安全爭議類的情緒弧線與留言問題。
### Changed
- `SKILL.md` 階段 3 開場改為三拍開場後再接頻道招呼，並要求寫完核對自我檢查表；階段 8 加入續看率曲線對照。
- 所有戲劇化設計明定必須建立在真實成果與證據上，不捏造翻車或故事。
- `README.md`、`VERSION`、`CHANGELOG.md`、`SKILL.md` 版本同步至 2.9.0。

## [2.8.0] - 2026-10-21
### Added
- `references/topic-radar.md`：AI Watch 題材由五類擴充為八類，新增「價格、方案與免費開放變動」「安全、隱私與爭議澄清」「教育與教師應用」，並列出各類指定來源。
- 觀眾需求證據（需求端訊號）來源表：本頻道留言、YouTube 搜尋建議、社群提問、Google Trends、教師研習問題；與供給端熱度分開記錄。
- AI Watch 附加評分：台灣可用性、需求證據、Shorts 延伸潛力（各 0–2 分），核心 6 項 /12 保留，合計 /18；新增可用性標示（✅💳🏢🌐❓）。
- 時效類型標示（時事／長青），廣泛掃描至少保留 2–3 筆長青題。
- 量化來源備援流程：雲端網路代理擋下 GitHub／Hugging Face／Hacker News／YouTube 時，改在使用者電腦執行腳本或以彙整來源補足，報告註明失敗來源並標【待補】。
- `scripts/topic_radar.py`：有來源抓取失敗時，在輸出末尾附加備援提示。
### Changed
- 報告格式新增時效類型、需求證據、可用性與附加評分欄位，推薦項加入 Shorts 三個切點；使用者要求更多選擇時可推薦超過 3 名。
- `SKILL.md` 階段 0、`profiles/ai-watch.md` 同步新規則。
- `README.md`、`VERSION`、`CHANGELOG.md`、`SKILL.md` 版本同步至 2.8.0。

## [2.7.0] - 2026-10-17
### Added
- `video-editing-workflow/SKILL.md`：獨立剪輯技能，涵蓋素材盤點、敘事剪輯、AI 輔助粗剪、動畫／錄屏混剪、DaVinci 後製分工與人工驗收。
- `references/editing-workflow-methods.md`：把 AI 剪輯助手、分鏡及角色連續性、Remotion＋DaVinci 的互補流程接入現有影片企劃管線。
- `references/three-video-editing-analysis.md`：記錄三份使用者提供逐字稿的摘要、時間碼與方法限制。
### Changed
- `SKILL.md` 加入剪輯任務路由及新參考文件；維持頻道品牌、配音和核定資產規則優先。
- `README.md`、`VERSION`、`CHANGELOG.md`、`SKILL.md` 版本同步至 2.7.0。

## [2.6.0] - 2026-10-15
### Added
- references/ui-narration-animation.md：逐句事件契約、UI元件狀態、持續角色與機構動作、木質程式模擬、左側放大講者及右側動畫、Flow回退與逐元件實際影格驗收。
### Changed
- 動畫講解以畫面演出旁白的動詞、順序與結果，解說以字幕為主；不能只讓整張素材移動或隨機亮鍵。
- 核定角色與品牌保持不變；新增左講者／右動畫配置，保留既有右下模式，舊工具須經合成轉接才能採新位置。
- 同步README、VERSION及相關動畫與固定設定引用，區分契約規格與通用渲染器的實作狀態。

## [2.5.1] - 2026-10-14
### Added
- references/guided-production.md：逐步引導模式、七階段選擇、最新AI候選搜尋、決策狀態與停止恢復規則。
### Changed
- 技能入口先路由引導模式：接受自訂或推薦主題，依序選風格、形式／時長、腳本、預覽，再製作。
- 未選設定不視為定案；已選項不重問；明確完整製作授權不額外插入關卡。

## [2.5.0] - 2026-10-13
### Added
- references/advanced-animation.md：雙頻道溫馨動畫工作流、六套材質模板、九種模組契約、片頭變體提案、需求表、生圖與動畫提示詞、分鏡與驗收。
- 同一18秒內容的紙藝／毛氈／數位插畫文字分鏡與相對成本，MVP及擴充順序。
### Changed
- SKILL.md加入進階動畫按需路由與階段4.6；animation-handoff與fixed-settings加入銜接說明。
- README補齊2.4.1交付目錄、版本紀錄及2.5.0可用範圍。
### Implementation status
- 新配置、渲染器與片頭仍為設計；既有品牌、聲線、配樂和影片管線保持核定設定。

## [2.4.1] - 2026-10-11
### Changed
- 主題根目錄以主影片名稱命名，下設主片及三支 Shorts，各有製作前／製作中／製作後。
- 正式 MP4 加上台灣時間 YYYYMMDD_HHMMSS；上架標題、說明欄、Tags、置頂留言整合為單一 TXT，最終逐字稿獨立。
- 新增 references/project-layout.md，交付目錄與舊工具工作區分開；現有專案不因技能更新自動搬移。

## [2.4.0] - 2026-10-10
### Added
- `references/real-test-workflow.md`：實測錄屏影片流程——結論只能來自錄影、開拍前確認方案權限、實測當天檢查表、`claude --permission-mode default`、乾淨資料夾與新對話、OBS 設定、卡片框合成（透明窗＋overlay）、片段表格式、抽格核對時間點、中斷 mkv 重新封裝、快轉標示、分享版壓縮、預覽版本與缺件清單。
- `references/ai-animation.md`：AI 影片生成工具操作補充（Google Flow／Veo 等）——角色動畫與資訊動畫分工、角色參考圖與「建立角色」、英文提示詞結構（共用 Style＋Avoid）、挑選與命名；角色表與素材 ID 仍依 `animation-handoff.md`。
- `scripts/build/make_narration.py`、`make_narration.bat`：在使用者 Windows 依 `旁白資料.json` 以 Gemini `gemini-3.8-flash-tts`／Achird 兩幕一組產生 `配音/Sxx-Syy.wav`；只用標準函式庫、可指定 `--data`／`--out`／`--model`／`--voice`／`--wait`、自動間隔 21 秒、已存在跳過、403／429 停下隔天接續。
- `History.md`：開發歷程（每版背景、實作案例、學到的事）。
### Changed
- SKILL.md：引用新文件；階段 2 加入「判定 AI 行為前一定回看錄影」；階段 4.5 加入 AI 影片生成工具補充；階段 6 加入旁白產生器。
- `references/fixed-settings.md`：雲端環境配音可用 `make_narration.bat`；額度補上每分鐘 3 次。固定設定本身不變。
- `profiles/ai-watch.md`：補充實測集指引。
- README：2.4.0 摘要、檔案結構、使用範例、最近更新、本版檢查。
### Fixed
- 2.3.0 的 CHANGELOG、README、SKILL.md 有幾處把換行寫成字面 `\n`，導致標題與表格列黏在同一行；已改回真正換行。
- 記錄 2026-10-09 誤判：把使用者按 Tab 接受的灰色建議字當成 AI 自行 commit／push；改為以錄影判定並寫入技能規則。

## [2.3.0] - 2026-10-10
### Added
- `references/youtube-growth-experiment.md`：流量來源辨識、三關固定資料實測、影片和 Shorts 交接及 24h／72h／7d／28d 數據複盤。
### Changed
- SKILL 與 README 增加以證據驅動的成長閉環，保留原有固定配音、品牌、素材驗證規則。

## [2.2.0] - 2026-10-08
### Added
- `references/animation-handoff.md`：生活化故事、可愛原創配角、動畫提示詞、角色與分鏡預覽、類比邊界及製作交接。
- `scripts/pack_video_bundle.py`：白名單素材 ZIP、待補項目、CRC 與 SHA-256；拒絕危險路徑、符號連結與缺少的必填檔案。
- 實測前預寫成功／部分成功／失敗旁白；依證據選擇配音分支，不虛構 UI 或成果。
- README／START_HERE 製作包範本，交給 Claude Code／Codex 製作時間軸、預覽與缺件清單。
### Changed
- SKILL.md 新增動畫預覽與素材包交接階段，保留固定品牌、配音、配樂與影片建置流程。
- README.md、VERSION、SKILL.md 與本更新紀錄統一標示 2.2.0；首頁補齊功能表及新增資源。
- 修正 README 中與 2.1.0 固定設定衝突的 AI Watch 品牌與對嘴角色舊說明。
### Tests
- 已驗證中文路徑、ZIP／SHA-256 完整性、缺件報告、必填缺件失敗、危險路徑與符號連結拒絕。
- 以 Docker 影片題目驗證動畫、品牌設定、未實測分支與代理交接流程；未執行完整影片渲染或平台發布。

## [2.1.0] - 2026-10-06
### Added
- `references/fixed-settings.md`：使用者定案、兩頻道通用的固定製作設定——Gemini Achird＋固定 Style（暫定配音只用 Zhiwei，禁止其他 TTS）、黑熊老師片頭、原創 lo-fi 配樂、右下角黑熊老師講課、片尾、Windows 一鍵檔與踩坑紀錄。
- `scripts/build/bear_presenter.py`：分層 SVG 黑熊老師角色依配音音量對嘴、眨眼、手勢，疊加到主片右下角（Playwright 逐格、透明背景）。
- `scripts/build/append_outro.py`：把核定片尾（含音樂）接到主片後。
- `scripts/build/build_video.bat`：Windows 一鍵檔（自動找技能資料夾、安裝套件、檢查 ffmpeg、build → 黑熊講課 → 接片尾，全程寫 `產生紀錄.log`）。
- 資產：`assets/brand-approved/v1/blackbear-science/intro/`（黑熊老師片頭與定案片頭音訊）、`character/`（黑熊老師分層 SVG 角色）、`music/`（原創配樂產生程式與授權紀錄）、`assets/common/watermark_transparent_1920x1080.png`。
- `.gitattributes`：.bat 固定 CRLF。
### Changed
- `build.py`：`timeline.json` 新增 `intro_len`、`scene_starts`。
- SKILL.md 規則優先順序加入固定製作設定；AI Watch 改用黑熊老師片頭與講課角色（取消「不借用自然教室素材」限制）；配音章節改為固定 Achird 設定。
- `profiles/ai-watch.md`、`profiles/blackbear-science.md`、`references/build-pipeline.md` 同步。
### Fixed
- 記錄 2026-10-06 實作踩坑：LF 換行的 .bat 不會執行、`setx` 需新視窗、新電腦缺 numpy、AI Studio 下載暫存檔被清掉、D:／G: 雲端硬碟代號不同。

## [2.0.0] - 2026-10-02
### Changed
- 使用者要求技能識別改名為 multichannel-video-workflow；同步 SKILL.md name、新安裝資料夾、呼叫方式及 topic_radar.py User-Agent。
- 舊識別不再使用；這是需要遷移的識別變更，因此升主版本。README 提供保留未提交工作、避免覆蓋與重複安裝的遷移步驟。
- 影片流程、兩頻道設定及五支核定片尾保留。

## [1.14.3] - 2026-10-02
### Changed
- 使用者核定五支片尾；正式版移除 DRAFT，保留畫面、文案、音樂與六秒節奏，另存 assets/brand-approved/v1。
- 更新頻道設定、README、核定清單及來源；核定範圍不擴大至其他獨立品牌資產。

## [1.14.2] - 2026-10-02
### Changed
- 依使用者影片截圖參考，透過影像工具清理重建熊掌徽章並合成六秒自然教室片尾；記錄重建來源與非原始檔限制，仍待核定。

## [1.14.1] - 2026-10-02
### Changed
- AI Watch 增加趨勢、工具實測、Coding、開源四種主題片尾，保留一致的品牌骨架。
- 自然教室片尾改為必須使用與右下角相同的熊掌原素材；v1 葉片草案淘汰，尚待原素材，不以替代圖示冒充。
- 生成腳本新增 --blackbear-logo，未提供時跳過自然教室片尾。

## [1.14.0] - 2026-10-02
### Added
- AI Watch 原創 Logo、4 秒片頭、6 秒片尾、獨立合成音訊、透明浮水印與 16 秒音床草案。
- 自然教室 6 秒片尾與獨立音訊草案，不取代核定片頭。
- scripts/create_brand_drafts.py、素材 manifest、視覺概覽與影音驗證記錄；所有草案待使用者核定，不自動啟用。
### Docs
- profiles 與 README 加入草案路徑、來源、用途及核定狀態；正式品牌素材缺口仍保留。

## [1.13.1] - 2026-10-02
### Fixed
- 修正共用選題評分、SEO、提示詞與範本中殘留的軟體限定、Papaya 標題套路、未驗證省錢承諾、固定句長／語速與強制英文產出。
- Facebook 文案標籤按頻道；`fb_post.py` 新增 `--channel`，未指定使用中性頁尾，英文文案改為選用，保留連結另存與複製能力。
### Docs
- 補齊兩頻道素材核定與缺口、生成器必填欄位、路徑解析、thanks 圖卡姓名與片尾後製限制。
- 將 style-guide 改為共用風格與精簡歷史研究摘要，不再保留其他創作者原句／縮圖範本作為生成規則。
- 依使用者授權將 GitHub repo 改名為 `multichannel-video-workflow`，更新文件與安裝網址；保留 `papaya-style-video` 技能識別與安裝路徑，記錄其他 clone 及外部引用遷移步驟。
### Tests
- 新增 Facebook CLI 回歸測試：三種頁尾、英文選用、HTML 跳脫、網址更新及多次匯出不覆蓋原稿。

## [1.13.0] - 2026-10-02
### Added
- `profiles/blackbear-science.md`：自然教室專屬受眾、選題、科學查證、課堂隱私與品牌影音規則
- `profiles/ai-watch.md`：AI 觀測站專屬受眾、趨勢與開源查證、實測、非聳動標題與品牌影音規則
- `references/channel-routing.md`：單一頻道路由、規則優先順序與跨頻道品牌隔離
### Changed
- `SKILL.md` 和 README 改為多頻道工作流；SEO 標題、語速、英文素材和社群宣傳依頻道設定檔及使用者指示調整
- 未備妥的 AI Watch 片頭／片尾標示待建立，不會套用自然教室熊掌與音樂

## [1.12.1] - 2026-10-01
### Docs
- 階段 7.5 加入發文方式：臉書連結預覽卡只在發文前產生（先貼網址等縮圖、分享偵錯工具「再次抓取」、已發出的貼文要刪掉重發）；用 YouTube oEmbed 檢查影片公開與縮圖
- `fb_post.py` 複製頁頁尾加上發文小技巧

## [1.12.0] - 2026-10-01
### Added
- 階段 7.5「臉書宣傳文」：使用者要求每支影片完成時一起產生，放在 `3_製作後/臉書宣傳/`
- `scripts/fb_cover.py`：臉書分享圖 1200×630（背景畫面、小標、兩行主標、工具膠囊、底部文字、熊掌徽章）
- `scripts/fb_post.py`：中英文案 → 一鍵複製頁 `facebook-post.html`；`--url` 代入 YouTube 網址並另存含連結的 .txt（不覆寫原稿）
### Changed
- 專案資料夾結構加入 `3_製作後/臉書宣傳/`；技能說明加入「臉書文」「宣傳文」「電影感」「預告片風格」「教學動畫」觸發詞
### Docs
- README：版本 1.12.0、階段表加入 7.5、檔案結構、使用範例、最近更新表

## [1.11.1] - 2026-10-01
使用者回報「有雜音、稍微晃動、重疊」→ 量測後修正
### Fixed
- `clean_tts()`：Gemini TTS 每個檔案開頭 10 ms 喀聲、結尾約 120 ms 滿格雜訊 → 自動清除；每句頭尾 5 ms 淡入淡出；旁白輕度去齒音（deesser）
- 轉場時舊鏡頭不再凍結在最後一格（繼續運鏡，位移限制在畫面內）；舊字卡在轉場前 1/3 淡出，不會和新照片重疊
- `zoom` 轉場只在中點交疊 2 格；`leak` 0.8 → 0.55 秒
- 動畫：回彈幅度 1.70 → 0.9；拖曳中的卡片畫在最上層；步驟排序改成側移→上下→歸位（重疊面積 0）；儀表板與投票版面切換改成先淡出再淡入
### Added
- `bgm_fit: {jumps: [[在第幾秒, 跳回第幾秒]]}`：在頻譜自我相似度最高的位置跳接（取代依小節循環，避免鼓點疊在一起）
### Docs
- build-pipeline.md 第十節：雜音與晃動的檢查方法

## [1.11.0] - 2026-10-01
第一次實作：《讓數位工具走進科學探究》（2026-10-07 蓮潭國小研習引起動機影片，電影預告片風格）
### Added
- 圖卡版型 `photo`：全幅照片（課堂實景、分鏡圖），左／右半透明面板（工具名稱膠囊＋標題＋逐步出現重點）、下方字卡、左下名牌、暗角；照片與文字分兩層（照片運鏡、文字固定並淡入滑上）
- `anims_lib.py`：教學模擬動畫 `type: anim`（依旁白句子觸發事件）：`title_reveal` 預告片片名、`moon` 月亮觀測（台南北緯 23°、月齡 ×12.2° 計算 18:00 位置與盈月相位）、`poll` 即時作答分布＋溫度計、`wall` 證據牆、`compare` 各組數據比較、`sort` 水生植物生活型分類、`variables` 步驟排序＋變因配對、`dashboard` 班級儀表板＋差異化分流、`cycle` 探究循環
- 運鏡 `cam`：push、pull、pan_l/r、tilt_up/down、push_l/r、still（次像素、照片沒指定時自動輪流）
- 轉場 `trans`：dissolve、whip_l/r（動態模糊）、flash、zoom、dip、leak（漏光）、cut
- 電影黑邊 `letterbox: true`（照片與動畫段；切到圖卡時 0.6 秒收合；浮水印自動上移）
- `pause_before`：某幕開始前的純音樂時間（片名動畫、段落呼吸）
- `bgm_fit`：依片長剪接配樂（開頭照原曲、中段依小節循環、最後一段對齊片尾，等功率交叉淡化）
- 合成音效開關 `sfx`／`sfx_whoosh`／`sfx_hit`（預設建議關閉：使用者不喜歡轉場音效）
- `--voice timing`：還沒有配音時依字數估長度輸出畫面預覽（旁白只拿來壓低配樂、不混進成品）；`--post` 指定輸出資料夾
- 圖片路徑先找影片專案資料夾、再找工作區（專案可以放在工作區外）
### Changed
- 總輸出加限幅（-3.6 dBFS）、AAC 改 256k：預告片配樂的密集鼓點在 192k 會過衝到 -0.2 dBTP，256k 實測 -2.8 dBTP
- 品質檢查的推近平順度抽樣避開進場轉場；x264 crf 19 → 18
### Fixed
- 回彈緩動在進度 ≤ 0 時有浮點誤差，元素提早露出

## [1.10.3] - 2026-09-30
### Added
- `md2txt.py` 同時產生 `置頂留言.txt`（取上架文案「置頂留言」段落，直接全選複製）

## [1.10.2] - 2026-09-30
### Added
- `md2txt.py` 同時產生 `YouTube標記.txt`：取上架文案「標籤」段落，去重複、檢查 YouTube 500 字元上限（有空白的標記多算 2 個引號），超過時從後面刪並列出

## [1.10.1] - 2026-09-30
### Added
- `scripts/md2txt.py`：上架文案 Markdown → 純文字 .txt（UTF-8＋Windows 換行，去掉 Markdown 符號，方便複製到 YouTube）
- `build.py` 輸出影片後自動把 `3_製作後/01_上架文案.md` 另存成 .txt
### Changed
- SKILL.md 階段 5：上架文案一律同時提供 .txt（使用者要求）

## [1.10.0] - 2026-09-30
### Added
- 圖卡版型 `image`（截圖／素材圖）、`code`（程式碼／終端機視窗，逐行出現）、`line_chart`（折線圖比較）→ 共 40 種
- 影片片段 `ss`：指定起點（不循環），可直接剪自己成品的片段
### Fixed
- 程式碼視窗與對話框的中文改用微軟正黑體（英文等寬字型沒有中文字，會變方框）
- 流程方塊依最長的一行計算寬度（支援兩行標籤）
### Docs
- build-pipeline.md：YAML 換行寫法與 shell 改檔時反斜線被吃掉的陷阱

## [1.9.0] - 2026-09-29
### Added
- **一鍵產生影片** `scripts/build/build.py`：一個指令完成配音 → 切句 → 時間軸 → 圖卡 → 逐格畫面 → 混音 → 字幕 → 輸出 → 品質報告；中間檔沿用，輸出不覆寫
- `scripts/build/cards_lib.py`：37 種通用圖卡版型，由 `畫面規格.yaml` 驅動；`steps` 讓項目隨旁白逐步出現（0.25 秒淡入）
- 配音：Gemini API（格式依 AI Studio「Get code」；免費方案每分鐘 3 次、每天 10 次，`scenes_per_request: 2` 可減半請求）或 Windows Zhiwei 暫定配音；分場音檔自動切成逐句
- 畫面：次像素推近、圖卡之間 0.3 秒溶接、浮水印逐格疊加（片頭與影片素材段關閉）、分段平行處理
- 品質報告：長度、解析度、響度、峰值、黑畫面、推近平順度（變異係數，上集實測 zoompan 1.2–1.9、次像素 0.05–0.35）
- `references/build-pipeline.md`：使用說明、規格格式、版型參數一覽
### Changed
- SKILL.md 階段 7：腳本定稿後優先使用一鍵產生

## [1.8.1] - 2026-09-29
### Fixed
- `references/production-notes.md`：圖卡慢速推近改用 Pillow 次像素逐格產生，不再用 ffmpeg zoompan（zoompan 每格取整數像素，慢速推近時「停約 12 格、跳 2 像素」，成品畫面輕微晃動）；新增檢查方法，以及「中間檔遺失時用 SRT＋段落表反推時間、只重做畫面」的修復做法

## [1.8.0] - 2026-09-29
### Added
- `references/production-notes.md`：沒有螢幕錄影時的自動粗剪流程（Windows Zhiwei 逐句暫定配音、品牌圖卡、自動組合）、浮水印規則、8 個常見陷阱與解法、輸出後品質檢查
### Changed
- `references/intro-spec.md` 同步：新增透明背景版、縮到角落版、深藍圓形徽章浮水印（1080p 疊加用、512、YouTube 150／300）
- SKILL.md 階段 7：浮水印擇一使用、影片素材段落關閉疊加浮水印；沒有螢幕錄影時可以先做粗剪

## [1.7.0] - 2026-09-29
### Changed
- 片頭畫面定案：白色熊掌 Logo＋深海軍藍底 #091D38 的「可愛揮手」動畫（腳掌落下回彈、趾頭依序彈出、爪子伸出、揮手、星星閃爍、「黑熊老師」浮出），取代原本規劃的「黑板＋粉筆＋V 字」
- `references/intro-spec.md` 改寫為定案版（視覺元素、分鏡時間軸、聲音、製作方式、剪輯規則、決策紀錄）
- 片頭影片與 Logo 屬於使用者品牌資產，存放在使用者工作區，不放進本 repo

## [1.6.2] - 2026-09-29
### Changed
- 片頭聲音定案：M1 尤克里里（Pixabay，ShidenBeatsMusic）＋C1 粉筆聲，**片頭無人聲**；取消配音口號
- 招呼語由主講旁白在片頭結束後說，避免重複打招呼
- `references/intro-spec.md` 改寫為定案版（分鏡與聲音時間對齊、檔案位置、剪輯規則）
- 音檔本身不放進本 repo（Pixabay 授權禁止單獨轉發素材）

## [1.6.1] - 2026-09-29
### Changed
- 開場白統一為「哈囉，大家好，我是黑熊老師。」（使用者確認），移除「觀眾是教師時改用各位老師大家好」的變體
- 結語五句經使用者確認定案

## [1.6.0] - 2026-09-29
### Added
- `references/intro-spec.md`：黑熊老師品牌片頭規格（約 4 秒：黑板、粉筆畫出黑熊老師、胸前白色 V 字亮起、有辨識度的配音口號；口號與聲音各三個方案）
### Changed
- 片頭不再沿用 Papaya 的做法（4.5 秒 Logo、旁白在第 2.5 秒疊上）：改為固定品牌片頭，主講旁白在片頭結束後才開始

## [1.5.0] - 2026-09-29
### Changed
- 開場白改為黑熊老師的問候語：「哈囉，大家好，我是黑熊老師。」（教師觀眾：「哈囉，各位老師大家好，我是黑熊老師。」）
- 結語改為：「好，今天關於 X 的介紹，就到這裡。我是黑熊老師，感謝大家觀看這部影片。如果你希望黑熊老師接下來拍什麼影片，請在底下的留言區留言告訴我。我們下次見，掰掰！」
- 明文禁止使用 Papaya 電腦教室的開場與結尾原句（避免版權與辨識度問題）；「不自我介紹」改為「只在開場與結語各說一次我是黑熊老師」
- 英文逐字稿的固定句對照同步更新（英文名稱暫定 Black Bear Teacher）
- 風格分析報告保留 Papaya 原句作為研究紀錄，並加註「我們的版本」

## [1.4.0] - 2026-09-29
### Added
- 階段 0.8「SEO 關鍵字研究」：`scripts/seo_keywords.py` 抓 YouTube 搜尋建議（需求）與搜尋結果前 N 支影片（供給：繁中比例、近 90 天數量、觀看數中位數），給出 🟢/🟡/⚪/🔴 機會判斷
- 階段 8「發布後 SEO 優化」：點閱率、流量來源、搜尋字詞報表 → 調整標題、說明欄、縮圖
- `references/seo.md`：YouTube SEO 規範（各項目的影響程度、關鍵字研究、標題、說明欄、章節、Hashtag、標籤、導流、發布後優化、禁止事項）
- `references/prompts.md` 新增 SEO 提示詞（關鍵字研究、SEO 版上架文案、發布後優化）
### Changed
- 標題：主要關鍵字必須在前 40 字內
- 說明欄：開頭加上 1–2 句含關鍵字的摘要（與 Papaya 刻意不同）
- 章節名稱使用觀眾的搜尋詞；Hashtag 3–5 個；標籤包含中英文、簡體與錯字寫法
- 腳本：開場 30 秒內旁白自然唸出主要關鍵字
- 選題雷達：推薦前 3 名後，加上搜尋需求檢查
- 發布清單：新增播放清單、結束畫面、資訊卡、英文標題與說明、置頂留言

## [1.3.0] - 2026-09-29
### Added
- 階段 0「選題雷達」：搜尋近 14 天國內外最新的 AI 模型、AI 工具或功能、開源專案、電腦軟體、組合技 → 15–25 筆候選（附來源與日期）→ 重複檢查（Papaya、YouTube 中文教學）→ 6 項評分 → 推薦前 3 名
- `references/topic-radar.md`：國外量化來源、國外產品與新聞、國內與中文圈、競品檢查的來源清單，以及報告格式與品質規則
- `scripts/topic_radar.py`：用公開 API 抓 GitHub 新興 repo、Hugging Face trending 模型與 Spaces、Hacker News 高分討論
### Changed
- 建立專案資料夾改為階段 0.5（題目選定後才建立）
- 選題評估新增「題目來源」與「重複檢查」欄位

> 1.2.0（多語言配音）已回滾，版本號不再使用。

## [1.1.0] - 2026-09-29
### Added
- 階段 3.5「同步英文逐字稿」：中英對照逐字稿（一行對一行）、英文 SRT（時間碼沿用中文版）、英文逐字稿.txt、英文上架文案（選用）
- `references/prompts.md` 新增英文逐字稿提示詞（含固定句英譯對照表）
- 專案結構新增 `2_製作中/字幕/`、`02_腳本_中英對照.md`
### Changed
- 音樂與音效：只用免費、非商用授權素材（YouTube 音效庫、Pixabay、Freesound CC0），風格柔和、輕鬆、簡單；需記錄授權
- 品牌尚未定案時使用暫代方案，並參照品牌待建立清單
### Removed
- 對嘴角色與虛擬主播模組（全片只用畫外音旁白）

## [1.0.0] - 2026-09-29
### Added
- `SKILL.md`：7 階段工作流程（專案建立 → 選題 → 步驟 → 腳本 → 分鏡 → 上架文案 → 配音 → 發布）
- `references/style-guide.md`：根據 6 支影片（逐字稿、說明欄、章節、影格）與 40 張縮圖歸納的風格規範
- `references/templates.md`：專案卡、選題評估、腳本、分鏡、剪輯、上架、發布、復盤範本
- `references/prompts.md`：縮圖與插畫生圖、TTS 聲線、對嘴吉祥物提示詞
- `README.md`、`VERSION`、`CHANGELOG.md`
