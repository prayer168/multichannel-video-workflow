// 每幕一個函式：先建立元件並用 q('旁白裡的詞') 取得落點秒數，再回傳 t => 更新畫面。
// 版面：x -6～6、y -2.2～3；右下角 x>4 且 y<-1.1 留給黑熊老師；左半放真實截圖、右半放動畫元件最穩。
import*as K from'./kit.js';import{ext,T,V,cl,mix,P,io,out,back,pulse,COL,hx,ev,hit,burst,card,shot,key,aicore,toggle,padlock,shield,link,phone,q,e,badge,source,camera,stream,hring,bg,S,pl}from'./kit.js';
const SC={};
SC.S01=async()=>{bg(.5);badge('第 1 件','這一幕的標題',.35);source('來源名稱〈頁面標題〉｜YYYY-MM-DD 擷取',1);
  const a=q('旁白關鍵詞'),b=q('另一個詞');                       // 詞必須出現在本幕旁白，否則直接報錯
  const page=await shot('圖片檔名不含副檔名',{w:6.2,reveal:.6,marks:[{t:a,d:1,r:[100,200,400,30]}]}); // r＝原圖像素 x,y,寬,高
  const box=card({w:3.4,h:1,icon:'ok',text:'短標籤',col:COL.g,size:84});
  hit(b,V(3,.6,1),COL.g,5,{s:.5,snd:'ok',spark:true});          // 衝擊波＋地面漣漪＋鏡頭震動＋音效
  camera([[0,[-.6,.5,11.4],[0,.1,0]],[b,[.8,.5,10.6],[.2,.1,0]],[40,[0,.5,10.4],[.2,.1,0]]]);
  return t=>{e(page,t,{a:.5,p:[-2.9,.6,0],from:[-8,1,-9],r:[0,.2,0],d:1});page.draw(t);e(box,t,{a:b,p:[3,.6,1],spin:4})}};
export default SC;
