// 進入點：網址 #S01 選幕。setT(t) 畫出該幕第 t 秒，EV 是音效事件表。
import TL from'./tl.json';import*as K from'./kit.js';import SC from'./scenes.js';
const id=location.hash.slice(1),L=TL[id];K.setLines(L.lines);K.FX.end=L.dur;if(id==Object.keys(TL).pop())K.FX.close=false;
window.ready=(async()=>{for(const s of['900 40px "Noto Sans CJK TC"','900 40px "Noto Sans TC"'])await document.fonts.load(s,'繁體中文');const u=await SC[id]();window.setT=t=>K.frame(t,u);window.EV=K.EV;return true})();window.ready.catch(e=>console.log('FAIL',e.stack));
