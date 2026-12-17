#!/usr/bin/env python3
"""照詞語與標點斷行的單行字幕（2.57.0）。詞、書名號／引號、數字＋單位都不拆開。

產生：python subs_phrase.py make --text 逐字稿.txt --asr asr.json --out 字幕.srt [--maxl 17]
檢查：python subs_phrase.py check 字幕.srt [--maxl 17]      有切斷、重疊、過長就 exit 1

逐字稿.txt：有標點的最終配音稿（一段一行）。
asr.json：narration_repeat_check.py 產生的語音辨識逐字時間 [[起, 迄, 文字, [[字, 秒], …]], …]
需要 jieba、pypinyin、opencc-python-reimplemented。"""
import argparse, difflib, json, re, sys
import warnings; warnings.filterwarnings('ignore', category=SyntaxWarning)
import jieba, opencc
jieba.setLogLevel(60); CV = opencc.OpenCC('t2s')
WORDS = '暖暖包 鐵粉 活性碳 蛭石 夾鏈袋 合歡山 武嶺 透氣膜 透氣孔 黑熊老師 大迷思 科學家 小心機 氧分壓 熱平衡 產熱 散熱 微孔 越來越 一點點 好幾個月 起床上班 傳家 隔天 瓦斯臭味'.split()
for w in WORDS: jieba.add_word(CV.convert(w), 10 ** 6)
HARD = '。！？；：—…'; SOFT = '，、'; OPEN = '「『（《'; CLOSE = '」』）》'
NOSTART = set('的了嗎吧呢啊喔囉地得著過們裡上下中後時來去就也都才')      # 不放在行首
NOEND = set('和與及或在從把被讓給對比向往用第每這那一不很更最越是像')     # 不放在行尾
UNIT = re.compile(r'^(公尺|百帕|度|分鐘|小時|秒|個|顆|座|包|成|倍|月|年|天|步|站|關|種|支|條|層|口|之一|多)')
NUM = re.compile(r'[零一二兩三四五六七八九十百千萬幾點\d.]+多?$')
wl = lambda s: sum(.55 if c.isascii() else 1 for c in s)


def seg(c, hmm=True):
    """jieba 字典是簡體：逐字轉簡體斷詞，再切回原文"""
    i = 0
    for w in jieba.cut(''.join(CV.convert(x)[0] for x in c), HMM=hmm): yield c[i:i + len(w)]; i += len(w)


bare = lambda s: s.strip(HARD + SOFT + ' ')
han = lambda s: re.findall(r'[\u4e00-\u9fff]', s)


def toks(c):
    """詞，並把「數字＋單位」與短引號黏成一塊"""
    out = []
    for w in seg(c):
        if out and (re.fullmatch(r'[\d.]+', w) or (NUM.search(out[-1]) and (UNIT.match(w) or NUM.fullmatch(w))) or out[-1][-1] in OPEN or w[0] in CLOSE): out[-1] += w
        else: out.append(w)
    r = []; i = 0
    while i < len(out):                               # 引號內 ≤13 字整塊不拆；較長的引文照一般規則斷
        if any(x in OPEN for x in out[i]) and not any(x in CLOSE for x in out[i]):
            j = next((j for j in range(i, len(out)) if any(x in CLOSE for x in out[j])), None)
            if j is not None and wl(re.sub('[「」『』]', '', ''.join(out[i:j + 1]))) <= 13: r.append(''.join(out[i:j + 1])); i = j + 1; continue
        r.append(out[i]); i += 1
    return r


def badness(left, right):
    """在 left｜right 之間換行的代價：標點最便宜，黏著的字最貴"""
    if right[0] in SOFT + HARD + CLOSE: return 99
    if left[-1] in '，：；': return 0
    if left[-1] == '、': return 4
    s = 14
    if right[0] in NOSTART: s += 9
    if left[-1] in NOEND: s += 8
    if NUM.search(left): s += 5
    if left[-1] == '的': s += 1
    if right[0] in '和與並而在從讓把就是被比會用連「': s -= 3
    return s


def split(c, maxl):
    """整句一起找代價最低的換行：先在標點，其次詞與詞之間，每行約 8–17 字"""
    T = toks(c); n = len(T); best = {0: (0, None)}
    for j in range(1, n + 1):
        for i in range(j):
            x = ''.join(T[i:j]); L = wl(bare(x))
            if L > maxl and j - i > 1: continue
            sc = best[i][0] + ((L - 13) / 5) ** 2 + (12 if L < 4 else 5 if L < 6 else 0) + ((lambda z: z + (7 if z > 4 and '，' in x else 0))(badness(T[j - 1], T[j])) if j < n else 0)
            if j not in best or sc < best[j][0]: best[j] = (sc, i)
    cut = []; j = n
    while j: i = best[j][1]; cut.append(''.join(T[i:j])); j = i
    return cut[::-1]


def lines(text, maxl):
    r = []
    for para in filter(None, (p.strip() for p in text.split('\n'))):
        for sent in re.findall(r'[^。！？；：—…]+[。！？；：—…」』]*', para):
            for c in split(sent, maxl):
                if r and wl(bare(r[-1])) <= 3.5 and wl(bare(r[-1] + c)) <= maxl and r[-1][-1] not in '。？」': r[-1] += c
                else: r.append(c)
    return r


