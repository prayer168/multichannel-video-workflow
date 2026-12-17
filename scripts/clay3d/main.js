import{R}from'./lib.js';import*as K from'./kit2.js';
// 每幕寫在 scenes.js：SC.S01={r:[起秒,迄秒],f(){…回傳 t=>畫第 t 秒}}
import s from'./scenes.js';const SC={...s};window.SCENES=Object.fromEntries(Object.entries(SC).map(([k,v])=>[k,v.r]));
const id=location.hash.slice(1);window.ready=(async()=>{for(const w of[700,900])await document.fonts.load(w+' 40px "NotoTCsub"','繁體中文').catch(()=>0);if(!SC[id])return 1;K.range(...SC[id].r);await K.loadBear();window.setT=SC[id].f();return 1})();window.ready.catch(e=>console.log('FAIL',id,e.stack));
window.mute=()=>{R.render=()=>{}};
