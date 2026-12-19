---
name: motion-explainer-workflow
metadata:
  version: 0.11.1
description: 旁白定稿後，把「黑熊老師的自然教室」或「AI 觀測站」影片做成動態圖文（紙張畫布加虛擬攝影機、卡片與標註動效、資訊圖表、逐格揭示）的技能：定調風格卡與鎖定清單、委派任務卡、真實素材比例、靜幀條審片與第三方看片，並以 Remotion 或 HyperFrames 渲染。使用者要求動態圖文、程式動畫解說片、Remotion／HyperFrames／Motion Showreel 畫面、風格卡、靜幀條、三停點（需求確認→風格幀→匯出前）、工作區預覽、成片硬指標驗收或實證比例檢查時使用。選題、腳本、配音、品牌與上架仍由 multichannel-video-workflow 負責；實拍素材剪輯由 video-editing-workflow 負責。
---

# 動態圖文剪輯工作流（motion-explainer-workflow）

版本 0.11.1（2026-12-19）。**三個元件實作並核可**：`template/science-components/evidence-kit/`（EvidenceHUD、DataMapOpener overlay、SourcePen 與三支樣片程式），使用者看過樣片核可。

0.11.0（2026-12-19）。**資料地圖冷開場與證據角標**：新增 `references/data-map-and-evidence-hud.md`，規範 EvidenceHUD、DataMapOpener、SourcePen 三個元件（規格完成，元件與樣片待建）。

0.10.0（2026-11-16）。**旁白逐字時間與同步元件**：主技能 `scripts/build/narration_word_timing.py` 產生 `words.json`，`template/narration-sync-components/` 提供以關鍵詞落點驅動的 SVG 元件與試片；畫面程式只寫句 ID＋旁白原詞（`S03@詞`），不寫秒數。詳見 `references/narration-sync-components.md`。

0.9.0（2026-11-10）：**整合音樂 MV 與藝術動畫工具**：本機安裝並釘選 mv-director（`79af43a`，音樂 MV：分軌、測拍、逐字對齊、卡點表、`check.py` 成片量測）、huashu-art-motion（`8a0d7d7`，9 種解說語法片段與 `film_gate.py` 反 PPT 門禁）、lemo-opuscar（`143f387`，66 種風格只讀選中的 `STYLE.md`）；都不裝成 skill／plugin，只叫用腳本。新增 `scripts/install_mv_tools.ps1`（共用 Python 3.12 venv；torch／demucs／對齊模型選用）、preflight 選用檢查。兩個 repo 的中文字型都是簡體子集，繁體要先補字。Windows 本機試跑：安裝、doctor、白板片段渲染與 film_gate 通過；完整 MV 待有授權歌曲。詳見 `references/music-mv-tools-integration.md`。

0.8.0（2026-11-04）：**整合 Motion Showreel（ConardLi/garden-skills，MIT，釘選 `2b9a893`）**：本機安裝、叫用它的渲染／確定性／文字框景／成片硬指標／工作區預覽／混音腳本，不複製上游原文；**動態圖文類影片改用三停點（需求確認 → 風格幀 → 匯出前）**；brief 增加對標、三種講法、鉤子與記憶點、禁止清單；新增渲染層對照表、音效提示表、`scripts/install_motion_showreel.ps1`、`scripts/showreel_to_bear.py`，以及白板＋黑熊試跑範本。詳見 `references/motion-showreel-integration.md`。

0.7.0（2026-11-04）：安裝並整合 `guanmo-ai/awesome-ai-motion`（作品與來源索引）及 `gongnyang/awesome-ai-motion`（動效卡、配方、Codex skill、短片 renderer），新增 `references/awesome-ai-motion-integration.md` 與安全的 Windows clone 腳本。兩份上游 checkout 存放於本機工具資料夾而非技能 repo；第三方作品及 bundled assets 仍依原授權處理。新增 `references/code-motion-prompt-workflow.md`：提示詞三元素、隔離短片原型、可觀察問題迭代、專案配方的跨題材驗證、模型公平比較，以及 HTML 預覽與 MP4 正式交付的界線。全片畫面依核定旁白逐句覆蓋，圖片／地圖運鏡、地理路徑、部位引線、授權與示意標示另依主技能 `../references/image-led-motion-graphics.md`。保留 `references/motion-graphics-ecosystem.md` 的 25 repo 選型，以及 `references/studio-style-production.md` 的 brief、STYLE_CARD、分鏡、時間軸、靜幀審查與成片驗收規則。未實測的效果不標為正式渲染器或已驗證。

