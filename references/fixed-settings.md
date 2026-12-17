# 固定製作設定（2026-10-06 使用者定案）

> 使用者指示：以下設定「固定都要寫到技能裡」，兩個頻道（黑熊老師的自然教室、AI 觀測站）的正式影片一律照做，不再每支重新挑選或另寫。
> 規則優先順序仍是：使用者本次指示 → 本檔固定設定 → 頻道設定檔 → 共用流程。本檔取代先前「AI Watch 不得使用熊掌／黑熊素材」的限制。

## 一、配音（固定，不得換成其他 TTS）

| 項目 | 固定值 |
|---|---|
| 正式配音 | Google AI Studio（Generate speech）／ Gemini API，模型 `gemini-3.8-flash-tts`，聲音 **Achird**（單一講者），`scenes_per_request: 2` |
| 語速 | 每分鐘約 **270～290 字**（2026-11-03 使用者定案：比舊的 240～260 快約 10–15%）。語速一律寫在 Style 裡讓模型**直接講快**；**禁止**產生後再用 rubberband／atempo 等方式拉速。長片使用者嫌慢時用快語速 Style（`gemini_tts.py --pace fast`，實測約 304 字／分、亮度在範圍內；2026-11-25《尼莫點》核可，見 `chapter-production-loop.md` 第二節） |
| 聲線定案 | 2026-11-03《黑面琵鷺為什麼選台南過冬》v2 為核定聲線（使用者：「這個聲線定住」）。參考樣本與量測範圍見下方「聲線定案與參考樣本」 |
| 暫定配音 | 只能用 Windows 臺灣國語 **Zhiwei**（`build.py --voice zhiwei`）；**禁止**改用 Kokoro、espeak、Edge TTS 等其他聲音當暫定或正式配音（2026-10-06 使用者退件：大陸腔、不是黑熊老師的聲音） |
| 雲端環境 | 雲端容器連不到 Gemini 也沒有 Zhiwei → 不要在雲端自行產生配音；改請使用者在 Windows 執行 `scripts/build/build_video.bat`（整支影片）或 `scripts/build/make_narration.bat`（只產生旁白，讀 `旁白資料.json`，2026-10-10 起），或用 AI Studio 網頁產生後存進 `2_製作中/配音/Gemini/Sxx-Syy.wav` |

Style 一字不改，只替換最後一行的「本片術語清單」：

```
自然的臺灣國語男聲，一位四十歲左右的自然科老師，在教師研習中耐心講解：溫暖、厚實、穩重，帶著親切的微笑感。
是「講」不是「唸」：句子流暢連貫，語速稍快、輕快有精神（每分鐘約 270 到 290 字），重要概念前稍微停頓，「……」處停頓約 0.8 秒，
每一行結尾停頓約半秒，「好，」開頭的句子前停頓稍長。重點詞自然加重，尾音自然收住不拖長。不要播報腔、廣告腔、朗誦腔。
英文術語用自然的英文發音，不要逐字母拼讀：<本片術語清單>。
```

- AI Studio 網頁版：Speaker 1 選 Achird → Style 貼上全文 → 每次貼兩幕旁白（一行一句）→ Run → 下載 WAV，依幕號改名（`S01-S02.wav`）。下載是 24 kHz 單聲道，build.py 會自動清頭尾雜訊、切句。
### 聲線定案與參考樣本（2.25.0，2026-11-03 使用者定案）

