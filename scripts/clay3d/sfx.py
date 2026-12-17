"""可愛風音效（全部有音高，不含雜訊，耳機聽不會像擦聲）。put 到 48 kHz 音軌即可。"""
import numpy as np
R=48000
def swp(f0,f1,d,v=.16):
    t=np.arange(int(d*R))/R;return v*np.sin(2*np.pi*(f0*t+(f1-f0)*t*t/2/d))*np.sin(np.pi*t/d)**.6
boing=lambda:swp(260,620,.22);pop=lambda:swp(420,950,.09,.2);drp=lambda:swp(1300,500,.12,.16);sad=lambda:np.concatenate([swp(420,390,.22),swp(350,320,.22),swp(290,190,.5)])
def bell(f,d=.5,v=.1): t=np.arange(int(d*R))/R;return v*np.sin(2*np.pi*f*t)*np.exp(-t*9)*np.minimum(1,t/.004)
def thud(v=.3): t=np.arange(int(.5*R))/R;return v*np.sin(2*np.pi*(60*t+60*(1-np.exp(-t*18))/18))*np.exp(-t*9)*np.minimum(1,t/.004)
def tone(k): return {'drop':lambda:thud(.32),'boom':lambda:thud(.3),'lock':lambda:thud(.25),'whoosh':lambda:swp(320,760,.45,.06),'tick':lambda:np.concatenate([np.pad(bell(1300-k*110,.1,.06),(0,int(.07*R))) for k in range(5)]),'click':lambda:bell(900,.15,.1)}[k]()
