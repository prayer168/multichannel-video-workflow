"""capture.py — 逐格輸出 hud3d 場景（HTML setT(t) → JPEG → H.264）。
  python capture.py <專案> stills S03 8            平均抽 8 張
  python capture.py <專案> stills S03 1.2 4.5 9    指定秒數
  python capture.py <專案> render S01 S02 …        整幕輸出到 r/<幕>.mp4（已存在就跳過，可中斷續跑）
需要：pip install playwright；playwright install chromium；ffmpeg。先在專案內執行 build 指令（見 references/hud3d-motion.md）。"""
import sys,time,subprocess,json,os,pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path(sys.argv[1]).resolve();mode=sys.argv[2];TL=json.load(open(D/'tl.json',encoding='utf-8'));(D/'st').mkdir(exist_ok=True);(D/'r').mkdir(exist_ok=True);errs=[]
def load(g,s):
    g.goto('about:blank');g.goto((D/'index.html').as_uri()+'#'+s);g.wait_for_function('window.ready',timeout=90000);g.evaluate('ready');json.dump(g.evaluate('EV'),open(D/f'ev_{s}.json','w'))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files'] if '--gpu' not in sys.argv else ['--ignore-gpu-blocklist','--allow-file-access-from-files']);a=[x for x in sys.argv[3:] if x!='--gpu'];g=b.new_page(viewport=dict(width=1920,height=1080))
    g.on('console',lambda m:('ReadPixels' in m.text) or print(m.text[:400]));g.on('pageerror',lambda e:errs.append(str(e)[:400]))
    sh=lambda t:(g.evaluate(f'setT({t})'),g.screenshot(type='jpeg',quality=92))[1]
    if mode=='stills':
        s=a[0];load(g,s);n=len(a)-1;ts=[TL[s]['dur']*(i+.6)/int(a[1]) for i in range(int(a[1]))] if n==1 and float(a[1]).is_integer() else [float(x) for x in a[1:]]
        for t in ts: (D/'st'/f'{s}_{t:05.2f}.jpg').write_bytes(sh(t))
        print(s,'抽格',len(ts))
    else:
        for s in a or list(TL):
            o=D/'r'/f'{s}.mp4';tmp=D/'r'/f'tmp_{s}.mp4'
            if o.exists(): continue
            load(g,s);n=TL[s]['frames'];c=time.time();f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-g','60',str(tmp)],stdin=subprocess.PIPE)
            for i in range(n): f.stdin.write(sh(i/30))
            f.stdin.close()
            if f.wait()==0: os.replace(tmp,o)
            print(s,n,'格',round(time.time()-c),'秒',flush=True)
for e in errs: print('ERR',e)
sys.exit(bool(errs))