- **定案組合**：模型 `gemini-3.8-flash-tts`＋聲音 Achird＋上方 Style（語速 270～290 字／分）。AI Studio 網頁版與 `make_narration.bat`（API）用同一組設定。
- **參考樣本**：`assets/brand-approved/v1/blackbear-science/voice/achird_reference_2026-11-03.mp3`（33 秒，《黑面琵鷺》S01，未經任何後製）。新片配音產生後，先跟這段比聽。
- **量測範圍**（9 幕、核定版）：語速 265～305 字／分（平均約 281）；音高中位數約 120～145 Hz；亮度（頻譜重心中位數，`librosa` n_fft 1024、取音量前 50% 的幀）約 1200～1560。亮度明顯高於 1600 時，聲音會變薄、不像黑熊老師。
- **禁止事後拉速（踩坑紀錄）**：2026-11-03 先用舊語速產生（約 245 字／分），再用 rubberband 拉快 12～15%（保留音高與共振峰）。音高沒變，但亮度升高 8～13%（例：S01 1485→1674），使用者立刻聽出「不是黑熊老師的聲線」。A/B 比較後改為在 Style 寫 270～290 字／分重新產生，亮度回到範圍內，使用者確認。
- **產生時的打字檢查**：貼進 AI Studio 的旁白要先截圖核對罕用字（例：魚塭的「塭」U+586D 曾誤成「塢」「塍」，「掰掰」曾誤成「掀掀」），確認無誤才按 Run；錯字版不要下載。
- **瀏覽器與下載位置**：使用者電腦可能連著不只一個 Chrome。下載後一定要到該電腦的「下載」資料夾確認新檔真的出現（約 48,000 bytes／秒）；沒有出現就換另一個瀏覽器，不要假設已下載。

### AI Studio 產生與下載 WAV 一律由 AI 操作（2026-10-21 使用者固定要求）

使用者已開好 Google AI Studio（或已連上 Claude in Chrome）時，**產生配音、按下載、取回 WAV、改名歸檔全部由 AI 操作**，不再請使用者自己點下載或改名。使用者這項授權涵蓋本流程所有 WAV 下載，不必每段再問一次。

1. 在使用者 Chrome 開新分頁到 `aistudio.google.com/generate-speech` →「Create new dialog」→ Speaker 1 搜尋並選 **Achird** → Style 貼上本節固定 Style（只換最後一行術語清單）。
2. 每次貼兩幕旁白（一行一句）→ Run → 等播放器出現總長度。
3. 先暫停播放器，再按播放器上的「Download」（找不到座標時用 find 取得按鈕 ref 再點）。
4. **每段下載後立即在使用者電腦確認檔案真的存在**（`device_bash` 列出下載資料夾最新的 `Generated Audio …wav`，比對大小／長度：24 kHz 16-bit 單聲道約 48,000 bytes／秒）。沒出現就重按一次，不要假設已下載。
5. 依產生順序改名為 `S01-S02.wav`、`S03-S04.wav`…，複製到單支影片 `製作中/配音/Gemini/`（工具工作區為 `2_製作中/配音/Gemini/`），再傳回雲端給 build.py。原始下載檔不刪除。

踩坑紀錄（2026-10-21《Nano Banana 2.1 做教材插圖》）：
- 播放器停在中途（暫停或剛下載完）時，「Run」會變成 `aria-disabled=true`，按了沒反應；把進度條拖到最後、讓它播完，Run 才會恢復。
- 連續操作時，Speaker 面板或 Style 選單偶爾沒打開，文字會被打進旁白框；每個開選單動作後先截圖確認再輸入。
- Chrome 會沿用「上次存檔位置」：前兩段 WAV 存進了專案資料夾，不在「下載」。找不到檔案時兩處都查，誤放的檔案移到 `配音/Gemini/_未使用的舊版/`。
- 網頁版重新整理或重開 Playground 後，Achird 與 Style 會重設，要重新選。

