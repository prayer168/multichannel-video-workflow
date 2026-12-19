// 樣片 3：一手證據直出＋筆圈（中央氣象署〈氣候月平均〉官方頁面截圖）
// 截圖已用程式去除滑鼠游標（只補頁首藍底與上方白底，表格數字未動），修改紀錄寫在 sources.json
import { loadImage } from '@napi-rs/canvas';
import { W, H, drawEvidenceHUD, drawPaw, penEllipsePath, strokePartial, easeInOut, easeOut, prog, lerp } from '../components.mjs';
import { render } from '../render.mjs';
const page = await loadImage((process.env.ASSETS || './assets') + '/cwa_monthlymean_nocursor.png');   // 1568×716
const paw = await loadImage((process.env.ASSETS || './assets') + '/小熊掌_原檔.png');

// 影像座標（量自原圖）：臺北列 y 463–496；一月 16.4 中心 (328,479)；七月 29.9 中心 (769.5,479)
const ROW = [463, 496], JAN = [328, 479], JUL = [769.5, 479];
const S0 = 1500 / page.width, S1 = S0 * 1.6;
const F0 = [page.width / 2, page.height / 2], F1 = [(JAN[0] + JUL[0]) / 2, 479];
const P0 = [W / 2, H / 2 - 10], P1 = [W / 2, 470];

function camera(t) {
  const k = easeInOut(prog(t, 1.0, 1.7));
  const s = Math.exp(lerp(Math.log(S0), Math.log(S1), k));
  const F = [lerp(F0[0], F1[0], k), lerp(F0[1], F1[1], k)], P = [lerp(P0[0], P1[0], k), lerp(P0[1], P1[1], k)];
  const drift = 1 + 0.012 * easeInOut(prog(t, 2.7, 5.3));          // 停住後仍有極慢推近，畫面不死
  return { s: s * drift, F, P, k };
}
const toScr = (c, [x, y]) => [c.P[0] + (x - c.F[0]) * c.s, c.P[1] + (y - c.F[1]) * c.s];

function tag(ctx, x, y, text, a, color) {
  if (a <= 0) return;
  ctx.save(); ctx.globalAlpha = a; ctx.font = '700 40px NotoTCB';
  const w = ctx.measureText(text).width + 40, h = 62, yy = y + (1 - a) * 8;
  ctx.shadowColor = 'rgba(0,0,0,0.35)'; ctx.shadowBlur = 16; ctx.shadowOffsetY = 4;
  ctx.fillStyle = 'rgba(6,8,16,0.86)'; ctx.beginPath(); ctx.roundRect(x - w / 2, yy, w, h, 12); ctx.fill();
  ctx.shadowColor = 'transparent'; ctx.fillStyle = color; ctx.fillRect(x - w / 2 + 14, yy + 16, 4, h - 32);
  ctx.fillStyle = '#ffffff'; ctx.textBaseline = 'middle'; ctx.fillText(text, x - w / 2 + 28, yy + h / 2 + 1);
  ctx.restore();
}

