# Studio 操作與復原

## 頻道與初次使用

1. 使用可用瀏覽器進入 `https://studio.youtube.com/`。依工具實際快照定位控制項，不硬編座標或沿用失效的選取器。登入、雙重驗證、驗證碼交由使用者完成；不要要求密碼出現在聊天中。
2. 檢查頭像選單與頻道頁／Studio URL，記錄實際頻道名稱、handle（可取得時）及 `UC…` ID。名稱相近或有多個品牌帳戶時，以 ID 對照。首次目標不明先詢問；已核定對照存到專案或使用者指定的設定位置。
3. 不編造兩個品牌的實際 ID；現有製作流程中的 `blackbear-science`／`ai-watch` 只是內部代號。未核實前不得發布。
4. 檢查專案 state 與頻道內容清單，確認先前是否已上傳／發布。第一次建立連線不代表已有待發布專案。

## 每支上傳

- 點建立／上傳影片，用工具支援的檔案選取介面選本支正式檔。取得 ID／影片連結後立即存 state。
- 填各自標題、說明欄、Tags，對照原始文案；不可將 Hashtag 全當成 Tags。依交付補影片語言、字幕、自訂縮圖、明確指定的播放清單，以及有依據的兒童／合成揭露設定。
- 中文與英文字幕各用自己的字幕檔；字幕不可憑檔案存在就聲稱已發佈。檢查字幕軌是否實際儲存。流程必須在上傳後才可補時，先記待補，再完成字幕頁。
- 等待上傳完成及可播放處理狀態、檢查頁結果。明確封鎖、失敗或需決策的著作權聲明只阻擋該支；不要擅自提出爭議或接受會改變權利／營利的選項。其他可獨立處理的影片仍可準備；主片未取得可用網址時不要發布帶未解占位符的 Shorts。
- 主影片選「公開」並在上架當天發布。三支 Shorts 同次上傳，選「排程」，依 Shorts 01、02、03 順序填入 D+1、D+2、D+3 的 20:00，時區為 Asia/Taipei（UTC+08:00）。D 為本批次首次開始上架的台灣日期；續作沿用既有 batch_upload_date。使用者另有指定時以指定時程為準。
- 儲存排程前逐支核對日期、時間、時區與影片順序。平台顯示其他時區時先換算至相同時間點。若原定排程已過，先回報受影響影片及原時程，詢問新的時間，再儲存該支；可繼續其他尚未過期的項目。
- 點發布或儲存排程前寫 `publish_pending`。點後查看成功對話、內容清單或詳情，核對 ID、標題、可見度。主影片可用時再打開觀看頁確認可播放。Shorts 須核對排程日期及台灣時間 20:00，記為 `scheduled`；排程尚未到期時可見度通常為私人，報告以已排程呈現。
- Shorts 上傳後、完成本次工作前到內容詳情設定「相關影片」，選同頻道已公開主片並儲存；無功能就記 `unavailable` 及原因。 然後重新開啟每支詳情，比對「相關影片」及說明欄內的實際主片網址；任何缺漏或錯誤都補正、儲存並再次確認，逐支記錄結果。Shorts 超過一分鐘且有有效 Content ID 聲明時，依官方說明可能全球封鎖，不宣稱可正常觀看。
- 截至查閱日期，官方說明已支援在電腦 Studio 的「內容 → Shorts → 詳情 → 縮圖 → 上傳檔案」新增自訂縮圖，需要帳戶驗證，建議 9:16。有交付縮圖就嘗試此功能並核實儲存；實際帳戶尚無此介面時記限制。不要為了自訂封面擅自修改影片或要求安裝手機模擬器。

## 大檔案分段上傳（2026-12-09 實測）

Claude in Chrome 的 `file_upload` 單次上限約 3.8 MB；Chrome 在電腦操作權限只能「看」，不能代為操作原生選檔視窗。使用者在選檔視窗選的檔案也可能沒有進到 Claude 的分頁。影片超過上限時：

1. 在工作區用 `split -b 3600000 -d -a 3` 把正式檔切塊，先記錄原檔 SHA-256。
2. 在頁面用 JavaScript 建一個暫時的 `<input type=file id=__claude_chunk>`，監聽 change 把每塊存進 `window.__chunks`；用 `file_upload` 逐塊送進去（每次一塊）。
3. 在頁面把各塊依檔名排序組成 `Blob`，以 `crypto.subtle.digest('SHA-256')` 比對原檔指紋，一致才包成 `File`（保留原檔名、`video/mp4`）。
4. 用 `DataTransfer` 把檔案放進 Studio 上傳對話框的 `input[type=file]`，觸發 `change`，等出現影片連結後立刻存 state。

