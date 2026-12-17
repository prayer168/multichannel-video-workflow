"""直式 Shorts：python shorts.py look <A|B|C> n ｜ render <A|B|C> k/N"""
import sys,json,math,subprocess,pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path('.').resolve();FPS=30
# (起,迄,標題[白,黃],取景 [cx,cy,w])，秒數是主片時間
P=dict(
A=[(4.08,11.62,['暖暖包','別再搓了！']),(12.42,21.22,['其實','根本不用搓！']),(265.02,278.5,['搓太大力','小洞被堵住！']),(295.12,299.5,['','']),(315.32,332.6,['正確做法','輕輕搖幾下'])],
B=[(361.84,375.25,['暖暖包用不完','別丟！']),(375.95,394.25,['一個夾鏈袋','按下暫停鍵']),(396.85,409.2,['沒有氧氣','就停下來']),(415.12,427.0,['明天打開','繼續熱！'])],
C=[(21.55,33.15,['帶上合歡山','還會熱嗎？']),(517.55,527.2,['高山氧氣','還是 21%']),(564.35,573.85,['真正變少的是','大氣壓力']),(588.15,597.65,['每 3 顆氧','少 1 顆']),(652.55,655.35,['怎麼救回','暖暖包？']),(667.6,682.0,['放進外套內袋','重新復活！'])])
WIN=json.load(open('win.json')) if (D/'win.json').exists() else {}
def tl(k):
    o=0;R=[]
    for a,b,t in P[k]:
        n=round((b-a)*FPS);R.append((o,n,a,t));o+=n
    return R,o
def main():
    mode,k=sys.argv[1:3];R,N=tl(k);SC=json.load(open('scenes.json'));sc=lambda t:next(s for s,(a,b) in SC if a<=t<b)
    F=[(o+i,a+i/FPS,t) for o,n,a,t in R for i in range(n)]
    if mode=='look': n=int(sys.argv[3]);F=[F[int((i+.5)*N/n)] for i in range(n)]
    else:
        j,m=map(int,sys.argv[3].split('/'));F=F[N*j//m:N*(j+1)//m]
    (D/'st').mkdir(exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--allow-file-access-from-files','--force-color-profile=srgb','--hide-scrollbars','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=1080,height=1920));bad=[]
        g.on('pageerror',lambda e:bad.append(str(e)));g.on('console',lambda m:bad.append(m.text) if m.text.startswith('FAIL') else None);cur=None
        if mode!='look': e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','18','-g','60','-video_track_timescale','15360','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',f'{k}_{j}.part.mp4'],stdin=subprocess.PIPE)
        for i,t,ti in F:
            s=sc(t)
            if s!=cur: g.goto('about:blank');g.goto((D/'index.html').as_uri()+'#'+s);g.wait_for_function('window.ready',timeout=180000);g.evaluate('ready');cur=s;assert not bad,bad
            K=WIN.get(s,[[0,960,470,1260]]);x=0
            while x<len(K)-1 and K[x+1][0]<=t:x+=1
            A,B=K[x],K[min(x+1,len(K)-1)];u=0 if A is B else min(1,max(0,(t-A[0])/(B[0]-A[0])));u=u*u*(3-2*u);w=[A[q]+(B[q]-A[q])*u for q in(1,2,3)]
            g.evaluate('([w,t,ti])=>{Object.assign(WIN,{cx:w[0],cy:w[1],w:w[2]});document.getElementById("tt").innerHTML="<b>"+ti[0]+"</b><b class=y>"+ti[1]+"</b>";setT(t);fit()}',[w,t,ti])
            im=g.screenshot(type='jpeg',quality=93)
            if mode=='look': (D/'st'/f'{k}_{i:05d}_{s}_{t:.1f}.jpg').write_bytes(im)
            else: e.stdin.write(im)
        assert not bad,bad
        if mode!='look': e.stdin.close();assert e.wait()==0;(D/f'{k}_{j}.part.mp4').rename(D/f'{k}_{j}.mp4')
if __name__=='__main__': main()
