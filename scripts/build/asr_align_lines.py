"""asr_align_lines.py (2.47.0) — align a chapter narration WAV to its script lines with speech recognition.
Usage: python3 asr_align_lines.py <wav> <narration.json> <chapter_id> <outdir>
narration.json: {"<chapter_id>": {"lines": [["line_id", "text"], ...]}}
Outputs: narr_<ch>.wav (re-timed track), timing_<ch>.json (start/voice/dur per line), asr_<ch>.json (per-line transcript check).
Model: sherpa-onnx paraformer zh small (download once):
  pip install sherpa-onnx opencc-python-reimplemented --break-system-packages
  curl -L -o pz.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-paraformer-zh-small-2024-03-09.tar.bz2 && tar xjf pz.tar.bz2
  set ASR_MODEL_DIR to the extracted folder (default /tmp/sherpa-onnx-paraformer-zh-small-2024-03-09).
Why: silence-based splitting can push a line's tail into the next shot; Shorts cut per shot then lose words.
"""
import sherpa_onnx, numpy as np, re, difflib
from opencc import OpenCC
import os
M=os.environ.get('ASR_MODEL_DIR','/tmp/sherpa-onnx-paraformer-zh-small-2024-03-09')
_rec=None; _cc=OpenCC('s2t')
def rec():
    global _rec
    if _rec is None:
        _rec=sherpa_onnx.OfflineRecognizer.from_paraformer(paraformer=f'{M}/model.int8.onnx',tokens=f'{M}/tokens.txt',num_threads=2,sample_rate=16000,feature_dim=80,decoding_method='greedy_search')
    return _rec
def to16k(x,sr):
    if x.ndim>1:x=x.mean(1)
    if sr!=16000:
        n=int(len(x)*16000/sr); x=np.interp(np.linspace(0,len(x)-1,n),np.arange(len(x)),x)
    return x.astype(np.float32)
def transcribe(x,sr):
    r=rec(); s=r.create_stream(); s.accept_waveform(16000,to16k(x,sr)); r.decode_stream(s); return _cc.convert(s.result.text)
CN='零一二三四五六七八九'
def norm(t):
    t=_cc.convert(t)
    t=re.sub(r'\d',lambda m:CN[int(m.group())],t)
    t=t.replace('台','臺').replace('〇','零').replace('点','點')
    return re.sub(r'[^一-鿿]','',t)
def sim(a,b):
    a,b=norm(a),norm(b)
    if not a and not b: return 1.0
    return difflib.SequenceMatcher(None,a,b,autojunk=False).ratio()
def missing(ref,hyp):
    """chars of ref not matched in hyp (contiguous runs >=3)"""
    a,b=norm(ref),norm(hyp); sm=difflib.SequenceMatcher(None,a,b,autojunk=False); out=[];last=0
    for i,j,n in sm.get_matching_blocks():
        if i-last>=3: out.append(a[last:i])
        last=i+n
    return out

import json, sys, numpy as np, soundfile as sf
wav,NJ,ch,OUT=sys.argv[1:5]
CHIPS={} # optional chapter chip labels per chapter id; edit for your project
_CH_EXAMPLE={'02':'02  一本古老的季節筆記','03':'03  天空中的圓形刻度尺','04':'04  地球傾斜，陽光角度就改變','05':'05  地球的熱量帳本','06':'06  遠方的冷空氣，遇到臺灣的山','07':'07  一天的天氣，一本很長的日記','08':'08  冬季縮短，代表什麼？','09':'09  在教室和校園，自己動手觀察','10':'10  把問題帶回生活'}
lines=json.load(open(NJ,encoding='utf-8'))[ch]['lines']
x,sr=sf.read(wav); x=x.mean(1) if x.ndim>1 else x
hop=int(sr*.01); fr=np.sqrt(np.convolve(x**2,np.ones(hop)/hop,'same')[::hop]+1e-12); db=20*np.log10(fr)
thr=np.percentile(db[db>-80],90)-32; vo=db>thr
# silences >= 0.10 s
sil=[];i=0;n=len(vo)
while i<n:
    if not vo[i]:
        j=i
        while j<n and not vo[j]: j+=1
        if j-i>=10: sil.append((i,j))
        i=j
    else: i+=1
# speech chunks between silences
cuts=[0]+[ (a+b)//2 for a,b in sil if a>0 and b<n ]+[n]
chunks=[(cuts[k],cuts[k+1]) for k in range(len(cuts)-1) if vo[cuts[k]:cuts[k+1]].sum()>=8]
# merge very short chunks to the next
m=[]
for c in chunks:
    if m and vo[m[-1][0]:m[-1][1]].sum()<25: m[-1]=(m[-1][0],c[1])
    else: m.append(c)
chunks=m; texts=[transcribe(x[a*hop:b*hop],sr) for a,b in chunks]
N=len(chunks); L=len(lines); NEG=-1e9
best=[[NEG]*(N+1) for _ in range(L+1)]; arg=[[0]*(N+1) for _ in range(L+1)]; best[0][0]=0
for l in range(1,L+1):
    ref=lines[l-1][1]
    for j in range(l,N+1):
        for i in range(l-1,j):
            if best[l-1][i]==NEG: continue
            sc=best[l-1][i]+sim(ref,''.join(texts[i:j]))*len(ref)
            if sc>best[l][j]: best[l][j]=sc; arg[l][j]=i
bounds=[];j=N
for l in range(L,0,-1): i=arg[l][j]; bounds.append((i,j)); j=i
bounds=bounds[::-1]
def speech_edges(a,b):
    idx=np.where(vo[a:b])[0]; return a+idx[0], a+idx[-1]+1
HEAD,TAIL=0.2,0.3; timing=[]; t=0.0; out=np.zeros(int(sr*240)); report=[]
segs=[]
for (i,j),(lid,txt) in zip(bounds,lines):
    a,_=speech_edges(*chunks[i]); _,b=speech_edges(*chunks[j-1]); segs.append((lid,txt,max(0,a*hop/sr-0.09),b*hop/sr+0.12,''.join(texts[i:j])))
for k,(lid,txt,a,b,hyp) in enumerate(segs):
    nxt=segs[k+1][2] if k+1<len(segs) else b+0.6
    b=min(b,nxt-0.01); v=b-a; gap=max(0,nxt-b)
    d=round(HEAD+v+max(TAIL,gap*.6+.15)+(0.5 if k==len(segs)-1 else 0),3)
    seg=x[int(a*sr):int(b*sr)].copy(); f=int(.012*sr); seg[:f]*=np.linspace(0,1,f); seg[-f:]*=np.linspace(1,0,f)
    p=int((t+HEAD)*sr); out[p:p+len(seg)]+=seg
    timing.append({'id':lid,'text':txt,'start':round(t,3),'voice':round(v,3),'dur':d,'kw':{},'chip':CHIPS.get(ch,'')}); t+=d
    report.append((lid,round(sim(txt,hyp),3),missing(txt,hyp),hyp))
sf.write(f'{OUT}/narr_{ch}.wav',out[:int(t*sr)],sr,subtype='PCM_16')
json.dump(timing,open(f'{OUT}/timing_{ch}.json','w'),ensure_ascii=False,indent=0)
json.dump(report,open(f'{OUT}/asr_{ch}.json','w'),ensure_ascii=False,indent=0)
print(ch,'total',round(t,1),'chunks',N,'min sim',min(r[1] for r in report),[r[:3] for r in report if r[1]<.85 or r[2]])
