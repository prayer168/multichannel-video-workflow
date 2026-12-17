"""逐字時間：python cue.py 逐字稿.txt asr.json cue.json   （asr.json 由 ../build/narration_repeat_check.py --asr-out 產生）"""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'build')); import subs_phrase as S
txt = open(sys.argv[1], encoding='utf-8-sig').read(); at = S.times(txt, json.load(open(sys.argv[2]))); s = ''; t = []; n = 0
for c in re.findall(r'[\u4e00-\u9fffA-Za-z0-9]', txt):
    h = bool(S.han(c)); s += c; t.append(round(at(n) if h else (t[-1] + .05 if t else 0), 3)); n += h
json.dump({'s': s, 't': t}, open(sys.argv[3], 'w'), ensure_ascii=False); print(len(s), '字', t[0], '→', t[-1])