const DUR = 8;
function draw(ctx, t) {
  const bg = ctx.createRadialGradient(W / 2, H / 2, 100, W / 2, H / 2, 1200);
  bg.addColorStop(0, '#141a2a'); bg.addColorStop(1, '#060810');
  ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H);
  const c = camera(t), ain = easeOut(prog(t, 0, 0.6));

  // 頁面像一張放在桌上的文件：圓角＋柔和陰影，進場時微微浮起
  const [x0, y0] = toScr(c, [0, 0]), w = page.width * c.s, h = page.height * c.s, lift = (1 - ain) * 24;
  ctx.save(); ctx.globalAlpha = ain;
  ctx.shadowColor = 'rgba(0,0,0,0.55)'; ctx.shadowBlur = 50; ctx.shadowOffsetY = 18;
  ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.roundRect(x0, y0 + lift, w, h, 10 * c.s / S0); ctx.fill();
  ctx.shadowColor = 'transparent';
  ctx.save(); ctx.beginPath(); ctx.roundRect(x0, y0 + lift, w, h, 10 * c.s / S0); ctx.clip();
  ctx.drawImage(page, x0, y0 + lift, w, h); ctx.restore();
  ctx.restore();

  // 聚光：臺北列以外壓暗（上下各一塊，邊緣 28 px 漸層）
  const kd = easeInOut(prog(t, 2.0, 0.8)) * 0.58;
  if (kd > 0) {
    const yTop = toScr(c, [0, ROW[0]])[1] - 6, yBot = toScr(c, [0, ROW[1]])[1] + 6, f = 28;
    let g = ctx.createLinearGradient(0, yTop - f, 0, yTop); g.addColorStop(0, `rgba(6,8,16,${kd})`); g.addColorStop(1, 'rgba(6,8,16,0)');
    ctx.fillStyle = `rgba(6,8,16,${kd})`; ctx.fillRect(0, 0, W, yTop - f); ctx.fillStyle = g; ctx.fillRect(0, yTop - f, W, f);
    g = ctx.createLinearGradient(0, yBot, 0, yBot + f); g.addColorStop(0, 'rgba(6,8,16,0)'); g.addColorStop(1, `rgba(6,8,16,${kd})`);
    ctx.fillStyle = g; ctx.fillRect(0, yBot, W, f); ctx.fillStyle = `rgba(6,8,16,${kd})`; ctx.fillRect(0, yBot + f, W, H - yBot - f);
  }

  // 筆圈：旁白念到「一月」「七月」時各畫一圈（0.8 秒畫完），筆跡跟著畫面縮放
  const jan = toScr(c, JAN), jul = toScr(c, JUL);
  strokePartial(ctx, penEllipsePath(jan[0], jan[1], 46 * c.s, 27 * c.s, 7), easeInOut(prog(t, 2.75, 0.8)), { width: 7 });
  strokePartial(ctx, penEllipsePath(jul[0], jul[1], 46 * c.s, 27 * c.s, 13), easeInOut(prog(t, 4.15, 0.8)), { width: 7 });
  const yTag = toScr(c, [0, ROW[1]])[1] + 64;
  tag(ctx, jan[0], yTag, '1 月　16.4°C', easeOut(prog(t, 3.35, 0.45)), '#6ab8ff');
  tag(ctx, jul[0], yTag, '7 月　29.9°C', easeOut(prog(t, 4.75, 0.45)), '#ff5a3c');

  // 兩圈之間的括號與差值（29.9 − 16.4 = 13.5，由表中兩數直接相減）
  const kb = easeInOut(prog(t, 5.5, 0.7));
  if (kb > 0) {
    const yb = toScr(c, [0, ROW[0]])[1] - 70, xa = jan[0], xb = lerp(jan[0], jul[0], kb);
    ctx.save(); ctx.strokeStyle = '#ffcc44'; ctx.lineWidth = 4; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(xa, yb + 26); ctx.lineTo(xa, yb); ctx.lineTo(xb, yb); if (kb > 0.98) ctx.lineTo(xb, yb + 26); ctx.stroke();
    const ta = easeOut(prog(t, 6.0, 0.4));
    if (ta > 0) {
      ctx.globalAlpha = ta; ctx.font = '700 46px NotoTCB'; const s = '相差 13.5°C', sw = ctx.measureText(s).width;
      ctx.fillStyle = 'rgba(6,8,16,0.9)'; ctx.beginPath(); ctx.roundRect((xa + jul[0]) / 2 - sw / 2 - 22, yb - 40, sw + 44, 70, 14); ctx.fill();
      ctx.fillStyle = '#ffcc44'; ctx.textBaseline = 'middle'; ctx.fillText(s, (xa + jul[0]) / 2 - sw / 2, yb - 4);
    }
    ctx.restore();
  }

  drawEvidenceHUD(ctx, t, {
    inAt: 0.3,
    shots: [{ t0: 0, kind: 'data', org: '中央氣象署', ref: 'CWA 氣候月平均', note: '臺北 1991–2020 平均' }],
  });
  drawPaw(ctx, paw);
  const fo = prog(t, DUR - 0.35, 0.35); if (fo > 0) { ctx.fillStyle = `rgba(0,0,0,${fo})`; ctx.fillRect(0, 0, W, H); }
}
const stills = process.argv.includes('--stills') ? [0.9, 3.9, 7.0] : null;
await render((process.env.OUT || './out') + '/樣片3_一手證據筆圈.mp4', DUR, 30, draw, { stills });