頁面重新整理或換頁後暫存會消失，要重送。這個方法同樣適用 Facebook Reels（origin 用 `https://www.facebook.com`）。縮圖、字幕檔小於上限，直接 `file_upload` 到對應的隱藏 input 即可（字幕在「上傳檔案」選項按下後會出現 `captions-file-loader`，不要按「繼續」以免開出原生選檔視窗）。

**元素參照要用剛查到的**：用 `find`／`read_page` 取得 ref 後，點擊一律用剛回傳的 ref，不要憑記憶或推算 ref 編號；用錯 ref 會點到別的控制項（例如取消「允許自動新增章節／地點」或預覽靜音），點錯後要回查並還原。

### 補充（2026-12-17 實測）

- 分頁放著幾分鐘會休眠：畫面變 0×0、操作沒反應。開一個新分頁重新進入即可，已儲存的草稿仍在；進行中的分段上傳要重來。
- 檔案太大（數百 MB）改由使用者選檔時，先把**完整路徑**給他：在「開啟」視窗的檔名欄貼上路徑按 Enter 就好。沒有實際看到檔案被選取，不可以說「已選好」。使用者回「上傳了」之後，標題、說明、縮圖、字幕與公開設定由代理補完。
- Shorts 設定好排程後，重新開啟詳情頁核對：瀏覽權限「已排定」、相關影片是主片、說明欄是主片完整網址。

## 狀態與避免重複

`youtube-publish-state.json` 至少包含批次 ID、channel ID、batch_upload_date（台灣日期）、更新時間與每支以下欄位：

```json
{
  "id": "short-1",
  "source_path": "absolute path",
  "sha256": "local file fingerprint",
  "video_id": null,
  "url": null,
  "stage": "prepared",
  "visibility_verified": null,
  "publish_at": null,
  "timezone": "Asia/Taipei",
  "last_checked_at": null,
  "subtitles": "pending",
  "thumbnail": "pending",
  "related_video": "pending",
  "pinned_comment": {"status": "pending", "text": null},
  "error": null
}
```

publish_at 記錄含時區的 ISO 8601 時間，例如 D+1 的 20:00 記成該日期的 `T20:00:00+08:00`。主影片立即公開時可為 null。

stage：`prepared`、`uploading`、`uploaded`、`publish_pending`、`published`、`scheduled`、`blocked`、`uncertain`。配件狀態獨立，可為 `pending`、`done`、`not_requested`、`unavailable`、`failed`。每次更新使用暫存檔加原子替換，保留既有 video ID；不要覆蓋同批次其他項目。寫入失敗就停止新的發布，先修復追蹤記錄。

對照鍵為 channel ID + manifest item ID + 成片 SHA-256。相同檔案在同頻道已有 ID 時先核實，不因改名重傳。相同 item ID 但檔案指紋改變時不得沿用舊片狀態，要釐清是否是新版及是否真的要另上傳。

重新開始時：有 video ID 就先開該片 Studio 詳情。已公開只補未完成項；已排程先核對原時間，沿用同一 video ID，避免把它當作一般私人草稿重傳或立即公開；其餘私人／草稿則續填同一筆。上傳後尚無 ID 且連線中斷，先以來源檔名、標題、時間、片長找回；無法排除已上傳時回報 `uncertain`，不自動另傳。清楚未開始上傳的暫時性 UI 錯誤最多重試兩次，之後停止該項並回報。

結果報告列出每支 URL、實際可見度、字幕、縮圖、Shorts 相關影片、排程日期與台灣時間及未完成原因。主片網址建立後可回填同專案上架文案中的長片連結占位符；依 SKILL.md 的既定範圍與 Facebook 流程發布宣傳，其他平台須有使用者授權。

## 現行規則的官方依據

查閱日期：2026-11-04。平台功能變動或介面與記錄不一致時重查官方說明。

- [上傳影片](https://support.google.com/youtube/answer/57407?hl=zh-Hant)
- [3 分鐘 Shorts 分類及 Content ID 限制](https://support.google.com/youtube/answer/15424877?hl=zh-Hant)
- [Shorts 相關影片：需要進階功能，目標必須公開或不公開](https://support.google.com/youtube/answer/14075157?hl=zh-Hant)
- [判定兒童專屬內容](https://support.google.com/youtube/answer/9528076?hl=zh-Hant)
- [揭露變造或合成內容](https://support.google.com/youtube/answer/14328491?hl=zh-Hant)
- [影片縮圖與 Shorts 封面](https://support.google.com/youtube/answer/72431?hl=zh-Hant)

若未來改用 Data API，要另行具備 OAuth 與相應權限，核實 API 專案的上傳／公開限制及各功能支援；不能只拿 API key 上傳，也不能假設 API 可設定 Shorts 相關影片。現行技能不儲存任何密碼或 token。
