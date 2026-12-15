"""align_narration.py — Gemini 旁白 WAV → 逐字時間 → 全片時間軸。
用法：python align_narration.py <旁白資料.json> <配音資料夾> <專案> [--intro 4]
輸入：make_narration.py 的 旁白資料.json 與 Sxx-Syy.wav。輸出：<專案>/tl.json（每幕起點、格數、逐字秒數）、narr.wav（含片頭留白）、con.json（給 voice_consistency_check.py）。
模型（下載一次，約 1 GB，離線執行）：
  https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17.tar.bz2
  解壓後設 ASR_SENSEVOICE_DIR。需要：pip install sherpa-onnx opencc-python-reimplemented librosa soundfile numpy
腳本文字是唯一依據：辨識只提供時間，錯字不會進入畫面。每組會印出對上的字數，低於 80% 就停下檢查是否漏唸。"""
import sherpa_onnx,soundfile as sf,numpy as np,json,re,difflib,os,sys,subprocess,argparse,librosa,pathlib
from opencc import OpenCC
a=argparse.ArgumentParser();a.add_argument('data');a.add_argument('wav');a.add_argument('proj');a.add_argument('--intro',type=float,default=4);a.add_argument('--fps',type=int,default=30);a=a.parse_args()
M=os.environ['ASR_SENSEVOICE_DIR'];R=sherpa_onnx.OfflineRecognizer.from_sense_voice(model=M+'/model.int8.onnx',tokens=M+'/tokens.txt',num_threads=2,use_itn=False,language='zh')
cc=OpenCC('s2t');D=json.load(open(a.data,encoding='utf-8'));N=pathlib.Path(__file__).resolve().parents[1]/'build'/'narration_noise_check.py';pj=pathlib.Path(a.proj);pj.mkdir(exist_ok=True);A={}
def chunks(x,sr):
    h=int(.02*sr);e=np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0,len(x)-h,h)]);q=e<np.percentile(e,90)*.04;c=[0];i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            if (j-i)*.02>=.24 and (i+j)*.01-c[-1]>4: c.append((i+j)*.01)
            i=j
        else: i+=1
    return c+[len(x)/sr]
V=lambda c:{'臺':'台','裡':'裏','着':'著','它':'他','她':'他','妳':'你'}.get(c,c)
for p,r in D['pairs']:
    f=f'{p}-{r}';c_=str(pj/f'{f}_clean.wav');subprocess.run([sys.executable,str(N),os.path.join(a.wav,f+'.wav'),'--fix',c_],stdout=subprocess.DEVNULL)
    if not os.path.exists(c_): c_=os.path.join(a.wav,f+'.wav')
    x,sr=sf.read(c_,dtype='float32');y=librosa.resample(x,orig_sr=sr,target_sr=16000);c=chunks(x,sr);H=[]
    for u,v in zip(c,c[1:]):
        s=R.create_stream();s.accept_waveform(16000,y[int(u*16000):int(v*16000)]);R.decode_stream(s)
        for t,w in zip(s.result.tokens,s.result.timestamps):
            for ch in ([t.replace('▁','').lower()] if re.match('[A-Za-z▁]',t) else cc.convert(t).strip()): ch and H.append((ch,u+w))
    sc=[(s,l) for s in(p,r) for l in D['scenes'].get(s,[])];W=[(m.group().lower(),i,m.start()) for i,(s,l) in enumerate(sc) for m in re.finditer(r'[一-鿿]|[A-Za-z]+',l)];tm=[None]*len(W)
    for i,j,n in difflib.SequenceMatcher(None,[V(t[0]) for t in W],[V(h[0]) for h in H],autojunk=False).get_matching_blocks():
        for k in range(n): tm[i+k]=H[j+k][1]
    ix=[i for i,t in enumerate(tm) if t is not None];print(f,f'{len(ix)}/{len(W)} 字對上');
    if len(ix)<.8*len(W): sys.exit(f'{f} 對上的字太少，請先聽一次是否漏唸')
    for (w,li,o),t in zip(W,np.interp(range(len(W)),ix,[tm[i] for i in ix])): A.setdefault(sc[li][0],{}).setdefault(li,dict(text=sc[li][1],f=c_,c=[]))['c'].append([o,w,float(t)])
S=list(A);TL={};con={};g=a.intro;SR=24000;tr=[np.zeros(int(g*SR),np.float32)]
for i,s in enumerate(S):
    L=list(A[s].values());f=L[0]['f'];x,SR_=sf.read(f,dtype='float32');assert SR_==SR;nx=S[i+1] if i+1<len(S) and list(A[S[i+1]].values())[0]['f']==f else None
    st=max(0,L[0]['c'][0][2]-.22);en=(list(A[nx].values())[0]['c'][0][2]-.22) if nx else min(len(x)/SR,L[-1]['c'][-1][2]+.75);n=int(np.ceil((en-st+(.12 if nx else .35))*a.fps));d=n/a.fps;y=np.zeros(int(round(d*SR)),np.float32);z=x[int(st*SR):int(en*SR)].copy();k=int(.015*SR);z[:k]*=np.linspace(0,1,k);z[-k:]*=np.linspace(1,0,k);y[:len(z)]=z[:len(y)]
    ls=[dict(text=l['text'],c=[[o,w,round(t-st,3)] for o,w,t in l['c']],e=round(l['c'][-1][2]-st+.3,2)) for l in L];con[s]=[[round(g-a.intro+l['c'][0][2],2),round(g-a.intro+l['e'],2)] for l in ls];TL[s]=dict(start=round(g,4),frames=n,dur=round(d,4),lines=ls);tr.append(y);g+=d
sf.write(pj/'narr.wav',np.concatenate(tr),SR);json.dump(TL,open(pj/'tl.json','w',encoding='utf-8'),ensure_ascii=False);json.dump(con,open(pj/'con.json','w'));print('全長',round(g,1),'秒，',len(S),'幕')
