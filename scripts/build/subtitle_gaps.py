"""找出旁白時段內過長的字幕空白。規則見 references/subtitle-style.md。"""


def subtitle_gaps(cues, limit=3.0):
    """回傳超過 limit 秒的空白。(空白開始秒, 結束秒, 長度秒)。

    cues 每筆是 (開始秒, 結束秒, 文字)。空白算在第一句開始到最後一句結束之間，
    也就是已有字幕的旁白時段；片頭片尾沒有字幕句時不在這裡計。
    """
    rows = []
    for cue in cues:
        rows.append((float(cue[0]), float(cue[1])))
    rows.sort()
    gaps = []
    for (start_a, end_a), (start_b, end_b) in zip(rows, rows[1:]):
        gap = start_b - end_a
        if gap > limit:
            gaps.append((end_a, start_b, gap))
    return gaps