- Gemini 語音是生成的：音色固定，但每次語氣、停頓略有差異；同一支影片同一天用同一組設定一次產生完。
- **去除摩擦聲／爆音檢核（必做，2.15.0）**：每個 Gemini WAV 產生後、以及合成旁白總軌後，都執行
  `python scripts/build/narration_noise_check.py <旁白.wav>`；有「摩擦／爆音」就用 `--fix <新檔.wav>` 靜音後另存（不覆寫原檔），再跑一次確認「摩擦／爆音」為 0 處。「其他」類（可能是換氣、語助詞或真的語音，例如句尾的「掰掰」）只列出，人工聽過再決定。成片前也要用同一支工具檢查最終旁白軌。
  **2.41.0**：工具新增「句中換氣／擦聲」（說話段之間、比人聲低 14–42 dB、連續 ≥ 0.12 秒且沒有音高），並把相隔 ≤ 60 ms 的爆音併段；`--fix` 兩類都會靜音（不剪長度）。兩類都要修到 0 處。長片逐章製作時，每章再用 `voice_stem_from_timing.py` 疊成整章人聲軌複檢，0 處才做下一章（`chapter-production-loop.md` 第一節）。
  實例（2026-11-25《尼莫點》CH01）：舊版回報 0 處，使用者仍聽到擦聲；實際有小熊句尾爆音 1 處（中間夾一格靜音而漏抓）、黑熊老師快語速句中換氣 6 處。
  實例（2026-10-22《地球離太陽最近，為什麼是冬天？》）：三段配音的**檔尾都有 0.12–0.16 秒、比人聲大 16–19 dB 的寬頻爆音**，聽起來像摩擦聲；只做 15 ms 淡出蓋不掉，直到成片交付後才被使用者聽出來。合成旁白時只取每段最後一句結束後約 0.2 秒，不要保留到檔尾。
- **清除配音結尾爆音（必做，2.54.1，2026-12-16 使用者指定一定要寫入技能）**
  - **原因**：Gemini 會在音檔後面附一段「AI 產生」標記（C2PA，約 7.7 KB）。把整份資料當成聲音寫進 WAV，就會在每段結尾播出約 0.16 秒、比人聲大 14–18 dB 的滿刻度爆音，而且緊貼最後一個字。
  - **第一道：產生時就拿掉**。`make_narration.py`、`gemini_tts.py`、`build.py` 寫檔前呼叫 `strip_metadata()`。專案資料夾裡 2.54.1 以前複製的旁白產生器要換成新版。
  - **第二道：每個原始配音檔都檢查**。`python scripts/build/narration_noise_check.py <配音.wav> --fix <新檔.wav> --strict`。「檔尾中繼資料爆音」依標記的起訖位元組精準切除，人聲不動、長度不變。
  - **第三道：旁白總軌再檢查一次**，四類都 0 處才能混音；`scripts/hud3d/mix.py` 會自動檢查，有雜音就停止。
- **旁白重複唸／唸錯檢查（必做，2.57.0）**：配音接段、插入字卡停頓、局部重錄之後，跑 `scripts/build/narration_repeat_check.py <旁白.wav> <逐字稿.txt>`，重複唸 0 處才能混音；交付前對成片音軌再跑一次。字卡停頓段內旁白必須完全靜音。數字不同的項目逐項核對，畫面、旁白、字幕三者一致。
  實例（2026-12-17《暖暖包不用搓》）：4 處字卡停頓漏進前後段的尾巴，同一句唸兩次；1 處「三到五分鐘」唸成「五到十分鐘」。當時只核對逐字稿文字，上架後才被使用者發現。
  - 「疑似滿刻度雜訊（請聽）」代表標記已被改過音量或取樣率，工具無法精準切，所以只列出；這個後備判斷也可能漏抓，因此**一定要從原始配音檔做第二道**，不能只檢查成片。
  - 工具回報 0 處不等於沒有雜音：交片前把**每段配音的接縫前後 1 秒**看一次音量或波形，再請使用者聽。
  - 已經成片才發現時：只換音軌、畫面用 `-c:v copy`，不必重算畫面；換完確認格數與長度不變。
  - 實例（2026-12-15《Muse 可以放心用嗎？》）：6 段配音結尾各一處（1:09.1、2:19.5、3:21.0、4:17.6、5:13.9、5:43.2）。舊版工具要求爆音前有 0.2 秒安靜，這次緊貼人聲，所以回報 0 處而漏掉，使用者聽出。
