// 證據角標 HUD、資料地圖冷開場、一手證據筆圈：三個元件都寫成「給時間 t 就畫出畫面」的純函式。
// 規格：multichannel-video-workflow/motion-explainer-workflow/references/data-map-and-evidence-hud.md
import { GlobalFonts } from '@napi-rs/canvas';
import { fileURLToPath } from 'node:url';
import path from 'node:path';
import fs from 'node:fs';

const here = path.dirname(fileURLToPath(import.meta.url));
export const W = 1920, H = 1080;

// 字型：先找環境變數 FONT_DIR，再找常見位置。需要 Noto Sans CJK（或 Noto Sans TC）Regular／Medium／Bold。
const FONT_CANDIDATES = {
  NotoTC: ['NotoSansCJK-Regular.ttc', 'NotoSansTC-Regular.otf', 'NotoSansTC-Regular.ttf'],
  NotoTCM: ['NotoSansCJK-Medium.ttc', 'NotoSansTC-Medium.otf', 'NotoSansTC-Medium.ttf'],
  NotoTCB: ['NotoSansCJK-Bold.ttc', 'NotoSansTC-Bold.otf', 'NotoSansTC-Bold.ttf'],
};
const FONT_DIRS = [process.env.FONT_DIR, '/usr/share/fonts/opentype/noto', 'C:/Windows/Fonts',
  process.env.LOCALAPPDATA && path.join(process.env.LOCALAPPDATA, 'Microsoft/Windows/Fonts'), '/Library/Fonts'].filter(Boolean);
export function registerFonts() {
  for (const [alias, names] of Object.entries(FONT_CANDIDATES)) {
    let ok = false;
    for (const d of FONT_DIRS) for (const n of names) { const p = path.join(d, n); if (!ok && fs.existsSync(p)) { GlobalFonts.registerFromPath(p, alias); ok = true; } }
    if (!ok) throw new Error(`找不到字型 ${alias}（${names.join('／')}）；請安裝 Noto Sans TC 或設定 FONT_DIR`);
  }
  const plex = path.join(here, 'node_modules/@fontsource/ibm-plex-mono/files/ibm-plex-mono-latin-500-normal.woff2');
  GlobalFonts.registerFromPath(plex, 'PlexMono');
}

// ---------- 小工具 ----------
export const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const lerp = (a, b, k) => a + (b - a) * k;
export const easeInOut = k => (k = clamp(k), k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2);
export const easeOut = k => 1 - Math.pow(1 - clamp(k), 3);
export const prog = (t, t0, dur) => clamp((t - t0) / dur);

function roundRect(ctx, x, y, w, h, r) {
  ctx.beginPath();
  ctx.moveTo(x + r, y); ctx.lineTo(x + w - r, y); ctx.arcTo(x + w, y, x + w, y + r, r);
  ctx.lineTo(x + w, y + h - r); ctx.arcTo(x + w, y + h, x + w - r, y + h, r);
  ctx.lineTo(x + r, y + h); ctx.arcTo(x, y + h, x, y + h - r, r);
  ctx.lineTo(x, y + r); ctx.arcTo(x, y, x + r, y, r); ctx.closePath();
}

// ---------- 一、EvidenceHUD ----------
export const KIND = {
  real: { color: '#3dffa0', label: '真實影像' },
  data: { color: '#6ab8ff', label: '資料' },
  demo: { color: '#ffcc44', label: '示意' },
};
const F_LABEL = '500 25px NotoTCM', F_ORG = '25px NotoTC', F_REF = '21px PlexMono', F_NOTE = '25px NotoTC';

