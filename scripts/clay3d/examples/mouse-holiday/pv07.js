import*as K from'./kit2.js';import*as C from'./cast.js';import LIP from'./lip.json';
const{T,V,G,at,box,mat,studio,camera,play,tag,el,P,back,io,mix,cl,win,q,txt,pulse,prj}=K;
// 講師：嘴型跟著人聲音量、每句換手勢
const lecturer=()=>{document.querySelector('.paw').remove();const N=['a0','a1','a2','b0','b1','b2','f0','g0'],d=el('',N.map(n=>`<img src="img/bear_${n}.png" style="position:absolute;left:0;top:0;width:349px;height:330px;visibility:hidden">`).join(''));d.style.transformOrigin='0 0';const I=Object.fromEntries(N.map((n,i)=>[n,d.children[i]]));return(t,pose)=>{const f=Math.floor(t*30),v=Math.max(LIP[f]||0,(LIP[f+1]||0)*.8),op=v>.20&&Math.floor(t*7.5)%3!=2;const k=pose=='x'?(op?'f0':'g0'):(op?'a':'b')+pose;for(const n in I)I[n].style.visibility=n==k?'visible':'hidden';d.show(1,1552,742+2*Math.sin(t*2.2))}};
export const make=(belt,post,monitor)=>({r:[0,17.1],f(){
 const X=studio({sky:0xbfdcf2,low:0x8dbbdb,floor:0x8fb8cc,key:0xffecd2,ki:2.5,amb:.9,fov:30}),{S,cam}=X;
 const tV=q('你的聲音'),tS=q('主螢幕的'),tGo=q('一直送到'),tG=q('Google'),tK=q('重點'),tA=q('「一直」'.replace(/[「」]/g,''),2),tH=q('一句話'),tE=q('它也還在送'),tO=q('官方'),tM=q('主螢幕最多'),t1=q('一張');
 const h=C.mouse(S),cub=C.cubQ(S),x0=-2.9,x1=3.75,B=belt(S,x0,x1),mo=monitor(S),o=post(S);h.rotation.y=.30;at(mo,x0-.1,0,.9,1);mo.rotation.y=-.48;at(o,5.0,0,.45,.96);const scr=mo.children.find(c=>c.material.emissiveIntensity===.75)||mo.children[4];
 const sg=G(box(.16,2.6,.16,mat(0x9a6a3c,.8),0,1.3,0,.04));const b1=txt('第一條路',2.3,.72,{bg:'#e0693f',fg:'#fff6e6',r:.22});b1.position.set(0,2.75,.12);sg.add(b1,box(2.34,.76,.12,mat(0xb94f2a,.7),0,2.75,.04,.08));S.add(sg);
 const v=2,sp=1,n=8,IT=[...Array(n)].map((_,i)=>i%2?C.photo(S,i>>1):C.bubble(S)),D=t=>{const u=Math.max(0,t-tGo),r=.5;return v*(u<r?u*u/2/r:u-r/2)};
 const c0=21-D(t1)/sp;                                   // 讓「一張」那一刻剛好送出一張相片；相片間隔 2*sp/v = 1 秒
 const lec=lecturer(),la=tag('你的聲音','blue'),lb=tag('主螢幕的畫面','green'),big=el('say','一直'),g1=tag('沒說話，也在送','hot'),g2=el('alt','<span>主螢幕，最多每秒</span><b style="min-width:0;color:#ffc45a;font-size:84px">1</b><span>張</span>');big.style.fontSize='150px';big.style.color='#ffd45c';
 const doc=el('',`<div style="position:relative;width:1216px;padding:14px;border-radius:30px;background:#fff6e6;box-shadow:0 18px 50px #0007"><div style="position:relative;width:1188px;height:328px;border-radius:18px;overflow:hidden"><img src="img/official_crop.png" style="width:1188px;display:block"><i class=m1></i><i class=m2></i><i class=m3></i></div></div>`);
 const k=1188/1024,mk=(s,x,y,w,hh)=>{const m=doc.querySelector(s);m.style.cssText=`position:absolute;left:${x*k}px;top:${y*k}px;width:${w*k}px;height:${hh*k}px;background:#ffd400;mix-blend-mode:multiply;border-radius:6px;transform-origin:0 50%`;return m};
 const m1=mk('.m1',43,139,381,31),m2=mk('.m2',832,173,104,31),m3=mk('.m3',43,207,172,31);const src=el('src','來源：Opensky 官方文件 SECURITY.md（v0.8.0）');
 const Cm=camera(cam,[[0,[-2.5,3.1,11.6],[-2.5,2.35,0]],[1.9,[-2.4,3.1,11.9],[-2.4,2.35,0]],[3.3,[-.1,3.9,17.6],[.05,2.82,0]],[tK-.2,[0,3.8,17.0],[.1,2.80,0]],[tK+1.0,[-.2,3.6,16.3],[-.1,2.78,0]],[tO-.5,[-.2,3.6,16.1],[-.1,2.78,0]],[tO+.5,[-.1,4.0,17.8],[.05,3.45,0]],[17.1,[-.1,4.0,17.5],[.05,3.42,0]]]);
 return t=>{Cm(t);
  play(h,t,{m:[[0,'wave'],[q('Gemini')-.2,'happy'],[tV-.25,'cheer'],[tS,'happy'],[tG-.1,'idle'],[tK+.1,'idle'],[tH-.15,'hush'],[tM-.1,'shock'],[t1+.15,'sad']],p:[[0,-5.45,0,1.5]],s:1.14});h.tail(t+1);
  play(cub,t,{vis:[tK-.3,99],m:[[0,'idle'],[tK+1.0,'think'],[tE+.1,'shock'],[tO+.1,'happy'],[t1-.1,'shock']],p:[[0,6.9,0,3.3],[tK-.3,6.9,0,3.3],[tK+1.25,.35,0,3.5]],s:.74});
  const s0=back(P(t,.28,.45));at(sg,.55,0,-2.2,Math.max(1.2*s0,.001));sg.rotation.y=.06;sg.rotation.z=.10*Math.exp(-4*Math.max(0,t-.5))*Math.sin((t-.5)*14);
  const d=D(t);B.run(d/1.2);let snap=0;
  const i0=Math.ceil(d/sp+c0-.02-n)+0;                    // 帶上最舊的那一個
  IT.forEach((g,s)=>{let i=s;while(i+n<=d/sp+c0+.0001)i+=n;const x=x0+.12+d-(i-c0)*sp,ph=i%2;
   let kk,X_=x,Y=ph?1.80:1.58+.04*Math.sin(t*5+i),Z=.9;
   if(i<=1){const ts=i?tS:tV;kk=back(P(t,ts,.35));if(!i){const u=io(P(t,ts+.25,.7));X_=mix(-4.15,x,u);Y=mix(2.0,Y,u)+1.25*Math.sin(Math.PI*u);Z=mix(2.6,.9,Math.pow(cl((u-.45)/.55),1.5))}}
   else kk=d>0?back(P(x,x0+.10,.40)):0;
   kk*=1-P(x,2.95,.42);g.visible=kk>.02;at(g,X_,Y,Z,(ph?.54:.42)*Math.max(kk,.001));g.rotation.z=ph?.05*Math.sin(t*4+i):0;
   g.f.set(t>tK?{o:1.1,m:-.4,w:.4,x:1,b:-.3}:{o:1,m:1,w:.7,x:1},t*.6+i*.4);
   if(ph&&(i>1?x>x0+.1&&x<x0+.6:t>tS&&t<tS+.3))snap=1});
  scr.material.emissiveIntensity=.75+1.5*snap*Math.max(0,1-(t<tGo?(t-tS)/.3:((d/sp+c0-21)%2+2)%2/.6));
  const ent=((d/sp+c0-6.2)%1+1)%1,bn=t>tG?Math.exp(-ent*5)*.028:0;o.scale.set(.96*(1+bn),.96*(1-bn),.96*(1+bn));
  la.show(win(t,tV+.02,tGo+.15),150,330);lb.show(win(t,tS+.02,tGo+.3),440,226);
  big.show(win(t,tA-.05,tH-.35),985,84+8*Math.sin(t*5),{s:1+.10*pulse(t,tA+.12,.14)});
  g1.show(P(t,tH+.05,.25),110,70);g2.show(P(t,tM,.25),110,190);
  const kd=io(P(t,tO-.05,.45));doc.show(Math.min(1,kd*1.6),636,70-(1-kd)*420);src.show(P(t,tO+.45,.25),1222,440);
  m1.style.transform=`scaleX(${io(P(t,tO+.45,.5))})`;m2.style.transform=`scaleX(${io(P(t,tM+.15,.3))})`;m3.style.transform=`scaleX(${io(P(t,tM+.42,.5))})`;
  lec(t,t<2.6?0:t<tK?1:t<tH-.3?'x':t<tO?2:0);X.go(t)}}});