- **聲線一致性檢核（必做，2.17.0）**：配音合成總軌後、成片輸出前執行
  `python scripts/build/voice_consistency_check.py <旁白總軌.wav> --timing <timing.json> --offset <片頭秒數> --joints <各段接縫秒數> --report 聲線檢核.md`
  （或用 `--srt` 以字幕行當作句子）。工具逐句算音高（F0）、亮度（頻譜重心）、音色（MFCC 1–7）的穩健 z 分數，偏離分數超過 2.5 標記為「偏離」，並把偏離句和**不同次產生的接縫**前後句列成「人工聆聽清單」。
  **它是篩選工具，不是判決**：2026-10-30《免費 AI 大洗牌》使用者聽出 2:40、4:18、6:24 三處聲線不一致（一次產生較長時後半段聲線飄掉），工具在同一版都沒有標出。所以流程固定為：工具篩選 → 修掉偏離句 → 把聆聽清單交給使用者實際聽 → 使用者聽到不一致的幕**整幕重新產生**（不要只換一句，新舊接在同一幕裡反而更明顯）→ 重跑檢核 → 直到使用者確認一致。
  減少不一致：每次請求以兩幕、約 90 秒內為原則，太長的幕單獨產生；同一支影片盡量同一天產生完；重做的幕排在每日額度內優先處理。
- **生成後一定要用語音辨識核對內容（2026-10-22《地球離太陽最近，為什麼是冬天？》）**：API 一次產生 S05-S06 得到 173.8 秒，比文字應有長度多 70 秒；用離線語音辨識（sherpa-onnx＋SenseVoice）逐段轉寫，發現開頭 74 秒是模型自己編的、與腳本無關的研習口白，74 秒之後才完全照稿。判斷方法：實際長度比「字數 ÷ 每分鐘 250 字」多出 30% 以上，或停頓數遠多於句數，就先轉寫核對；只裁掉離稿段，不整段重生成（重生成可能換語氣）。
- **使用者不在電腦前時**：AI Studio 網頁版的「Download」會跳出 Chrome「另存新檔」視窗，AI 無法代按，下載會卡住。改用 `make_narration.bat`（Gemini API，使用者電腦已有 GEMINI_API_KEY）：把旁白資料.json 放進專案的 `製作中/配音/旁白產生器/`，從檔案總管雙擊（電腦操作只能點按），三組約 1 分鐘完成；輸出長度寫進 log，AI 從雲端讀檔核對。
- 免費額度每天 10 次、每分鐘 3 次（API）；403／429 代表額度用完，隔天重跑會從缺的幕接續。`make_narration.py` 已內建 21 秒間隔與接續。
- **逐句配音（2.34.0）**：需要「一句一檔」放到指定秒數時（自寫合成程式、HyperFrames、計時賽、旁白要對準畫面事件），用 `scripts/build/gemini_tts.py --lines 旁白逐句.json --out 配音/逐句`（`{"lines": [["v01", "第一句。"], …], "terms": "術語"}`）。同一組（400 字內）一次產生保持聲線一致，再用 whisper.cpp 對齊切句、`tidy()` 去換氣與擦聲，並在 `report.json` 列出對齊率與沒念到的句子（有缺句就刪 `raw_*.wav` 重產生）。模型、聲音與 Style 與本節相同（`style(terms)` 只換術語行），同樣需要 GEMINI_API_KEY 與每日額度。兩幕一檔仍用 `make_narration.py`。

## 二、片頭（固定）

| 項目 | 檔案（repo） |
|---|---|
| 片頭影片 4 秒 | `assets/brand-approved/v1/blackbear-science/intro/blackbear_intro_4s.mp4` |
| 片頭音訊 4 秒 | `assets/brand-approved/v1/blackbear-science/intro/intro_audio_final_M1_chalk_4s.wav` |

- 兩個頻道都用黑熊老師片頭（2026-10-06 使用者：AI Watch「片頭還是用黑熊的 logo 來做」，並選用原有黑熊老師片頭）。
- build.py 的 `intro`／`intro_audio` 以工作區根目錄解析：先把兩個檔案複製到工作區 `04_品牌資產/黑熊老師_共用/`，YAML 填相對路徑；或直接填 repo 內的絕對路徑。

## 三、背景音樂（固定）

