// 樣片 1：證據角標 HUD（真實 NASA/SDO 影像，近日點 → 遠日點）
import { loadImage } from '@napi-rs/canvas';
import { W, H, drawEvidenceHUD, drawDataCard, drawPaw, easeInOut, prog, lerp } from '../components.mjs';
import { render } from '../render.mjs';
const A = (process.env.ASSETS || './assets') + '/';
const sunJan = await loadImage(A + 'sdo_20200105_2048.png');            // 太陽圓心 (1024,1024)，半徑 967
const sunJul = await loadImage(A + 'SDO_HMI_20200704_遠日點.jpg');       // 圓心 (685.5,686.5)，半徑 626.5
const paw = await loadImage(A + '小熊掌_原檔.png');

function sun(ctx, img, cx, cy, r, D, ox, oy, alpha) {
  const s = D / (2 * r);
  ctx.save(); ctx.globalAlpha = alpha;
  ctx.beginPath(); ctx.arc(W / 2 + ox, H / 2 + oy, D / 2 * 1.012, 0, Math.PI * 2); ctx.clip();   // 只留日面，去掉擷取邊框殘線
  ctx.drawImage(img, W / 2 + ox - cx * s, H / 2 + oy - cy * s, img.width * s, img.height * s);
  ctx.restore();
}
const DUR = 10;
function draw(ctx, t) {
  ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  // 慢推：兩鏡各自緩慢放大，0.6 秒交叉淡化；不加光暈、不改色，保留原始影像
  // 兩張照片的比例尺未確認（素材授權.md），所以兩鏡用同一個畫面直徑，不拿照片比大小；大小差異交給右下的計算卡
  const k = easeInOut(t / DUR), D = lerp(750, 800, k), ox = lerp(6, -6, k), oy = -75, x = easeInOut(prog(t, 5.0, 0.7));
  if (x < 1) sun(ctx, sunJan, 1024, 1024, 967, D, ox, oy, 1);
  if (x > 0) sun(ctx, sunJul, 685.5, 686.5, 626.5, D, ox, oy, x);
  drawEvidenceHUD(ctx, t, {
    inAt: 0.35, steps: 2,
    shots: [
      { t0: 0, kind: 'real', org: 'NASA／SDO／HMI', ref: 'HMI 2020-01-05', note: '地球最靠近太陽那天' },
      { t0: 5.15, kind: 'real', org: 'NASA／SDO／HMI', ref: 'HMI 2020-07-04', note: '地球離太陽最遠那天' },
    ],
  });
  drawDataCard(ctx, t, { at: 6.9, kind: 'data', label: '計算', title: '依地球軌道推算的視直徑', lines: ['1 月　32.5′', '7 月　31.5′'] });
  drawPaw(ctx, paw);
  const fo = prog(t, DUR - 0.35, 0.35); if (fo > 0) { ctx.fillStyle = `rgba(0,0,0,${fo})`; ctx.fillRect(0, 0, W, H); }
}
const stills = process.argv.includes('--stills') ? [5.35, 8.5] : null;
await render((process.env.OUT || './out') + '/樣片1_證據角標.mp4', DUR, 30, draw, { stills });
