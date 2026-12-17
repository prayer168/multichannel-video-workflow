import json,pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path('.').resolve();out=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page(viewport=dict(width=480,height=270))
    g.on('pageerror',lambda e:print('ERR',e))
    def load(s): g.goto('about:blank');g.goto((D/'index.html').as_uri()+'#'+s);g.wait_for_function('window.ready',timeout=120000);g.evaluate('ready')
    load('none');SC=g.evaluate('SCENES')
    R=sorted(SC.items(),key=lambda k:k[1]);json.dump(R,open('scenes.json','w'))
    for (k,r),(k2,r2) in zip(R,R[1:]): assert abs(r[1]-r2[0])<1e-6,(k,k2)
    print(R[0],R[-1],len(R))
    for s,(a,z) in R:
        if s in('PA','PB'):continue
        load(s)
        e=g.evaluate('''([a,z])=>{mute();window.EV=[];setT(a+.02);EV.length=0;const o=[];for(let t=a+.07;t<z;t+=.05){EV.length=0;setT(t);for(const e of EV)o.push([t,...e])}return o}''',[a,z])
        out+=[[s]+x for x in e];print(s,len(e),end=' ',flush=True)
json.dump(out,open('ev.json','w'),ensure_ascii=False)
