// 樣片 2：資料地圖冷開場（overlay 版型）——把真實大小的臺灣搬到澳洲上
// 資料：Natural Earth 1:50m（公有領域，經 world-atlas 套件）；面積在球面上依輪廓計算；等面積方位投影，搬移時重新投影，不失真
import { loadImage } from '@napi-rs/canvas';
import { createRequire } from 'node:module';
import * as d3 from 'd3-geo';
import { W, H, drawEvidenceHUD, drawPaw, easeInOut, easeOut, prog, lerp, clamp } from '../components.mjs';
import { render } from '../render.mjs';
const require = createRequire(import.meta.url);
const topo = require('topojson-client');
const world = require('world-atlas/countries-50m.json');
const countries = topo.feature(world, world.objects.countries).features;
const borders = topo.mesh(world, world.objects.countries, (a, b) => a !== b);
const land = topo.merge(world, world.objects.countries.geometries);
const TW = countries.find(f => f.id === '158'), AU = countries.find(f => f.id === '036');
const R = 6371.0088;
const areaTW = d3.geoArea(TW) * R * R, areaAU = d3.geoArea(AU) * R * R, ratio = areaAU / areaTW;   // ≈ 214
const cTW = d3.geoCentroid(TW), cAU = d3.geoCentroid(AU);
const paw = await loadImage((process.env.ASSETS || './assets') + '/小熊掌_原檔.png');
const grat = d3.geoGraticule10();

// 攝影機關鍵格：中心經緯度與投影比例（比例尺用對數內插，推拉才會等速）
const CAM = [
  { t: 0.0, c: [120.95, 23.75], s: 5600 },
  { t: 1.3, c: [120.95, 23.75], s: 5200 },
  { t: 4.2, c: [128.0, -9.0], s: 760 },
  { t: 5.8, c: [133.0, -24.5], s: 1080 },
  { t: 99, c: [133.0, -24.5], s: 1120 },
];
function cam(t) {
  let i = 0; while (t > CAM[i + 1].t) i++;
  const A = CAM[i], B = CAM[i + 1], k = i === 3 ? clamp((t - A.t) / 2.2) : easeInOut((t - A.t) / (B.t - A.t));
  const c = d3.geoInterpolate(A.c, B.c)(k);
  return { c, s: Math.exp(lerp(Math.log(A.s), Math.log(B.s), k)) };
}
const projAt = (c, s, tx = W / 2, ty = H / 2 - 30) => d3.geoAzimuthalEqualArea().rotate([-c[0], -c[1]]).scale(s).translate([tx, ty]).clipAngle(100).precision(0.3);

function partialStroke(ctx, pathFn, feature, k, color, width) {
  // 用虛線長度做「沿海岸線描出」的效果
  ctx.save(); ctx.beginPath(); pathFn(feature);
  ctx.setLineDash([k * 6000, 6000]); ctx.strokeStyle = color; ctx.lineWidth = width; ctx.shadowColor = color; ctx.shadowBlur = 14; ctx.stroke(); ctx.restore();
}