- 一律用**原創合成配樂**，不用 Pixabay 曲當 BGM（2026-10-02 事件：EP1 用 M1、M2 被第三方 Content ID 聲明）。
- 章節鋪底：`原創_章節鋪底_lofi.wav`（84 BPM lo-fi，約 12 分鐘，不循環）。由 `assets/brand-approved/v1/blackbear-science/music/make_music.py` 產生：`python make_music.py 720`。
- YAML：`bgm: 04_品牌資產/黑熊老師_共用/原創_章節鋪底_lofi.wav`、`bgm_lufs: -33`、`sfx: false`。
- 授權紀錄：`assets/brand-approved/v1/blackbear-science/music/license-record.md`。片頭音訊內含 M1（Pixabay，查證時未登記 Content ID），只在片頭 4 秒使用。

## 四、右下角頻道識別（自然教室、AI Watch 立體玩具故事風＝小熊掌；AI Watch 其他風格＝講課角色）

**AI 觀測站的立體玩具故事風（AW-4，2026-12-17 使用者指定）**：右下角和自然教室一樣**只放小熊掌**，不疊黑熊老師講課角色。版位與素材同下，共用素材在 `assets/common/paw/`。首例：《不用滑鼠，用說的操控電腦？》。

**黑熊老師的自然教室（2026-11-24 使用者指定，優先於本節以下舊規則）**：影片右下角**只放小熊掌**，不再疊黑熊老師講課角色、也不另疊浮水印。

- 素材：核定熊掌 `assets/brand-approved/v1/blackbear-science/paw_approved.png`（深藍圓底白色五趾熊掌，1254×1254 透明 PNG）。不得重畫或換色。
- 版位（以 1920×1080 計）：寬高約 104 px、右邊距 28 px、下邊距 24 px、不透明度約 0.92；正片全程顯示，片頭與片尾不疊。其他字卡、對話框、標註避開右下角 x≥1760、y≥940。
- 程式合成（Remotion／HyperFrames 直接在畫面元件裡放同一張圖亦可）：
  `ffmpeg -i 正片.mp4 -i paw_approved.png -filter_complex "[1]scale=104:104,format=rgba,colorchannelmixer=aa=0.92[p];[0][p]overlay=W-w-28:H-h-24" -c:a copy 正片_熊掌.mp4`
- 首例：《尼莫點》Stage D 先導片（2026-11-24）。
- 待辦：`scripts/build/build_video.bat` 尚未依頻道分流，仍會執行 `bear_presenter.py`；自然教室影片改用 bat 時，先跳過講課角色步驟，再用上面的指令疊熊掌。

**AI 觀測站 AW-1～AW-3（沿用）**：

- 每支影片疊加核定黑熊老師講課角色；一般影片沿用**右下角**，進階動畫講解可改用2026-10-15確認的**左側放大講者／右側動畫**配置（見 [ui-narration-animation.md](ui-narration-animation.md)），依配音音量對嘴、眨眼、呼吸；舊管線每幕開頭2.5秒做手勢；進階動畫依實際旁白事件與目標安排指向、解說及回應，不用固定開場手勢取代語意同步。片頭、片尾不出現。
- 角色來源：`assets/brand-approved/v1/blackbear-science/character/`（分層 SVG＋`character.js` 手動時鐘 API；造型依使用者的《黑熊老師角色表情與姿勢圖鑑》）。不得自行重畫或換造型。
- 程式：`scripts/build/bear_presenter.py <專案> --character <character 資料夾>`；預設高度 330 px、15 fps、右下距邊 20 px。需要 `pip install playwright` 與 `python -m playwright install chromium`。
- 圖卡右下角原本保留給浮水印；有黑熊老師時不再疊浮水印（AI Watch 用透明 PNG）。

## 五、片尾（依頻道）

- AI Watch：已核定四種主題片尾（trends／tools／coding／opensource），依主題選一支。
- 自然教室：`assets/brand-approved/v1/blackbear-science/outro.mp4`。
- `scripts/build/append_outro.py <專案> <outro.mp4>` 後製接入（build.py 沒有 outro 欄位）。

## 六、一鍵產生（Windows）

把 `scripts/build/build_video.bat` 複製到影片專案資料夾，雙擊即可：