def clean(s):
    s = re.sub(r'[，、。；：—…]+$', '', s.strip()); s = re.sub(r'[，；。：—…]+', ' ', s)
    return re.sub(r'(?<=[^\x00-\x7f]) (?=$)', '', s).strip()


def times(text, asr):
    from pypinyin import lazy_pinyin
    cv = CV; N = lambda c: re.sub('^([zcs])h', r'\1', lazy_pinyin(cv.convert(c))[0]).replace('ng', 'n')
    A = [(c, t) for s in asr for c, t in s[3] if han(c)]; T = han(text)
    M = {}
    for o, i, j, k, l in difflib.SequenceMatcher(None, [N(c) for c in T], [N(c) for c, _ in A], autojunk=False).get_opcodes():
        if o in ('equal', 'replace'):
            for x in range(i, j): M[x] = A[min(k + x - i, l - 1)][1]
    ks = sorted(M); import bisect
    def at(x):
        if x in M: return M[x]
        p = bisect.bisect(ks, x); a = ks[max(0, p - 1)]; b = ks[min(p, len(ks) - 1)]
        return M[a] + .2 * (x - a) if a == b else M[a] + (M[b] - M[a]) * (x - a) / (b - a)
    return at


def make(a):
    txt = open(a.text, encoding='utf-8-sig').read(); asr = json.load(open(a.asr)); L = lines(txt, a.maxl); at = times(txt, asr)
    segs = [(s[0], s[1]) for s in asr]; n = 0; C = []
    for l in L:
        k = len(han(l)); s = at(n); e = at(n + k - 1) + .22; n += k
        if re.search(r'[A-Za-z0-9][^A-Za-z0-9]*$', l): e = max([e] + [y for x, y in segs if x - .2 <= s and e < y < e + 2.5][:1])   # 英文結尾沒有逐字時間，延到人聲停
        C.append([s - .05, e, clean(l)])
    for i, c in enumerate(C):                         # 句尾延到人聲停的地方，下一行緊接就相連
        nx = C[i + 1][0] if i + 1 < len(C) else 1e9
        c[1] = min(nx - .02, max(c[1] + .25, c[0] + .7)) if nx - c[1] > .05 else nx - .02
        if nx - c[1] < .45: c[1] = nx - .02
    f = lambda t: (lambda ms: f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}')(int(round(max(0, t) * 1000)))
    open(a.out, 'w', encoding='utf-8').write('\n\n'.join(f'{i}\n{f(s)} --> {f(e)}\n{t}' for i, (s, e, t) in enumerate(C, 1)) + '\n')
    print(len(C), '行 →', a.out); return check(a.out, a.maxl)


def check(p, maxl):
    B = [b.split('\n') for b in re.split(r'\n\s*\n', open(p, encoding='utf-8-sig').read().strip())]; bad = []
    sec = lambda x: sum(float(v) * k for v, k in zip(x.strip().replace(',', '.').split(':'), (3600, 60, 1)))
    R = [(*map(sec, b[1].split('-->')), ''.join(b[2:]), len(b) - 2) for b in B]
    for i, (s, e, t, n) in enumerate(R):
        if n > 1: bad.append((i + 1, '兩行', t))
        if wl(t) > maxl + 1: bad.append((i + 1, f'過長 {wl(t):.0f}', t))
        if e - s < .5: bad.append((i + 1, f'太短 {e - s:.2f}s', t))
        q = max(t.rfind(x) for x in OPEN)               # 短引語（≤9 字）不可跨行
        if q > max(t.rfind(x) for x in CLOSE):
            m = re.match('[^」』]*', ''.join(x[2] for x in R[i:i + 4])[q + 1:])
            if wl(m[0]) <= 9: bad.append((i + 1, '短引語被切開', t))
        if i + 1 < len(R):
            u = R[i + 1][2]
            if e > R[i + 1][0] + .001: bad.append((i + 1, '與下一行重疊', t))
            if t and u and han(t[-1]) and han(u[0]) and R[i + 1][0] - e < .3:
                x = 0; J = t.split(' ')[-1]; K = u.split(' ')[0]
                for w in seg(J + K, False):
                    if x < len(J) < x + len(w) and not (NUM.search(w[:len(J) - x]) and not UNIT.match(K)): bad.append((i + 1, f'詞被切開「{w}」', t + '｜' + u))
                    x += len(w)
                if u[0] in '的了嗎吧呢們': bad.append((i + 1, '虛詞落單在行首', t + '｜' + u))
    for b in bad: print('✗', *b)
    print('PASS 字幕斷行' if not bad else f'FAIL {len(bad)} 處'); return bool(bad)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='c', required=True)
    m = sp.add_parser('make'); m.add_argument('--text', required=True); m.add_argument('--asr', required=True); m.add_argument('--out', required=True); m.add_argument('--maxl', type=float, default=17)
    k = sp.add_parser('check'); k.add_argument('srt'); k.add_argument('--maxl', type=float, default=17)
    a = ap.parse_args(); sys.exit(make(a) if a.c == 'make' else check(a.srt, a.maxl))
