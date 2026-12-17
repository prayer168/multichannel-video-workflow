from playwright.sync_api import sync_playwright
with sync_playwright() as q:
    b=q.chromium.launch();g=b.new_page(viewport=dict(width=1120,height=1060));g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8123/README.md');g.set_content('<link rel=stylesheet href=character.css><style>body{margin:0;background:transparent!important}#c,#c svg{width:1120px!important;height:1060px!important;max-width:none!important;max-height:none!important;position:absolute;left:0;top:0}</style><div id=c></div><script src=character.js></script>',wait_until='load')
    g.evaluate("BlackBearTeacher.mount('#c','character.svg')");g.evaluate("BlackBearTeacher.useManualClock(true)")
    n=0
    for i,(ex,ge,mo) in enumerate([('normal','wave','A'),('normal','wave','closed'),('wink','point','small'),('normal','point','A'),('normal','point','closed'),('normal','celebrate','A'),('normal','celebrate','closed'),('thinking','thinking','closed')]):
        g.evaluate(f"BlackBearTeacher.setExpression('{ex}');BlackBearTeacher.setGesture('{ge}');BlackBearTeacher.setMouth('{mo}')")
        for k in range(3 if ge=='wave' else 1):
            n+=10
            for s in range(20): g.evaluate(f"BlackBearTeacher.tick({n+s*.1+k*.17})")
            g.screenshot(path=f'img/bear_{"abcdefgh"[i]}{k}.png',omit_background=True)
