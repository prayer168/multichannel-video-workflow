import sys,json,re,numpy as np,soundfile as sf,subprocess
sys.path.insert(0,'sh');import shorts
src=open('mix4.py').read();i0=src.index("M={'cheer'");i1=src.index("last=-1;n=0");R=48000
sys.path.insert(0,'/home/claude/skill/scripts/clay3d');from sfx import *
rs=np.random.default_rng(7);j=lambda lo,hi:float(rs.uniform(lo,hi))
def chord(fs,d=.5,v=.05,gap=.05):
    y=np.zeros(int((d+gap*len(fs))*R)+10)
    for i,f in enumerate(fs): b_=bell(f,d,v);k=int(i*gap*R);y[k:k+len(b_)]+=b_
    return y
exec(src[i0:i1])
from scipy.signal import resample_poly;from scipy.ndimage import minimum_filter1d,uniform_filter1d;import pyloudnorm as pl
st=sf.read('stem4.wav')[0];V=resample_poly(st,2,1);bg=sf.read('原創_章節鋪底_lofi.wav',always_2d=True)[0];ev=sorted(json.load(open('film/ev.json')),key=lambda e:(e[1],e[2]!='el'))
vr=np.sqrt((V[np.abs(V)>.01]**2).mean())
for q,k in enumerate('ABC'):
    P,N=shorts.tl(k);n=N*1600;v=np.zeros(n);x=np.zeros((n,2));last=-1
    for o,m,a,t in P:
        s=V[int(a*R):int(a*R)+m*1600].copy();f=int(.015*R);s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f);v[o*1600:o*1600+len(s)]+=s
        for _,tt,kk,c,px in ev:
            if not a+.05<=tt<a+m/30-.1: continue
            f_=(M if kk=='mood' else L).get(c);T=tt-a+o/30
            if not f_ or T-last<(.28 if kk=='mood' else .12): continue
            y=f_()*.8;i=int(T*R);y=y[:n-i];x[i:i+len(y)]+=y[:,None];last=T
    b=bg[int((20+q*100)*R):int((20+q*100)*R)+n].copy();b*=vr*10**(-22/20)/np.sqrt((b**2).mean());f=int(.4*R);b[:f]*=np.linspace(0,1,f)[:,None];b[-R:]*=np.linspace(1,0,R)[:,None]
    g=10**((-16-20*np.log10(vr))/20);out=(x+b+v[:,None])*g;out*=10**((-14-pl.Meter(R).integrated_loudness(out))/20)
    for _ in range(2): pk=np.abs(out).max(1);gr=np.minimum(1,.79/np.maximum(pk,1e-9));out*=uniform_filter1d(minimum_filter1d(gr,481),241)[:,None]
    sf.write(f'sh/{k}.wav',out,R,subtype='PCM_24');sf.write(f'sh/{k}_v.wav',v,R);print(k,n/R,round(pl.Meter(R).integrated_loudness(out),1),round(20*np.log10(np.abs(out).max()),1))
