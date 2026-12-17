# Concept strategy and evaluation

## Hook procedure
Summarize the video's confirmed promise in one sentence; state the audience's unanswered question. Distinguish proof (video/transcript/source) from conjecture. Identify one of: wow, why, experiment, result, contrast, problem-solution, verification, tutorial.

## Candidate separation
- A（方案 1｜極端左右對比型）：斜切或中線二分＋箭頭，對照基準／舊法／平地（具體實測值）vs 極端條件／高山／AI 成品（留懸念如 `??°C` 或驚豔成品），搭配冷暖或明暗強反差與 4–6 字亮黃主標。
- B（方案 2｜反直覺實測特寫型）：壓暗虛化背景＋前景單一主角佔 50%–60%（科普放實拍物件＋儀器螢幕 `??°C`；AI 教學放放大後的真實成品＋工具 Logo，禁用泛濫發光機器人與全螢幕密字截圖），配左上角地點／工具標籤與左下角 2 行撞色大字。
- C（方案 3｜主持人情緒＋破除迷思型）：左半部主持人真實高張力表情（驚訝／疑惑，視線引導看向物件或右側文字），右半部深色漸層留白配 2 行超大粗字（白字破迷思＋亮黃字拋懸念）。
Change framing, focal element, and implied question between A/B/C. Keep bottom-right clear for YouTube duration badge, text within 4–8 Traditional Chinese characters, and legible at ~200px mobile width.

## Four high-CTR science thumbnail archetypes (v2.53.0, for `blackbear-science`)
When designing A/B/C concepts for natural science videos, select at least 2 distinct archetypes from the 4 proven high-CTR visual patterns below:
- **T1 零字／少字視覺對比隱喻**：用單一強烈視覺並置直接製造認知衝突（例：月球腳印對比地球南極圖釘；或熱暖暖包對比結冰溫度計），文字 0–4 字。
- **T2 地圖／場域異常圈選**：以深色衛星地形圖或實景場域為底，用高對比色塊與清晰箭頭圈出異常區域＋精短好奇主標，讓觀眾想問「為什麼只有這裡不一樣？」。
- **T3 科學剖面直視圖**：直接把山體、建築、暖暖包或人體切開成剖面，用雙向比例尺或發光構造直指內部機制；若為概念合成／AI 繪製，於角落低調誠實標註「示意插圖」。
- **T4 極端數值／實測雙邊對決**：左右二分畫面對照兩個極端數值或實驗結果（例：用力搓 38°C vs 輕輕搖 56°C、天價 vs 免費），數字必須來自本片已查證來源或真實實測。

**Title–Thumbnail Complementarity & Tone Guardrail**:
- 縮圖文字**不可照抄標題同一句話**；標題負責說出主題問題，縮圖負責給出「視覺證據＋未解懸念」。
- 守住黑熊老師不恐嚇原則：不用「這太可怕了」「會害死你」等聳動恐嚇字眼，改以「好奇／反直覺／實測對比」語氣呈現。

## Score rubric (editorial, 100 points)
| Criterion | Maximum | Measurement |
|---|---:|---|
| One-glance subject recognition | 20 | Recognizable at ~160x90 thumbnail |
| Curiosity without deception | 20 | Clear unresolved question, no false promise |
| Mobile readability | 15 | Clear silhouette, contrast, typography |
| Thumbnail/title complementarity | 15 | Different contributions to same viewing promise |
| Truthfulness / factual match | 15 | Verifiable in source video, no unsupported numbers |
| Channel brand fit | 15 | Matches audience and consistent channel styling |

Scoring is preliminary prior to rendering, then re-score with actual pixels. No model can reliably infer CTR from these values. If factual fit is < 12/15 or there are unlicensed elements, block release pending review.

## Hook copy examples (not factual claims)
Science: 「一滴就爆？」, 「怎麼做到？」, 「真的會開？」.
AI Watch: 「AI 自己做？」, 「成功了？」, 「差在哪？」.
Numbers such as 「省下2小時」 require documented measurements.

## Experimental evaluation
Prefer YouTube Studio's supported A/B testing for eligible long-form videos, measure watch-time-based winner. Also inspect CTR by traffic source, impressions, audience retention, and subscriptions; testing results may be inconclusive. Avoid claiming causality from a simple before/after swap.
