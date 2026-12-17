"""範例：暖暖包全片混音（路徑是當時的，換片時改旁白、ev.json、scenes.json、配樂、品牌音訊）。
重點：音效由 ev.json 自動落點；配樂比人聲低 22 dB；品牌音訊 ×0.8；最後 −14 LUFS、峰值 ≤ −1 dB。"""
import json,numpy as np,soundfile as sf,re,subprocess
from scipy.signal import resample_poly
src=open('au2.py').read()
R=48000;a=src.index('def swp');b=src.index('for t,y,p in E:')
NS={'np':np,'R':R};exec(src[a:b],NS);globals().update({k:NS[k] for k in('swp','boing','pop','drp','sad','bell','thud')});E0=NS['E']
N=int(935.25*R);st=sf.read('stem4.wav')[0];v=resample_poly(st,2,1)[:N];v=np.pad(v,(0,N-len(v)))
x=np.zeros((N,2))
def put(t,y,p=0,g=1):
    i=int(t*R);y=y[:max(0,N-i)]*g;x[i:i+len(y),0]+=y*(1-max(p,0)*.7);x[i:i+len(y),1]+=y*(1+min(p,0)*.7)
for t,y,p in E0: put(t+154.2 if t<20.3 else t-20.3+628.1,y,p,.75)
for k in range(26): put(628.1+12.6+k*.23,swp(380+90*(k*7%5),620+120*(k*3%4),.07,.05 if k*.23<2.7 else .09))
rs=np.random.default_rng(7);j=lambda lo,hi:float(rs.uniform(lo,hi))
def chord(fs,d=.5,v=.05,gap=.05):
    y=np.zeros(int((d+gap*len(fs))*R)+10)
    for i,f in enumerate(fs): b_=bell(f,d,v);k=int(i*gap*R);y[k:k+len(b_)]+=b_
    return y
M={'cheer':lambda:chord([660,880,1100],.35,.05),'shock':lambda:swp(500,j(1100,1300),.16,.12),'happy':lambda:swp(520,820,.14,.08),'wave':lambda:np.concatenate([swp(600,800,.1,.07),swp(600,800,.1,.07)]),'dance':lambda:boing()*.6,'tired':lambda:swp(420,240,.45,.08),'sad':lambda:sad()*.5,'sleep':lambda:swp(330,220,.6,.07),'think':lambda:np.concatenate([bell(520,.14,.06),bell(700,.25,.06)]),'relax':lambda:swp(400,520,.4,.05),'dizzy':lambda:np.concatenate([swp(500,400,.12,.07),swp(400,500,.12,.07),swp(500,380,.16,.07)]),'point':lambda:pop()*.6,'pointL':lambda:pop()*.6,'no':lambda:np.concatenate([swp(260,220,.12,.13),np.zeros(1800),swp(240,190,.2,.13)]),'squash':lambda:swp(600,250,.2,.09),'proud':lambda:chord([523,784],.4,.05),'cold':lambda:np.concatenate([swp(900+60*(k%2),860,.05,.05) for k in range(7)]),'hug':lambda:swp(400,600,.3,.06),'smug':lambda:swp(420,560,.25,.06),'sit':lambda:thud(.12),'angry':lambda:swp(180,140,.35,.12)}
L={'tag hot':lambda:pop()*.7,'tag blue':lambda:drp()*.45,'tag cold':lambda:drp()*.45,'tag red':lambda:np.concatenate([swp(230,200,.1,.14),swp(190,160,.16,.14)]),'tag green':lambda:chord([784,1047],.35,.05),'say':lambda:pop()*.5,'big':lambda:chord([523,659,784,1047],.6,.06,.07),'p':lambda:bell(880,.35,.06),'src':None,'card':lambda:thud(.3),'zz':lambda:swp(300,220,.5,.05),'therm':lambda:bell(1200,.2,.05),'alt':lambda:bell(1000,.3,.06),'':lambda:swp(300,j(700,1000),.14,.10)}
last=-1;n=0
ev=sorted(json.load(open('film/ev.json')),key=lambda e:(e[1],e[2]!='el'))
for s,t,k,c,px in ev:
    f=(M if k=='mood' else L).get(c)
    if not f or t-last<(.28 if k=='mood' else .12): continue
    put(t,f(),0 if k=='el' else float(np.clip((px or 0)%40/8 if abs(px or 0)<8 else 0,-.6,.6)),.8);last=t;n+=1
sc=json.load(open('film/scenes.json'))
for s,(a,b) in sc[1:]: put(a-.12,swp(320,720,.34,.045))
print('音效',n+len(E0)+26+len(sc))
m=sf.read('原創_章節鋪底_lofi.wav',always_2d=True)[0];m=np.pad(m,((0,max(0,N-len(m))),(0,0)))[:N].copy()
act=v[np.abs(v)>.01];vr=np.sqrt((act**2).mean());g=vr*10**(-22/20)/np.sqrt((m**2).mean());en=np.zeros(N);i0,i1=int(3.6*R),int(929.2*R);en[i0:i1]=1
en[i0:i0+R]=np.linspace(0,1,R);en[i1-2*R:i1]=np.linspace(1,0,2*R);m*=g*en[:,None]
out=x+m
B='/home/claude/skill/assets/brand-approved/v1/blackbear-science/'
def rd(f):
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ar','48000','-ac','2','-c:a','pcm_f32le','tmp_b.wav'],check=True);return sf.read('tmp_b.wav')[0]
vv=v*10**((-16-20*np.log10(vr))/20);k=10**((-16-20*np.log10(vr))/20);out=out*k+vv[:,None]
y=rd(B+'intro/intro_audio_final_M1_chalk_4s.wav')[:4*R];out[:len(y)]+=y*.8
y=rd(B+'outro_audio.wav');i=int(929.25*R);y=y[:N-i];out[i:i+len(y)]+=y*.8
# 靜態增益＋只壓尖峰的限幅（不動底噪）
import pyloudnorm as pl
G=10**((-14-pl.Meter(R).integrated_loudness(out))/20);out*=G
from scipy.ndimage import minimum_filter1d,uniform_filter1d
for _ in range(2):
    pk=np.abs(out).max(1);gr=np.minimum(1,.79/np.maximum(pk,1e-9));gr=uniform_filter1d(minimum_filter1d(gr,481),241);out*=gr[:,None]
    out*=min(1,1)
sf.write('full_mix4.wav',out,R,subtype='PCM_24');print('LUFS',pl.Meter(R).integrated_loudness(out),'peak',20*np.log10(np.abs(out).max()))
