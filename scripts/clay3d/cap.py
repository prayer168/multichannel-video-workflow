"""全片渲染：python cap.py render [--jobs 3] ｜ stills <幕> t… ｜ sheet <幕…> n
render 可中斷續跑：每幕一個檔，已完成的自動跳過；最後接片頭、片尾並合成音訊。"""
import sys,time,subprocess,os,pathlib,json,shutil,math
from playwright.sync_api import sync_playwright
D=pathlib.Path(__file__).resolve().parent;A=sys.argv[1:];WIN=os.name=='nt';FPS=30
def opt(k,d):
    if k in A: i=A.index(k);v=A[i+1];del A[i:i+2];return v
    return d
JOBS=int(opt('--jobs',3));only=opt('--one',None);mode=A.pop(0);(D/'clips').mkdir(exist_ok=True)
def ff():
    x=shutil.which('ffmpeg')
    if x:return x
    import imageio_ffmpeg;return imageio_ffmpeg.get_ffmpeg_exe()
ENC=['-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-r',str(FPS),'-g','60','-video_track_timescale','15360','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv']
VF='scale=1920:1080:in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p'
def log(*a):
    s=time.strftime('%H:%M:%S ')+' '.join(map(str,a));print(s,flush=True)
    with open(D/'進度.txt','a',encoding='utf-8') as f:f.write(s+'\n')
def launch(p):
    base=['--ignore-gpu-blocklist','--allow-file-access-from-files','--force-color-profile=srgb','--hide-scrollbars','--disable-background-timer-throttling','--disable-renderer-backgrounding']
    tr=[('chrome','d3d11'),('msedge','d3d11'),('chromium','d3d11')] if WIN else [(None,'swiftshader')]
    last=None
    for ch,an in tr:
        try:
            b=p.chromium.launch(channel=ch,headless=True,args=base+[f'--use-angle={an}','--enable-gpu']+([] if WIN else ['--enable-unsafe-swiftshader']))
            g=b.new_page(viewport=dict(width=1920,height=1080))
            r=g.evaluate("(()=>{const x=document.createElement('canvas').getContext('webgl2');if(!x)return 'none';const e=x.getExtension('WEBGL_debug_renderer_info');return x.getParameter(e?e.UNMASKED_RENDERER_WEBGL:x.RENDERER)})()")
            if WIN and ('SwiftShader' in r or 'Basic Render' in r or r=='none'): last=r;b.close();continue
            return b,g,f'{ch} / {r}'
        except Exception as e: last=str(e)[:200]
    raise SystemExit(f'找不到可用顯示卡的瀏覽器：{last}')
def page(p):
    b,g,r=launch(p);g.bad=[]
    g.on('pageerror',lambda e:g.bad.append(str(e)));g.on('console',lambda m:g.bad.append(m.text) if m.text.startswith('FAIL') else None)
    def load(s):
        g.goto('about:blank');g.goto((D/'index.html').as_uri()+'#'+s);g.wait_for_function('window.ready',timeout=180000);g.evaluate('ready')
        if g.bad: raise RuntimeError(g.bad[0][:600])
    load('none');return b,g,r,load,g.evaluate('SCENES')
fr=lambda t:math.ceil(t*FPS-1e-6)
def shot(g,t): g.evaluate(f'setT({t});0');return g.screenshot(type='jpeg',quality=94)
def count(f):
    r=subprocess.run([ff(),'-v','error','-i',str(f),'-map','0:v','-c','copy','-f','framecrc','-'],capture_output=True,text=True,encoding='utf-8',errors='replace').stdout
    return sum(1 for l in r.splitlines() if l and l[0]!='#')
