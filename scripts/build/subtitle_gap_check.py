#!/usr/bin/env python3
"""Report subtitle gaps longer than 3 seconds. Stdlib only.

A gap is the silence between one cue's end and the next cue's start.
Gaps during narration need a written explanation (intentional hold or a missed cue).
This script does not decide which explanation is acceptable and does not edit the SRT.
"""
import argparse, re, sys
from pathlib import Path

TIME = re.compile(r'(\d+):(\d+):(\d+)[,.](\d+)')

def to_seconds(h, m, s, ms):
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000.0

def parse_cues(text):
    cues = []
    blocks = re.split(r'\n\s*\n', text.replace('\r\n', '\n').strip())
    for block in blocks:
        lines = [ln for ln in block.split('\n') if ln.strip()]
        if len(lines) < 2:
            continue
        stamp = lines[1] if '-->' in lines[1] else lines[0]
        if '-->' not in stamp:
            continue
        left, right = stamp.split('-->', 1)
        a, b = TIME.search(left), TIME.search(right)
        if not a or not b:
            continue
        cues.append((to_seconds(*a.groups()), to_seconds(*b.groups())))
    return cues

def gaps_over(text, limit=3.0):
    cues = parse_cues(text)
    found = []
    for (start, end), (nxt, _) in zip(cues, cues[1:]):
        gap = nxt - end
        if gap > limit:
            found.append({'from_sec': round(end, 3), 'to_sec': round(nxt, 3), 'gap_sec': round(gap, 3)})
    return found

def main():
    ap = argparse.ArgumentParser(description='列出旁白字幕空白超過門檻的區間')
    ap.add_argument('srt')
    ap.add_argument('--limit', type=float, default=3.0)
    args = ap.parse_args()
    text = Path(args.srt).read_text(encoding='utf-8-sig')
    found = gaps_over(text, args.limit)
    if not found:
        print(f'PASS: 沒有超過 {args.limit} 秒的字幕空白')
        return 0
    print(f'WARNING: {len(found)} 處字幕空白超過 {args.limit} 秒。旁白時段內的空白要在復盤或字幕備註說明是刻意留白還是漏字幕。')
    for row in found:
        print(f"- {row['from_sec']}s → {row['to_sec']}s（{row['gap_sec']} 秒）")
    return 0

if __name__ == '__main__':
    sys.exit(main())