## 分工

| 技能 | 負責 |
|---|---|
| `multichannel-video-workflow`（主技能，上一層資料夾） | 選題、腳本、配音（Achird）、品牌（黑熊片頭、黑熊老師講課角色、片尾、原創配樂）、標題縮圖、上架與復盤 |
| **本技能** | 旁白定稿後「畫面怎麼做」：定調、分鏡演法、委派、渲染、審片 |
| `video-editing-workflow` | 實拍素材盤點、粗剪、時間軸、混音與成片驗收 |

本技能不重新決定主技能的核定設定。共用設定直接讀主技能的檔案，不另存副本：

- `../references/fixed-settings.md`：配音、片頭、配樂、講課角色、片尾、字幕軌（規則優先順序：使用者本次指示 → fixed-settings → 頻道設定檔 → 本技能）
- `../profiles/blackbear-science.md`、`../profiles/ai-watch.md`：頻道受眾、語氣、查證與品牌
- `../references/subtitle-style.md`：字幕軌斷句與字幕安全區
- `references/motion-graphics-ecosystem.md`：25 個 Motion Graphics repo 的用途、排序星數快照、選型／安裝方式及授權注意事項
- `references/awesome-ai-motion-integration.md`：雙 repo 的本機安裝位置、作品檢索、動效卡／配方查找、短片試作與授權邊界
- `references/code-motion-prompt-workflow.md`：AI 程式動態圖形與 HTML 動態簡報的提示詞、原型、迭代、配方驗證及 renderer 交接
- `references/narration-sync-components.md`：旁白逐字時間（`words.json`）、落點寫法、同步元件庫與配音內容核對
- `references/data-map-and-evidence-hud.md`：**資料地圖冷開場、證據角標 HUD、一手證據直出筆圈**（0.11.0）——三個元件的屬性、外觀、資料授權要求、驗收與試作順序；自然教室科普片要用真實證據開場或標示素材來源時讀取
- `references/music-mv-tools-integration.md`、`scripts/install_mv_tools.ps1`：mv-director／huashu-art-motion／lemo-opuscar 的角色、安裝、繁體字型、音樂授權、品牌接合、`film_gate.py` 門禁與試跑紀錄
- `scripts/install_motion_reference_repos.ps1`：Windows 淺層 clone 安裝腳本；預設放在 `AI-Video-Tools\motion-explainer\ecosystem\awesome-ai-motion\`，保留既有 checkout，不覆寫非 Git 資料夾

## 什麼時候用

主技能階段 3 腳本定稿後，依主技能 `../references/image-led-motion-graphics.md` 先確保每句旁白都有具體畫面；且影片形式是動態圖文（畫面主要由程式產生的版面、卡片、圖表與攝影機運動構成）時轉來本技能。先依 `references/awesome-ai-motion-integration.md` 用 guanmo-ai 找參考、用 gongnyang 查動效與配方，遇到 AI 程式動畫或互動簡報時依 `references/code-motion-prompt-workflow.md` 建 brief、做隔離原型並驗證配方；再讀 `references/motion-graphics-ecosystem.md` 按需求從 HyperFrames／Remotion 與可選 2D／3D／科學動畫工具中選渲染器；不可為了使用工具增加不必要的渲染引擎。以下情況不用：整支是實拍或錄屏（用 `video-editing-workflow`）、只需要 `build.py` 現有圖卡就能完成（留在主技能）。

## 固定原則

- **不燒錄字幕**：字幕只輸出獨立字幕軌（SRT，沿用主技能 `subs_oneline.py`）。畫面中的文字是動態圖文的一部分（標題、標籤、圖表數字），不是逐句字幕；不要把旁白逐句打在畫面上。
- **幀率依風格決定**，在定調步驟寫進鎖定清單，之後全片不改：

  | 風格類型 | 幀率 |
  |---|---|
  | 紙張畫布加攝影機、大量圖文移動、資訊圖表 | 60 fps |
  | 手作材質（黏土、毛氈、皮影、定格、沙畫） | 30 fps 時間軸，角色動作 12–15 張／秒 |
  | 實拍為主、少量圖文 | 跟隨實拍素材（通常 30 fps） |

- **實證優先**：真實的東西（實拍、真實照片、真實介面錄屏、官方文件或資料圖表、真實檔案）才算實證；AI 生成插圖與示意動畫不算。各頻道下限見 `references/evidence-ratio.md`（第 2 步建立；建立前先用主技能交接單的初始值：自然教室一般 35%、故事屋／白板 15%、AI 觀測站 45%）。
- **示意不冒充證據**：示意動畫要標明示意；真實介面一律錄屏，不重畫成假 UI。
- **來源原則**：參考影片與文章的方法只當公開參考，以自己的話改寫並註明出處；不複製他人提示詞、Skill 原文或付費課程內容，也不仿製其品牌外觀。

## 流程總覽

**三停點（2026-11-04 使用者決定，動態圖文類影片預設）**：只在 ① 需求確認（含腳本定稿版本、片長、畫幅、幀率、旁白／BGM／音效來源、實證目標、是否邊做邊看）、② 風格幀（已定風格 3 張；未定則 3 個方向拼成 `qa/directions.png`）、③ 匯出前（工作區預覽，雲端改傳 720p 預覽＋抽幀表）停下來等使用者；其餘步驟自己做完並自查。下列 1–8 步都照做，但只有這三處要等回覆。指令、衝突處理與驗收細節見 `references/motion-showreel-integration.md`。

1. **接收**：從主技能取得定稿腳本、旁白句 ID、正式配音（或暫定 Zhiwei）、頻道、品牌資產路徑。正式配音到齊前只做靜幀，時間軸以實際音檔為準，不以字數猜秒數。**接收配音時先跑主技能的去除摩擦聲檢核**（`../scripts/build/narration_noise_check.py`，修到「摩擦／爆音」「句中換氣／擦聲」都 0 處；長片每章交片前再疊整章人聲軌複檢，見 `../references/chapter-production-loop.md`）；拼接多段配音時只取到每段最後一句結束後約 0.2 秒，不要保留到檔尾。
2. **定調**：依旁白提 4–6 個候選風格，每個用同一句旁白出樣幀，使用者對著樣幀挑；選定後寫風格卡（背景、色板、字體、進出場約定、不要清單）與鎖定清單（畫幅、解析度、幀率、字幕軌、品牌固定項）。主技能 `references/advanced-animation.md` 的材質模板可當候選來源。
3. **首段做到成片**：先把第一段（約 30–60 秒）做到可交付品質，確認風格卡可行再鋪開其餘段落。
4. **分鏡與委派**：每個分鏡（約 3 分鐘以內）寫任務卡：目的、風格卡、觀眾、可用素材與工具、樣片、紅線；只給框架，不規定每一格怎麼演。
5. **先靜幀後動態**：每個分鏡先輸出可重複定位的靜幀條審查，修正最影響理解、可讀性或品牌一致性的問題，再渲染；短片可用三張代表幀，長片按分鏡覆蓋主要狀態，不固定要求每段只能渲一次。
6. **看片與硬指標**：先跑 `inspect.mjs qa`，尺寸、幀率、時長、幀數、音軌、黑格、響度、真峰值這幾項是程式判定，任何 FAIL 不交付。疊黑熊、接片尾後的最終檔再跑一次。接著做反 PPT 檢查（關字幕看畫面）。成片再交給沒參與製作的另一個模型或人，像觀眾一樣看並回饋；觀感不用程式打分。
7. **成片前聲音檢核**：對最終旁白總軌再跑一次去除摩擦聲檢核，並抽聽每段配音的接縫（段落結尾＋下一段開頭）。
8. **交回主技能**：成片（不含字幕）＋單行 SRT＋分鏡表＋實證比例紀錄，由主技能接片頭片尾、講課角色、上架。

AI 程式動畫的提示詞與迭代流程見 `references/code-motion-prompt-workflow.md`；所有動態圖文需逐句對齊旁白並讓照片／地圖參與敘事；標註和示意規則見主技能 `../references/image-led-motion-graphics.md`。細化 brief、風格卡、分鏡欄位、靜幀覆蓋和驗收方式時，讀 `references/studio-style-production.md`。這份參考把固定「三張靜幀」調整為按影片長度與分鏡覆蓋：短片可用三張代表幀，較長內容需檢查每段主要狀態。

## 渲染工具

Remotion 與 HyperFrames 已安裝在使用者的 Windows 電腦（`%USERPROFILE%\AI-Video-Tools\motion-explainer\`）；Motion Showreel 用 `scripts/install_motion_showreel.ps1` 安裝。**2026-10-22 實測結論見 `references/tool-choice.md`**：畫面程式先寫成「給時間 t 就畫出畫面」的純函式，兩個工具包同一個函式畫面幾乎相同；預設用 HyperFrames（記得 `--fps 60`），需要 React 元件重用時用 Remotion。原暫定比較：

| 工具 | 寫法 | 暫定適用 |
|---|---|---|
| Remotion 4 | React 元件，逐幀計算（`useCurrentFrame`） | 資料驅動、需要精確數值或大量重複元件的分鏡；授權：個人（含商業）、3 人以下團隊、非營利免費，若日後以學校名義製作先再確認一次 |
| HyperFrames | HTML／CSS＋可尋幀動畫（GSAP、CSS、Lottie），無建置步驟，Apache 2.0 | 版面設計導向、要快速迭代樣幀的分鏡 |
| Motion Showreel（2026-11-04 加入） | `window.render(t)`＋`READY` 的單頁（與 `setT(t)` 同契約），Canvas／SVG／DOM／WebGL／Three.js 混用；附確定性、文字框景、逐鏡動作報告、`inspect.mjs qa` 硬指標、`editor.mjs` 工作區、`narration.mjs` 旁白匯入與混音 | 三停點流程的動態圖文、要工作區預覽或程式判定驗收時；MIT，裝在 `AI-Video-Tools\motion-explainer\ecosystem\garden-skills\`（`scripts/install_motion_showreel.ps1`） |


依效果選哪一層畫（DOM、SVG、Canvas、WebGL、Three.js、p5.brush）見 `references/motion-graphics-ecosystem.md` 末節「渲染層對照表」。

三者都要把中文字體放進專案資料夾一起打包（Noto Sans TC，OFL），否則渲染機器沒有字體時中文會變方框。

## 安裝與環境檢查

本機參考庫由 `scripts/install_motion_reference_repos.ps1` 安裝，分別是 guanmo-ai 作品索引與 gongnyang 動效指南／Codex skill；安裝位置、用法與授權界線見 `references/awesome-ai-motion-integration.md`。兩 repo 不複製進本技能 Git repo。可由本技能 Windows 安裝流程安裝的影片渲染器仍是 Remotion 與 HyperFrames。其餘工具依 `references/motion-graphics-ecosystem.md` 評估，不會靜默加入共用相依套件。選用新的 renderer 後，先建立隔離試作目錄，跑 5–10 秒中文樣片並檢查字型、幀率、音訊、透明背景與可重現性；通過後才寫入 `tool-choice.md` 實測紀錄。

- Windows 一次安裝：把 `scripts/setup_windows.bat` 雙擊執行（或在 repo 內直接執行）。它會檢查 Node（需 22 以上）與 FFmpeg、在 `AI-Video-Tools\motion-explainer\remotion` 執行 `npm install`、為 HyperFrames 安裝無頭 Chrome（`npx hyperframes browser ensure`）、選擇性安裝 HyperFrames 的 Claude Code 外掛，最後跑 preflight 並寫入 `安裝紀錄.log`。
- 檢查：`python scripts/preflight.py [--root <motion-explainer 資料夾>] [--json]`。檢查 Node、FFmpeg、中文字體、Remotion 專案與 HyperFrames；缺必要項目時回傳非 0。
- **一鍵複製安裝提示詞**：換電腦或要重裝時，把下面整段貼進該台 Windows 的 Claude Code（或 Codex）執行；它與 `setup_windows.bat` 同流程，跑完留下 `安裝紀錄.log` 與 `preflight.json` 供核對。工作資料夾不在預設位置時，先改第一段的路徑。

  ```text
  請在這台 Windows 電腦幫我安裝「動態圖文」影片工具環境，並在每一步確認結果。工作資料夾是 %USERPROFILE%\AI-Video-Tools\motion-explainer（裡面已有 remotion\、hyperframes\、fonts\、preflight.py、setup_windows.bat）。

  規則：
  - 用 PowerShell 執行；不要刪除任何既有檔案或資料夾，也不要改動 remotion\src 與 hyperframes\index.html 的內容。
  - 已經裝好的項目就跳過，不要重裝或升級。
  - 每一步的指令輸出都附加寫進 motion-explainer\安裝紀錄.log。
  - 任何一步失敗就停下來，告訴我錯誤訊息和建議的修法，不要自行換其他工具替代。

  步驟：
  1. 檢查 node -v（需要 22 以上）、npm -v、ffmpeg -version。Node 低於 22 才用 winget install OpenJS.NodeJS.LTS；沒有 FFmpeg 才用 winget install Gyan.FFmpeg（裝完要開新視窗讓 PATH 生效）。
  2. 進入 motion-explainer\remotion，執行 npm install，再執行 npx remotion browser ensure。
  3. 進入 motion-explainer\hyperframes，執行 npx --yes hyperframes@0.8.183 browser ensure。
  4. 若有 claude 指令，執行 claude plugin marketplace add heygen-com/hyperframes 和 claude plugin install hyperframes@hyperframes；沒有就略過並記錄。接著執行 git -C "$env:USERPROFILE\.claude\plugins\marketplaces\hyperframes" lfs pull 補抓 LFS 檔案（失敗不中斷，記錄即可）。
  5. 回到 motion-explainer，執行 python preflight.py --root . ，再執行 python preflight.py --root . --json > preflight.json。
  6. 用一張表回報：每個檢查項目 ✅／❌、版本號、還缺什麼。最後確認 fonts\ 裡有 NotoSansTC 字體檔與 OFL.txt。
  ```

  不用 AI 時，也可以在 PowerShell 貼上：`& "$env:USERPROFILE\AI-Video-Tools\motion-explainer\setup_windows.bat"`。
  新電腦的 motion-explainer 資料夾還沒建立時，先從 repo 複製 `scripts/preflight.py`、`scripts/setup_windows.bat`，並準備 `remotion/`（Remotion 4 起步專案）、`hyperframes/`（`npx hyperframes@0.8.183 init`）與 `fonts/`（Noto Sans TC＋OFL.txt）。
- **HyperFrames 外掛的 Git LFS 檔案**：`claude plugin marketplace add heygen-com/hyperframes` 只會取得 Git LFS 佔位檔（2026-10-22 實跑時有 84 個），Claude Code 不會自動下載內容。外掛本身照常可用；HyperFrames 範例素材、圖片或字型打不開時，執行：

  ```powershell
  git -C C:/Users/user/.claude/plugins/marketplaces/hyperframes lfs pull
  ```

  （換電腦時把 `user` 換成該電腦的使用者名稱，或用 `"$env:USERPROFILE\.claude\plugins\marketplaces\hyperframes"`。）`install_windows.ps1` 與 `setup_windows.bat` 已在安裝外掛後自動補抓；外掛市集更新（`claude plugin marketplace update`）後若又出現佔位檔，再跑一次。
- 2026-10-22 已在使用者 Windows 實跑（`install_windows.ps1`）：Node 24.15.0、FFmpeg 8.1.2、Remotion 4.0.537、HyperFrames 0.8.183＋無頭 Chrome 152、HyperFrames Claude Code 外掛，preflight 全部通過。
- 雲端容器或使用者電腦的 Linux 工作區不等於 Windows 本機：在那裡跑通的結果只代表程式可行，Windows 的安裝狀態以 Windows 上執行 preflight 的紀錄為準。

## 第一支實作的經驗（2026-10-22）
- **畫面**：整片寫成一個 `comp.html`（大畫布＋站點卡片＋攝影機關鍵影格，`setT(t)` 可尋幀），依 `timing.json` 的逐句時間排出每張卡片出現時間；雲端 Playwright 4 個並行逐幀擷取 60 fps。改哪一段就只刪那段幀重渲。
- **卡片疊放**：後出現的元素要在上層（`z-index` 依出現時間），否則後加的卡片背景會蓋掉先排好的字。
- **先出靜幀表再渲染**：每輪改版先輸出 12 張關鍵時刻靜幀拼成縮圖表檢查；第一輪就抓到文字沒定位、太陽太大擋字、長條圖文字被切等問題。
- **第三方看片有用**：另一個模型看縮圖表＋逐字稿，指出開場空白卡、畫面比旁白慢、地軸圖缺陽光方向等，修正後再輸出。
- **實證比例**：實拍改模擬後實證掉到約 26%；靠讓鏡頭在真實素材（NASA/SDO、CC 授權照片、中央氣象署官方表格）停留更久補到約 42%，但最長無實證空窗仍約 55 秒（示意＋兩段模擬連在一起）。實驗類題目要盡量真的拍，模擬只當補充。
- **公開素材取得**：雲端容器連不到 Wikimedia／NASA／氣象署；用使用者 Chrome 讀 Commons API 找檔與授權。Chrome 連續下載會被擋、而且會跳另存新檔視窗（使用者不在時沒人能按），改用「在分頁把圖片放大分塊顯示＋截圖拼接」取得約 1570 px 的版本，足夠做照片卡；官方 PDF 表格直接在 Chrome 檢視器截圖。
- **交付**：成品寫回使用者電腦時，平台會在 MP4 加入 C2PA 內容憑證（uuid 區塊，約 6 KB），檔案仍可正常播放；不要繞過或移除這個標記。單檔超過 30 MB 時分割傳送，到電腦上再接回並核對雜湊。

## 檔案（建置進度）

| 檔案 | 狀態 |
|---|---|
| `SKILL.md`、`scripts/preflight.py`、`scripts/setup_windows.bat`、`scripts/install_windows.ps1`（PowerShell 版；雙擊 `scripts/啟動安裝_PowerShell.bat` 即可執行） | 第 1 步完成 |
| `references/style-card.md`、`task-card.md`、`evidence-ratio.md` | 第 2 步待建 |
| `scripts/still_strip.py`、`contact_sheet.py`、`references/still-strip-review.md`、`sample-library.md`、`motion-vocabulary.md` | 第 3 步待建 |
| `references/tool-choice.md`（Remotion 與 HyperFrames 同鏡比較） | 第 4 步完成（2026-10-22） |
| `references/motion-graphics-ecosystem.md`（25 個 Motion Graphics 專案目錄與整合路由） | 第 6 步完成（2026-11-03；repo 清單研究，未代表其餘工具已安裝或實測） |
| `references/awesome-ai-motion-integration.md`、`scripts/install_motion_reference_repos.ps1`（雙 repo 安裝與使用路由） | 第 7 步完成（2026-11-03；本機 checkout 安裝，效果未逐項實測） |
| `template/remotion/`、`template/hyperframes/`、`scripts/evidence_check.py` | 第 5 步待建 |
| `references/motion-showreel-integration.md`、`scripts/install_motion_showreel.ps1`、`scripts/showreel_to_bear.py`、`template/showreel-whiteboard-pilot/`、preflight 的 Motion Showreel 檢查 | 第 8 步完成（2026-11-04；雲端試跑通過，Windows 本機待實測）。上游 `render.mjs --sheet`／`inspect.mjs sheet / strip / phone` 可取代第 3 步待建的 `still_strip.py`、`contact_sheet.py` |
| `references/music-mv-tools-integration.md`、`scripts/install_mv_tools.ps1`、preflight 的 MV 工具檢查 | 第 9 步完成（2026-11-10；Windows 本機安裝、doctor、huashu 白板片段＋film_gate 通過；完整 MV、對齊模型、繁體補字待實測） |
| `references/data-map-and-evidence-hud.md`（EvidenceHUD、DataMapOpener、SourcePen 規格） | 第 10 步完成（2026-12-19）：規格＋`template/science-components/evidence-kit/` 元件與三支樣片，使用者核可；資料地圖 `gap`／`section` 版型待做 |

## 參考來源

- 翔宇工作流〈AI 視頻剪輯實戰：用 Claude Opus 5.5 剪口播長視頻〉（2026-10-21）https://www.youtube.com/watch?v=cRsNCh_HvsA ；配套免費文章 https://xiangyugongzuoliu.com/42-ai-video-editing-skill/ 。本技能的委派任務卡、風格卡／鎖定清單、靜幀條審片與實證比例概念參考此來源，全部以自己的話改寫，數值依本頻道另訂。
- Code 秘密花園〈【經驗開源】AI 做動畫影片完全指南：原理、技巧、Skill 一次給全〉（使用者提供逐字稿，2026-11-04）與 Motion Showreel：https://github.com/ConardLi/garden-skills/tree/main/skills/motion-showreel （MIT）。只摘要方法並叫用其腳本，不複製其 SKILL 或風格檔原文。
- Remotion 授權 FAQ：https://www.remotion.dev/docs/license/faq
- HyperFrames（HeyGen，Apache 2.0）：https://github.com/heygen-com/hyperframes