1. 自動找技能資料夾（`%USERPROFILE%\multichannel-video-workflow` → `%USERPROFILE%\.claude\skills\multichannel-video-workflow`，或先 `set REPO=…`）
2. 自動安裝 numpy、soundfile、pyyaml、pillow、playwright；檢查 ffmpeg
3. build.py（有 `GEMINI_API_KEY` 用 Gemini，沒有用 Zhiwei）→ bear_presenter.py → append_outro.py（自然教室依第四節改疊小熊掌，bat 尚未分流）
4. 全程寫入專案資料夾的 `產生紀錄.log`（雲端的 Claude 可以直接讀進度）；出錯時視窗印出紀錄並暫停

踩坑紀錄（2026-10-06）：
- .bat 必須是 **CRLF** 換行（`.gitattributes` 已設定）；LF 換行的 .bat 在 cmd 會整段失效、看起來像沒有執行。
- `setx GEMINI_API_KEY` 只對之後新開的視窗有效；設定後請關掉舊視窗，從檔案總管雙擊 .bat。
- 金鑰不要截圖或貼進對話；不小心外流就到 AI Studio 刪除重建。
- 新電腦第一次執行會缺 numpy 等套件（ModuleNotFoundError）→ .bat 已自動 pip install。
- 學校桌機與家裡筆電的 Google 雲端硬碟代號不同（D: ／ G:），專案資料夾內容相同；YAML 一律用相對路徑。

## 七、畫面規格.yaml 範本（video 區）

```yaml
video:
  name: 影片檔名
  voice: Achird
  model: gemini-3.8-flash-tts
  scenes_per_request: 2
  style: >-
    （貼上第一節 Style，最後一行換成本片術語）
  intro: 04_品牌資產/黑熊老師_共用/黑熊老師片頭_4s.mp4
  intro_len: 4.0
  intro_audio: 04_品牌資產/黑熊老師_共用/片頭音訊_定案_M1＋粉筆_4秒.wav
  watermark: 04_品牌資產/AIWatch_無品牌暫代/watermark_transparent_1920x1080.png   # 有黑熊老師講課時用透明 PNG
  bgm: 04_品牌資產/黑熊老師_共用/原創_章節鋪底_lofi.wav
  bgm_lufs: -33
  sfx: false
```


## 八、進階動畫與片頭變體（2.5.0）

依 [advanced-animation.md](advanced-animation.md) 選材質與模組。預設仍為核定4秒黑熊片頭；新增繪本、紙藝、木作、科技桌版本為設計提案，未選定前不替換。核定Logo、角色造型、Achird固定Style與原創音樂不因材質切換而改變。長片插段不內嵌片頭片尾，主持由主片疊一次。新配置與轉接器待實作，不等於既有build.py已支援。

## 九、字幕軌與字幕安全區（2.10.0 定案；2.13.0 改為不燒錄）

細節見 [subtitle-style.md](subtitle-style.md)。**2.13.0（2026-10-21）使用者改定：所有影片一律不燒錄字幕，只輸出獨立字幕軌（SRT）。**下表的樣式數值只在使用者特別要求燒錄版時使用。

| 項目 | 固定值 |
|---|---|
| 行數 | 一次只出現一行；橫式每行 ≤ 17 字，Shorts ≤ 12 字 |
| 樣式 | 白字＋黑框（外框 4.5 px、淡陰影 1.5 px），不加底色；微軟正黑體粗體 58 級（Shorts 72 級） |
| 位置 | 水平置中，離下緣 96 px（Shorts 在畫面高度約 65%） |
| 時間 | 換行點對齊旁白停頓（`scripts/build/subs_oneline.py`），每行至少 0.7 秒 |
| 安全區 | 製作畫面時 y 880–1000 不放重要內容；`build.py` 預設 `subtitle_safe: true` 自動把圖卡與動畫縮到 y 880 以上 |
| 交付 | 成片（不含字幕）＋`字幕_zh-TW_單行.srt`；上傳 YouTube 時另外上傳 SRT |

`build_video.bat` 最後一步只產生單行 SRT／ASS，不再燒錄；需要燒錄版時手動加 `subs_oneline.py --burn`。
