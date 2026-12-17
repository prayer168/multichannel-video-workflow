#!/usr/bin/env python3
"""旁白重複／漏唸／唸錯檢查（2.57.0）：整條旁白做語音辨識，再和最終配音稿逐字比讀音。

用法：python narration_repeat_check.py 旁白.wav 逐字稿.txt [--asr-out asr.json] [--model 模型資料夾]
結果：✗ 多唸（接段時漏進來的重複句、語音自己加的「哦、呢、哎、啊」）→ exit 1；△ 唸得不一樣（數字、關鍵字要逐項看，字幕以實際聲音為準）。
配音接段、插入字卡停頓、局部重錄之後一定要跑。混音前跑旁白，交付前再對成片音軌跑一次。

模型：sherpa-onnx paraformer 中文（pip install sherpa-onnx；模型從 k2-fsa/sherpa-onnx 的 GitHub releases「asr-models」下載）。
建議 sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17（有逐字時間，英文詞也聽得出來）；paraformer 的 2024-03-09 兩個版本沒有逐字時間，不能用（2.58.0）。
需要 soundfile、librosa、pypinyin、opencc-python-reimplemented。"""
import argparse, difflib, glob, json, os, re, sys
import numpy as np, soundfile as sf


def recognise(wav, model):
    import sherpa_onnx, librosa
    m = (glob.glob(model + '/model.int8.onnx') + glob.glob(model + '/model.onnx') + glob.glob(model + '/*/model.int8.onnx'))[0]
    tk = os.path.join(os.path.dirname(m), 'tokens.txt')
    r = sherpa_onnx.OfflineRecognizer.from_sense_voice(model=m, tokens=tk, num_threads=2, language='zh') if 'sense-voice' in m else sherpa_onnx.OfflineRecognizer.from_paraformer(paraformer=m, tokens=tk, num_threads=2)
    x, sr = sf.read(wav, dtype='float32', always_2d=True); x = librosa.resample(x.mean(1), orig_sr=sr, target_sr=16000); sr = 16000
    h = 160; e = np.array([np.abs(x[i:i + h]).max() for i in range(0, len(x), h)]) > .012
    seg = []; s = None; last = 0                      # 以 ≥0.35 秒靜音切段，最長 12 秒
    for i, v in enumerate(e):
        if v:
            if s is None: s = i
            elif i - last > 35 or (i - s > 1200 and i - last > 8): seg.append((s, last)); s = i
            last = i
    if s is not None: seg.append((s, last))
    out = []
    for a, b in seg:
        p = max(0, a - 10); st = r.create_stream(); st.accept_waveform(sr, x[p * h:(b + 12) * h]); r.decode_stream(st); R = st.result
        if R.text and not R.timestamps: raise SystemExit('這個模型沒有逐字時間，請改用 sense-voice 或有時間戳的 paraformer（見檔頭）')
        out.append([a / 100, b / 100, R.text, [[c.strip(), p / 100 + float(t)] for c, t in zip(R.tokens, R.timestamps)]])
    return out


def filler(said, want):
    """語音合成會自己加「哦、呢、哎、啊」；稿子同一處沒有就回傳多出來的字。"""
    w = list(want); out = ''
    for c in said:
        if c in w: w.remove(c)
        elif c in '哦喔噢呢哎唉欸诶啊呃嗯': out += c
    return out if len(said) > len(want) else ''


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('wav'); ap.add_argument('text'); ap.add_argument('--asr-out'); ap.add_argument('--asr-in'); ap.add_argument('--model', default='models/paraformer-zh')
    a = ap.parse_args(); asr = json.load(open(a.asr_in)) if a.asr_in else recognise(a.wav, a.model)
    if a.asr_out: json.dump(asr, open(a.asr_out, 'w'), ensure_ascii=False)
    from pypinyin import lazy_pinyin; import opencc
    cv = opencc.OpenCC('t2s'); hz = lambda s: re.findall(r'[\u4e00-\u9fff]', s)
    N = lambda c: re.sub('^([zcs])h', r'\1', lazy_pinyin(cv.convert(c))[0]).replace('ng', 'n')
    T = hz(open(a.text, encoding='utf-8-sig').read()); A = [(c, t) for s in asr for c, t in s[3] if hz(c)]
    P = [N(c) for c in T]; Q = [N(c) for c, _ in A]; rep = 0
    for o, i, j, k, l in difflib.SequenceMatcher(None, P, Q, autojunk=False).get_opcodes():
        if o == 'equal': continue
        at = A[min(k, len(A) - 1)][1]; mark = f'{int(at // 60)}:{at % 60:04.1f}'; said = ''.join(c for c, _ in A[k:l]); want = ''.join(T[i:j])
        near = ''.join(P[max(0, i - 25):j + 25])
        if l - k >= 4 and ''.join(Q[k:l][1:-1] if l - k > 5 else Q[k:l]) in near: rep += 1; print(f'✗ {mark} 重複唸「{said}」')
        elif l - k - (j - i) >= 4: rep += 1; print(f'✗ {mark} 多唸「{said}」')
        elif (x := filler(said, want)): rep += 1; print(f'✗ {mark} 語音自己加了贅字「{x}」，稿子沒有')
        elif re.search('[零一二三四五六七八九十百千萬两兩倍度]', said + want): print(f'△ {mark} 數字不同：稿「{want}」聲音「{said}」（前文 {"".join(T[max(0, i - 6):i])}）')
        elif max(j - i, l - k) >= 2: print(f'△ {mark} 稿「{want}」聲音「{said}」')
    print('PASS 沒有重複唸' if not rep else f'FAIL 重複／多唸 {rep} 處'); return bool(rep)


if __name__ == '__main__': sys.exit(main())