def one(s):
    with sync_playwright() as p:
        b,g,r,load,SC=page(p);a,z=map(fr,SC[s]);load(s);out=D/'clips'/f'{s}.mp4';tmp=D/'clips'/f'{s}.part.mp4';c=time.time()
        e=subprocess.Popen([ff(),'-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate',str(FPS),'-i','-','-vf',VF,*ENC,str(tmp)],stdin=subprocess.PIPE)
        for i in range(a,z): e.stdin.write(shot(g,i/FPS))
        e.stdin.close();assert e.wait()==0;assert not g.bad,g.bad[:1]
        assert count(tmp)==z-a,(s,count(tmp),z-a);os.replace(tmp,out);b.close();print(f'{(time.time()-c)/(z-a):.3f}')
def join(SC):
    for n in('intro','outro'):
        o=D/'clips'/f'{n}.mp4'
        if not o.exists(): subprocess.run([ff(),'-v','error','-y','-i',str(D/f'{n}.mp4'),'-an',*ENC,str(D/'clips'/f'{n}.part.mp4')],check=True);os.replace(D/'clips'/f'{n}.part.mp4',o)
    L=['intro']+SC+['outro'];(D/'clips'/'list.txt').write_text('\n'.join(f"file '{x}.mp4'" for x in L),encoding='utf-8')
    subprocess.run([ff(),'-v','error','-y','-f','concat','-safe','0','-i',str(D/'clips'/'list.txt'),'-i',str(D/'audio.m4a'),'-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',str(D/'film.part.mp4')],check=True)
    f=D/'暖暖包不用搓_角色故事版.mp4';os.replace(D/'film.part.mp4',f);return f
if only: one(only);sys.exit()
if mode=='render':
    if WIN:
        import ctypes;ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)  # 算圖期間不讓電腦睡著，結束後自動恢復
    log('開始')
    with sync_playwright() as p: b,g,r,load,SC=page(p);b.close()
    log('顯示卡',r);od=sorted(SC,key=lambda k:SC[k][0]);n={s:fr(SC[s][1])-fr(SC[s][0]) for s in od}
    todo=[s for s in od if not((D/'clips'/f'{s}.mp4').exists() and count(D/'clips'/f'{s}.mp4')==n[s])];todo.sort(key=lambda s:-n[s]);tot=sum(n.values());done=tot-sum(n[s] for s in todo);d0=done;t0=time.time();run={};fail={}
    log(f'共 {len(od)} 幕 {tot} 格，待算 {len(todo)} 幕')
    while todo or run:
        while todo and len(run)<JOBS:
            s=todo.pop(0);run[s]=subprocess.Popen([sys.executable,str(D/'cap.py'),'render','--one',s],stdout=subprocess.DEVNULL,stderr=open(D/'clips'/f'{s}.err.txt','w',encoding='utf-8'))
        time.sleep(1)
        for s,x in list(run.items()):
            if x.poll() is None: continue
            del run[s]
            if x.returncode==0: done+=n[s];e=(time.time()-t0)/max(1,done-d0)*(tot-done);log(f'{s} 完成｜{done*100//tot}%｜預估還要 {int(e//60)} 分')
            else:
                fail[s]=fail.get(s,0)+1;log(f'{s} 失敗第 {fail[s]} 次，見 clips/{s}.err.txt')
                if fail[s]<3: todo.append(s)
    bad=[s for s in od if not(D/'clips'/f'{s}.mp4').exists()]
    if bad: log('未完成的幕：',bad,'請再點一次續跑');sys.exit(1)
    f=join(od);log('全片完成：',f)
else:
    (D/'st').mkdir(exist_ok=True)
    with sync_playwright() as p:
        b,g,r,load,SC=page(p)
        if mode=='stills':
            s=A.pop(0);load(s)
            for t in A:(D/'st'/f'{s}_{float(t):07.2f}.jpg').write_bytes(shot(g,float(t)))
        else:
            n=int(A.pop())
            for s in A:
                load(s);x,y=SC[s]
                for i in range(n): t=x+(y-x)*(i+.5)/n;(D/'st'/f'{s}_{t:07.2f}.jpg').write_bytes(shot(g,t))
