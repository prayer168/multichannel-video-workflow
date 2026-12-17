// 複製成專案的 scenes.js。時間一律用 q('旁白裡的詞') 取得，不寫死秒數；詞不在這一幕的旁白裡會直接報錯。
import*as K from'./kit2.js';const{studio,camera,pouch,iron,oxy,cub,play,circle,tag,say,badge,show,win,P,back,q}=K;const SC={};export default SC;
SC.S01={r:[4,12.2],f(){                                   // r：這一幕的起迄秒，首尾相接、不留空
  const X=studio(),{S,cam}=X;                              // 布景：曲面背景＋地板＋柔光；sky/low/floor 換色
  const hero=pouch(S),pal=iron(S),air=[...Array(6)].map(()=>oxy(S,.3)),kid=cub(S);
  const a=q('每次寒流'),b=q('第一個動作'),c=q('夾在手心');   // 換成自己旁白的詞
  const t1=tag('角色先演，字只補重點','hot'),cry=say('好冷！');
  const C=camera(cam,[[4,[0,2.6,11],[0,1.8,0]],[b,[-.4,2.4,9],[0,1.7,0]],[12.2,[.4,2.3,8],[.2,1.7,0]]]);
  return t=>{C(t);
    play(hero,t,{m:[[0,'wave'],[a,'cold'],[b,'shock'],[c,'happy']],p:[[a,-5,0,0],[a+1.2,-1.6,0,0]]});hero.heat(P(t,c,1.5),t);   // m 情緒 p 走位
    play(pal,t,{m:[[0,'idle'],[b,'think'],[c,'cheer']],p:[[0,2.2,0,-.4]],s:.8});play(kid,t,{m:[[0,'wave'],[c,'dance']],p:[[0,4.4,0,-.8]],s:.8});
    circle(air,t,back(P(t,c,.5)),-1.6,1.9,0);
    cry.show(win(t,a+.2,b),420,170);t1.show(win(t,c,12.2),110,90);X.go(t)}}};