const DUR = 8;
function draw(ctx, t) {
  const { c, s } = cam(t), proj = projAt(c, s), path = d3.geoPath(proj, ctx);
  // 海：深色徑向漸層＋暗角
  const g = ctx.createRadialGradient(W / 2, H / 2 - 60, 80, W / 2, H / 2, 1250);
  g.addColorStop(0, '#0d1d33'); g.addColorStop(0.6, '#081222'); g.addColorStop(1, '#03060c');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.beginPath(); path(grat); ctx.strokeStyle = 'rgba(106,184,255,0.07)'; ctx.lineWidth = 1; ctx.stroke();
  // 陸地、國界、海岸
  ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.55)'; ctx.shadowBlur = 24;
  ctx.beginPath(); path(land); ctx.fillStyle = '#1a2436'; ctx.fill(); ctx.restore();
  ctx.beginPath(); path(borders); ctx.strokeStyle = 'rgba(255,255,255,0.08)'; ctx.lineWidth = 1; ctx.stroke();
  ctx.beginPath(); path(land); ctx.strokeStyle = 'rgba(170,200,240,0.32)'; ctx.lineWidth = 1.1; ctx.stroke();

  // 臺灣：綠色描邊
  const kTW = easeOut(prog(t, 0.25, 0.9));
  ctx.save(); ctx.globalAlpha = 1; ctx.beginPath(); path(TW); ctx.fillStyle = `rgba(61,255,160,${0.18 * kTW})`; ctx.fill(); ctx.restore();
  partialStroke(ctx, path, TW, kTW, '#3dffa0', 2.6);

  // 臺灣標籤（近景時）
  const la = easeOut(prog(t, 0.8, 0.4)) * (1 - easeOut(prog(t, 1.5, 0.5)));
  if (la > 0) {
    const [x, y] = proj(cTW);
    ctx.save(); ctx.globalAlpha = la; ctx.textBaseline = 'alphabetic';
    ctx.font = '700 46px NotoTCB'; ctx.fillStyle = '#ffffff'; ctx.fillText('臺灣', x + 230, y - 10);
    ctx.font = '28px NotoTC'; ctx.fillStyle = '#dde3f5'; ctx.fillText(`約 ${(areaTW / 1e4).toFixed(1)} 萬 km²`, x + 230, y + 34);
    ctx.strokeStyle = 'rgba(255,255,255,0.5)'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(x + 70, y); ctx.lineTo(x + 214, y - 2); ctx.stroke();
    ctx.restore();
  }

  // 澳洲：藍色描邊與填色
  const kAU = easeOut(prog(t, 4.0, 1.1));
  if (kAU > 0) {
    ctx.beginPath(); path(AU); ctx.fillStyle = `rgba(106,184,255,${0.14 * kAU})`; ctx.fill();
    partialStroke(ctx, path, AU, kAU, '#6ab8ff', 2.4);
  }

  // 臺灣分身：沿大圓從臺灣飛到澳洲中心，每一格都在當下位置重新做等面積投影，所以大小永遠是真實比例
  const kc = easeInOut(prog(t, 1.9, 2.4));
  if (t >= 1.9) {
    const p = d3.geoInterpolate(cTW, cAU)(kc), [px, py] = proj(p);
    const cp = projAt(cTW, s, px, py), cpath = d3.geoPath(cp, ctx);
    ctx.save(); ctx.translate(0, 0);
    ctx.shadowColor = 'rgba(255,204,68,0.8)'; ctx.shadowBlur = 18 + 10 * (1 - kc);
    ctx.beginPath(); cpath(TW); ctx.fillStyle = 'rgba(255,204,68,0.55)'; ctx.fill();
    ctx.shadowBlur = 0; ctx.strokeStyle = '#ffcc44'; ctx.lineWidth = 2; ctx.stroke();
    ctx.restore();
  }

  // 大數字：約 214 個臺灣
  const kn = prog(t, 5.0, 1.6);
  if (kn > 0) {
    const n = Math.round(lerp(1, ratio, easeOut(kn))), a = easeOut(prog(t, 5.0, 0.4));
    const x = 1372, y = 520;
    ctx.save(); ctx.globalAlpha = a; ctx.textBaseline = 'alphabetic';
    ctx.font = '500 34px NotoTCM'; ctx.fillStyle = '#dde3f5'; ctx.fillText('澳洲面積約等於', x, y - 128);
    ctx.font = '700 150px NotoTCB'; ctx.fillStyle = '#ffffff'; ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 20;
    ctx.fillText(String(n), x - 6, y + 26); const nw = ctx.measureText(String(Math.round(ratio))).width;
    ctx.shadowBlur = 0; ctx.font = '700 52px NotoTCB'; ctx.fillStyle = '#ffcc44'; ctx.fillText('個臺灣', x + nw + 8, y + 20);
    ctx.restore();
  }

  // 比例尺（左下，y < 860）：方位等面積投影在中心附近 1 px ≈ R/s 公里
  const sa = easeOut(prog(t, 4.6, 0.5));
  if (sa > 0) {
    const km = 1000, px = km * s / R, x0 = 64, y0 = 820;
    ctx.save(); ctx.globalAlpha = sa; ctx.strokeStyle = '#dde3f5'; ctx.lineWidth = 3; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x0 + px, y0); ctx.moveTo(x0, y0 - 9); ctx.lineTo(x0, y0 + 9); ctx.moveTo(x0 + px, y0 - 9); ctx.lineTo(x0 + px, y0 + 9); ctx.stroke();
    ctx.font = '22px PlexMono'; ctx.fillStyle = '#dde3f5'; ctx.fillText('1000 km', x0, y0 - 18); ctx.restore();
  }

  drawEvidenceHUD(ctx, t, {
    inAt: 0.3,
    shots: [{ t0: 0, kind: 'data', org: 'Natural Earth 1:50m', ref: 'EQUAL-AREA', note: '面積依輪廓在球面上計算' }],
  });
  drawPaw(ctx, paw);
  const fo = prog(t, DUR - 0.35, 0.35); if (fo > 0) { ctx.fillStyle = `rgba(0,0,0,${fo})`; ctx.fillRect(0, 0, W, H); }
}
console.log('area TW', areaTW.toFixed(0), 'AU', areaAU.toFixed(0), 'ratio', ratio.toFixed(1));
const stills = process.argv.includes('--stills') ? [1.1, 3.2, 7.0] : null;
await render((process.env.OUT || './out') + '/樣片2_資料地圖冷開場.mp4', DUR, 30, draw, { stills });
