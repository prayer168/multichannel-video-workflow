# 跨頻道驗證
每次選題、前製、改片、交接與上架自動查閱相鄰 verify-content 的 SKILL.md 和 references/video.md。從專案真實證據建立 plan.json，不讓使用者抄資料。使用 python scripts/verify_video.py plan.json verification/run1，成片加 --media 實際檔，複查加 --previous verification/run1。科普專案每次加 --science-project 已初始化的專案路徑。每輪新目錄，保留 evidence、screenshots 和 _backup。找不到技能或素材時標記 UNTESTED，仍繼續原流程可獨立完成的部分。
- G1 選題檢查前提與時效。G2 原始來源、反證、素材權利。G3 逐句對數據與因果。G4 逐鏡圖像、物種、比例。自然教室依序對應 A、A、B、C1/C2/C2.5，交接前核對四關，原 C2.5 逐鏡事實及具名授權簽核、C3 封裝仍必須通過。定稿更改用 revise 重簽。
- G5 動畫按模型取樣量測，依需要調用 physics-interactive-audit、svg-physics-sim-tester、physics_checks.mjs，記錄限制。G6 比對原音、逐字稿、畫面字幕及時間碼，ASR 只輔助。G7 每個實際輸出跑 tech_qc.py 和原 6+1 審片，逐段核對。G8 分開核對各 Shorts、Reels、封面、標題、說明、留言、社群文案是否遺漏前提。連結每份證據與原主張 ID。D 對 G5–7，E 需要八關、實片及當日重驗，另核對簽核版本與實際發布檔雜湊。
- AI Watch 用 Standard 加實測，比較片用 Deep。官方版本、台灣可用性、方案、授權、平台、量測條件、敏感資料與真實介面逐項取證。錄製與發布前重查。黑熊用 Deep 加適用的 Interactive，檢查生物、地科、天文、物理、時間尺度、安全、教學簡化與迷思。混合題材疊加。其他頻道按訪談引述、歷史年代、創作標示、示範可重現性選擇。委託範圍及固定設定優先。
- QC 警示保留原始結果，抽看前後影格、聽原音。深色品牌片頭不可自動刪。以同一成片雜湊、同一警示及具名證據記錄人工覆核。技術通過不代表事實通過。先看 finished-video-quality-review.md 的紅黃綠燈。無明確授權不改，綠燈有授權先備份再修，黃燈先出小樣，紅燈只提案逐項等拍板。HOLD 不能當作發布許可，未完成的關卡依階段補查。

複核後在 plan.json 的 qc_reviews 以 issues.json 中的 review_key 為鍵，填 reviewer、evidence、confirmed_defect（布林值），只允許實審者確認，原 technical report 不覆寫。
