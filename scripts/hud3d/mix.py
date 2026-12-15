"""mix.py — 旁白＋原創 lo-fi＋事件音效，依 tl.json 與 ev_<幕>.json 混音。
用法：python mix.py <專案資料夾> --bgm <bgm.wav> --intro <片頭音訊.wav> [--outro <片尾音訊或影片>] [--bgm-lufs -33]
輸入：<專案>/narr.wav（含片頭留白）、tl.json、ev_*.json。輸出：<專案>/mix.wav（48 kHz 立體聲，-14 LUFS）"""
import json,glob,os,sys,argparse,subprocess,tempfile
import numpy as np,soundfile as sf
from numpy.fft import rfft,irfft,rfftfreq
from scipy.signal import resample_poly
R=48000;g=np.random.default_rng(3);T=lambda d:np.arange(int(d*R))/R
def noise(d,f0,f1,q=.5):
    N=2048;H=512;L=int(d*R);w=np.hanning(N);o=np.zeros(L+N);x=g.standard_normal(L+N);fr=rfftfreq(N,1/R)
    for i in range(0,L,H):
        f=f0*(f1/f0)**(i/L);o[i:i+N]+=irfft(rfft(x[i:i+N]*w)*np.exp(-(np.log((fr+1)/f)/q)**2))*w
    return o[:L]/(np.abs(o).max()+1e-9)
def whoosh(d=.6,a=300,b=3500): x=noise(d,a,b);return x*np.sin(np.pi*np.linspace(0,1,len(x))**.8)**2
def ting(f): t=T(1.4);return sum(np.sin(2*np.pi*f*r*t)*np.exp(-t*(3+2.2*i))/(i+1.3) for i,r in enumerate([1,2.76,5.4,8.9]))*.4
def boom(d=1.8,v=1): t=T(d);return (np.sin(2*np.pi*(38*t+52*(1-np.exp(-t*7))/7))*np.exp(-t*2.6)+noise(d,900,90,.9)*np.exp(-t*5)*.5)*v
def click(f=1500): t=T(.09);return np.sin(2*np.pi*f*t)*np.exp(-t*70)+g.standard_normal(len(t))*np.exp(-t*220)*.5
def stack(*a):
    n=max(int(o*R)+len(x) for x,o,_ in a);y=np.zeros(n)
    for x,o,v in a: i=int(o*R);y[i:i+len(x)]+=x*v
    return y