// 一個 HUD 狀態 = {kind, label?, org, ref, note}。shots = [{t0, ...state}]，依時間切換；換鏡只換字（0.35 秒交叉淡化），外框寬度平滑跟著變。
export function drawEvidenceHUD(ctx, t, { shots, inAt = 0, outAt = Infinity, steps = 0, slot = 'tl+tr' }) {
  const a = easeOut(prog(t, inAt, 0.35)) * (1 - easeOut(prog(t, outAt, 0.35)));
  if (a <= 0) return;
  let i = 0; for (let k = 0; k < shots.length; k++) if (t >= shots[k].t0) i = k;
  const cur = shots[i], prev = shots[Math.max(0, i - 1)];
  const sw = i === 0 ? 1 : easeInOut(prog(t, cur.t0, 0.35));
  const dy = (1 - easeOut(prog(t, inAt, 0.35))) * -4;

  const leftW = s => { ctx.font = F_LABEL; const w1 = ctx.measureText(s.label || KIND[s.kind].label).width; ctx.font = F_ORG; return 18 + 12 + 12 + w1 + 14 + ctx.measureText('｜' + s.org).width + 20; };
  const rightW = s => { ctx.font = F_REF; const w1 = ctx.measureText(s.ref).width; ctx.font = F_NOTE; return 20 + w1 + 12 + ctx.measureText('｜' + s.note).width + 20 + (steps ? 18 + steps * 16 : 0); };

  const h = 48, y = 36 + dy, r = 12;
  ctx.save(); ctx.globalAlpha = a;
  // 左上：性質＋機構
  if (slot.includes('tl')) {
    const w = lerp(leftW(prev), leftW(cur), sw), x = 48;
    panel(ctx, x, y, w, h, r);
    const draw = (s, al) => {
      if (al <= 0) return; ctx.save(); ctx.globalAlpha = a * al;
      const k = KIND[s.kind]; let cx = x + 18;
      ctx.fillStyle = k.color; ctx.shadowColor = k.color; ctx.shadowBlur = 10;
      ctx.beginPath(); ctx.arc(cx + 6, y + h / 2, 6, 0, Math.PI * 2); ctx.fill(); ctx.shadowBlur = 0;
      cx += 24; ctx.textBaseline = 'middle';
      ctx.font = F_LABEL; ctx.fillStyle = '#ffffff'; const lab = s.label || k.label; ctx.fillText(lab, cx, y + h / 2 + 1);
      cx += ctx.measureText(lab).width + 2;
      ctx.font = F_ORG; ctx.fillStyle = '#dde3f5'; ctx.fillText('｜' + s.org, cx, y + h / 2 + 1);
      ctx.restore();
    };
    if (sw < 1 && (prev.kind !== cur.kind || prev.org !== cur.org || prev.label !== cur.label)) { draw(prev, 1 - sw); draw(cur, sw); } else draw(cur, 1);
  }
  // 右上：編號＋說明＋進度點
  if (slot.includes('tr')) {
    const w = lerp(rightW(prev), rightW(cur), sw), x = W - 48 - w;
    panel(ctx, x, y, w, h, r);
    const draw = (s, al) => {
      if (al <= 0) return; ctx.save(); ctx.globalAlpha = a * al; ctx.textBaseline = 'middle';
      let cx = x + 20;
      ctx.font = F_REF; ctx.fillStyle = 'rgba(255,255,255,0.82)'; ctx.fillText(s.ref, cx, y + h / 2 + 1);
      cx += ctx.measureText(s.ref).width + 12;
      ctx.font = F_NOTE; ctx.fillStyle = '#ffffff'; ctx.fillText('｜' + s.note, cx, y + h / 2 + 1);
      ctx.restore();
    };
    if (sw < 1) { draw(prev, 1 - sw); draw(cur, sw); } else draw(cur, 1);
    if (steps) {
      const dx0 = x + w - 20 - (steps - 1) * 16;
      for (let k = 0; k < steps; k++) {
        const on = k === i ? sw : (k === i - 1 ? 1 - sw : 0);
        ctx.fillStyle = `rgba(255,255,255,${0.28 + 0.72 * on})`;
        ctx.beginPath(); ctx.arc(dx0 + k * 16, y + h / 2, 3.2 + 1.6 * on, 0, Math.PI * 2); ctx.fill();
      }
    }
  }
  ctx.restore();
}