def down(): t=T(.9);return np.sin(2*np.pi*(480*t-190*t*t))*np.exp(-t*3.4)
def buzz(): t=T(.34);return np.tanh(3*np.sin(2*np.pi*155*t))*np.exp(-t*7)+.5*np.tanh(3*np.sin(2*np.pi*147*t))*np.exp(-t*7)
SC=[880,988,1175,1319,1480,1760,1976,2349];W=[whoosh(.6,300,3500),whoosh(.7,240,4200),whoosh(.5,420,3000)]
FX={'whoosh':(W,.15),'boom':([boom()],.34),'click':([click(1500),click(1750)],.16),'ting':([ting(1319)],.11),'ok':([stack((ting(1175),0,1),(ting(1568),.09,1))],.13),'err':([stack((buzz(),0,.5),(boom(.9),0,.6))],.2),'lock':([stack((click(420),0,1.4),(click(900),.05,.8),(boom(1.2),.02,.8))],.34),'off':([stack((click(420),0,1.6),(boom(),0,.9),(down(),0,.34))],.42),'drop':([stack((boom(1.2),0,1),(click(300),0,.8))],.36),'scan':([noise(1.1,2500,6000,.3)*np.hanning(int(1.1*R))],.05),'tick':([stack(*[(click(1100+k*140),k*.17,1) for k in range(5)])],.12)}
for i,f in enumerate(SC): FX[f'ting{i}']=([ting(f)],.11)
def lufs(p):
    r=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','loudnorm=print_format=json','-f','null','-'],capture_output=True,text=True).stderr;return json.loads(r[r.rindex('{'):])
def rd(p):
    if p.lower().endswith('.mp4'):
        t=tempfile.mktemp('.wav');subprocess.run(['ffmpeg','-y','-v','error','-i',p,'-vn','-ar',str(R),'-ac','2',t],check=True);p=t
    x,s=sf.read(p,always_2d=True);x=x if x.shape[1]==2 else np.repeat(x[:,:1],2,1);return x if s==R else resample_poly(x,R,s,axis=0)
def main():
    a=argparse.ArgumentParser();a.add_argument('proj');a.add_argument('--bgm');a.add_argument('--intro');a.add_argument('--outro');a.add_argument('--bgm-lufs',type=float,default=-33);a.add_argument('--sfx',type=float,default=1.0);a=a.parse_args()
    P=lambda f:os.path.join(a.proj,f);TL=json.load(open(P('tl.json'),encoding='utf-8'));ks=list(TL);end=TL[ks[-1]]['start']+TL[ks[-1]]['dur'];st=TL[ks[0]]['start']
    sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','build'));import narration_noise_check as nnc
    yy,ys=sf.read(P('narr.wav'),always_2d=True);bad=[e for e in nnc.analyse(yy.mean(1),ys)[0] if e['kind'] in nnc.FIXABLE+(nnc.SUSPECT,)]
    if bad: sys.exit('旁白還有雜音，先執行 narration_noise_check.py --fix 再混音：\n'+'\n'.join(f"  {e['t0']:.2f} 秒 {e['kind']}" for e in bad))
    n=int(round(end*R));nv=rd(P('narr.wav'))[:n];nv=np.pad(nv,((0,n-len(nv)),(0,0)));nv*=10**((-16-float(lufs(P('narr.wav'))['input_i']))/20)
    fx=np.zeros((n,2));c={}
    for s in ks:
        f=P(f'ev_{s}.json')
        if not os.path.exists(f): continue
        for t,ty,pan in json.load(open(f)):
            v,vol=FX[ty];k=c[ty]=c.get(ty,-1)+1;x=v[k%len(v)]*vol*a.sfx;i=int((TL[s]['start']+t)*R)
            if i<0 or i>=n: continue
            x=x[:n-i];pan=max(-1,min(1,pan))*.7;fx[i:i+len(x),0]+=x*(1-max(pan,0));fx[i:i+len(x),1]+=x*(1+min(pan,0))
    env=np.convolve(np.abs(nv).max(1)[::480],np.ones(30)/30,'same');duck=np.interp(np.arange(n),np.arange(len(env))*480,np.clip(1-env*2.2,.5,1));fx*=duck[:,None]
    m=nv+fx
    if a.bgm:
        b=rd(a.bgm);i0=int(st*R);L=n-i0;b=np.tile(b,(L//len(b)+1,1))[:L]*10**((a.bgm_lufs-float(lufs(a.bgm)['input_i']))/20);k=int(1.5*R);b[:k]*=np.linspace(0,1,k)[:,None];b[-k:]*=np.linspace(1,0,k)[:,None];m[i0:]+=b
    def norm(x,t):
        p=tempfile.mktemp('.wav');sf.write(p,x,R);return x*10**((t-float(lufs(p)['input_i']))/20)
    if a.intro: x=rd(a.intro)[:int(st*R)];x=norm(x,-18);m[:len(x)]+=x
    if a.outro: m=np.concatenate([m,norm(rd(a.outro),-17)])
    t=tempfile.mktemp('.wav');sf.write(t,m,R,subtype='FLOAT');j=lufs(t)
    subprocess.run(['ffmpeg','-y','-v','error','-i',t,'-af',f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=false,aresample=192000,alimiter=limit=0.66:attack=3:release=60:level=disabled",'-ar',str(R),P('mix.wav')],check=True);j=lufs(P('mix.wav'));print('mix.wav',round(len(m)/R,2),'秒',j['input_i'],'LUFS',j['input_tp'],'dBTP')
if __name__=='__main__': main()