function panel(ctx, x, y, w, h, r) {
  ctx.save();
  ctx.shadowColor = 'rgba(0,0,0,0.35)'; ctx.shadowBlur = 18; ctx.shadowOffsetY = 4;
  roundRect(ctx, x, y, w, h, r); ctx.fillStyle = 'rgba(6,8,16,0.55)'; ctx.fill();
  ctx.shadowColor = 'transparent';
  ctx.lineWidth = 1; ctx.strokeStyle = 'rgba(255,255,255,0.22)'; roundRect(ctx, x + 0.5, y + 0.5, w - 1, h - 1, r); ctx.stroke();
  ctx.restore();
}

// 左下資料卡（y < 860，避開字幕帶）：用於「計算／資料」補充，同一套色點語言
export function drawDataCard(ctx, t, { at, out = Infinity, kind = 'data', label, title, lines, x = 48, yBottom = 846 }) {
  const a = easeOut(prog(t, at, 0.45)) * (1 - easeOut(prog(t, out, 0.35)));
  if (a <= 0) return;
  ctx.save(); ctx.globalAlpha = a;
  ctx.font = '500 26px NotoTCM'; const tw = ctx.measureText((label || KIND[kind].label) + '｜' + title).width;
  ctx.font = '600 44px NotoTCB'; let lw = 0; for (const l of lines) lw = Math.max(lw, ctx.measureText(l).width);
  const w = Math.max(tw + 70, lw + 48), h = 64 + lines.length * 58 + 8, y = yBottom - h + (1 - a) * 10;
  panel(ctx, x, y, w, h, 14);
  const k = KIND[kind];
  ctx.fillStyle = k.color; ctx.beginPath(); ctx.arc(x + 26, y + 34, 6, 0, Math.PI * 2); ctx.fill();
  ctx.textBaseline = 'middle'; ctx.font = '500 26px NotoTCM'; ctx.fillStyle = '#dde3f5';
  ctx.fillText((label || k.label) + '｜' + title, x + 42, y + 35);
  ctx.font = '600 44px NotoTCB'; ctx.fillStyle = '#ffffff';
  lines.forEach((l, j) => ctx.fillText(l, x + 24, y + 90 + j * 58));
  ctx.restore();
}

// 右下角小熊掌：104×104、右 28、下 24、不透明度 92%（fixed-settings 第四節）
export function drawPaw(ctx, paw) {
  ctx.save(); ctx.globalAlpha = 0.92; ctx.drawImage(paw, W - 28 - 104, H - 24 - 104, 104, 104); ctx.restore();
}

// ---------- 三、SourcePen：手繪筆跡 ----------
// 以穩定亂數產生帶輕微抖動的橢圓（頭尾超出一點，像真的用筆圈），依進度 k 畫出部分路徑。
function rng(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }
export function penEllipsePath(cx, cy, rx, ry, seed = 1) {
  const r = rng(seed), pts = [], turns = 1.12, n = 140, start = -2.3 + r() * 0.3;
  const wob = [r() * 6, r() * 6, r() * 6], ph = [r() * 6, r() * 6, r() * 6];
  for (let i = 0; i <= n; i++) {
    const u = i / n, th = start + u * turns * Math.PI * 2;
    const grow = 1 + 0.06 * u + 0.012 * Math.sin(th * 3 + ph[0]) * wob[0];
    const tilt = -0.08;
    const ex = Math.cos(th) * rx * grow, ey = Math.sin(th) * ry * (1 + 0.02 * Math.sin(th * 2 + ph[1]) * wob[1]);
    pts.push([cx + ex * Math.cos(tilt) - ey * Math.sin(tilt), cy + ex * Math.sin(tilt) + ey * Math.cos(tilt)]);
  }
  return pts;
}
export function strokePartial(ctx, pts, k, { color = '#ff5a3c', width = 6 } = {}) {
  if (k <= 0) return;
  const m = Math.max(2, Math.floor(pts.length * clamp(k)));
  ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  // 底下一層深色描邊，讓筆跡在白底與深底都清楚
  for (const [c, w] of [['rgba(0,0,0,0.18)', width + 4], [color, width]]) {
    ctx.strokeStyle = c; ctx.lineWidth = w; ctx.beginPath();
    for (let i = 0; i < m; i++) {
      // 筆壓：起筆細、中段粗、收筆細
      const [x, y] = pts[i]; i ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
    }
    ctx.stroke();
  }
  ctx.restore();
}
