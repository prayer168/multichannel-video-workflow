// Physics self-tests for science animation components (2.47.0).
// Usage: node scripts/build/physics_checks.mjs [path/to/science_components.js]
// Exit code 0 = all PASS. Run after changing any wind / light / shadow / orbit component, and paste the output into the acceptance record.
import { createRequire } from 'module';
import path from 'path';
import { fileURLToPath } from 'url';
const here = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(import.meta.url);
const K = require(process.argv[2] || path.join(here, '../../motion-explainer-workflow/template/science-components/science_components.js'));
let fail = 0; const out = [];
const check = (name, ok, info = '') => { out.push(`${ok ? 'PASS' : 'FAIL'}  ${name}${info ? '  (' + info + ')' : ''}`); if (!ok) fail++; };

// 1. NH high pressure: clockwise outflow. North of H wind blows east; east of H blows south (screen +y); outward component > 0.
{ const f = K.pressureCell(500, 500, 100, true); const n = f(500, 400), e = f(600, 500);
  check('高壓：北側吹向東', n[0] > 0, n.map(v => v.toFixed(2)).join(','));
  check('高壓：東側吹向南（順時針）', e[1] > 0, e.map(v => v.toFixed(2)).join(','));
  check('高壓：向外輻散', n[1] < 0 && e[0] > 0);
  const L = K.pressureCell(500, 500, 100, false); const ln = L(500, 400);
  check('低壓：北側吹向西（逆時針）且向內', ln[0] < 0 && ln[1] > 0); }
// 2. Island obstacle: no flow into the coast (normal component ~0 just outside), null inside, accelerated at the flanks.
{ const S = [500, 700], N = [500, 300], ob = K.islandObstacle(S, N, 0.35); const U = [-100, 0];
  check('島嶼內部不畫氣流', ob(500, 500, ...U) === null);
  const a = 200 * 1.04, b = a * 0.35; let maxN = 0;
  for (let k = 0; k < 36; k++) { const th = k / 36 * 2 * Math.PI, X = Math.cos(th) * 1.001, Y = Math.sin(th) * 1.001; const px = 500 + Y * -b * 0 + X * 0, py = 0; // local frame: u along axis (y), w across (x)
    const u = X * a, w = Y * b; const x = 500 - w * 1, y = 500 + u * -1; // axis from S(bottom) to N(top): ca=0,sa=-1
    const v = ob(x, y, ...U); if (!v) continue; const nu = X / a, nw = Y / b; const nx = -nw, ny = -nu; const nl = Math.hypot(nx, ny);
    maxN = Math.max(maxN, Math.abs((v[0] * nx + v[1] * ny) / nl) / 100); }
  check('氣流沿海岸繞行（法向分量 < 5%）', maxN < 0.05, 'max ' + maxN.toFixed(3)); }
// 3. Terrain flow climbs the windward slope and never enters the ground.
{ const ground = x => 800 - 400 * Math.exp(-(((x - 960) / 300) ** 2)); const f = K.terrainFlow(ground, 800);
  const up = f(700, ground(700) - 20), down = f(1220, ground(1220) - 20);
  check('迎風坡氣流上升（螢幕 vy < 0）', up && up[1] < 0); check('背風坡氣流下降（vy > 0）', down && down[1] > 0);
  check('地面以下不畫氣流', f(960, ground(960) + 5) === null); }
// 4. Flashlight: same flashlight, same distance — lit area grows with tilt, roughly like 1/cos.
{ const c0 = K.flashSetup(0, 0, 0).cells, c30 = K.flashSetup(0, 0, 30).cells, c48 = K.flashSetup(0, 0, 48).cells;
  check('斜射光斑比正射大', c30 > c0 && c48 > c30, `${c0} → ${c30} → ${c48} 格`);
  const r = c48 / c0, ideal = 1 / Math.cos(48 * Math.PI / 180); check('面積比接近 1/cosθ（±25%）', Math.abs(r / ideal - 1) < 0.25, `比 ${r.toFixed(2)}，1/cos=${ideal.toFixed(2)}`);
  const s = K.flashSetup(0, 0, 40); check('光斑在光束前進方向（傾斜往 +x）', s.spot.reduce((a, p) => a + p[0], 0) / s.spot.length > 0);
  check('光源在紙面上方', s.lens[2] > 0); }
// 5. Shadows point away from the sun and get longer as the sun gets lower.
{ check('太陽在右 → 影子在左', K.shadowOffset(100, 60, +1) < 0); check('太陽在左 → 影子在右', K.shadowOffset(100, 60, -1) > 0);
  check('太陽越低影子越長', Math.abs(K.shadowOffset(100, 30, 1)) > Math.abs(K.shadowOffset(100, 70, 1)));
  check('L = h·cotθ', Math.abs(Math.abs(K.shadowOffset(100, 45, 1)) - 100) < 1e-9); }
// 6. Earth lighting faces the sun.
{ const r = K.earthLightBucket(500, 500, 900, 500, 0), l = K.earthLightBucket(500, 500, 100, 500, 0), up = K.earthLightBucket(500, 500, 500, 100, 0);
  check('太陽在右 → 亮面朝右', r.k === 0); check('太陽在左 → 亮面朝左', l.k === 12); check('太陽在上 → 亮面朝上', up.k === 6);
  check('地球在太陽後方 → 亮面朝向觀眾', K.earthLightBucket(500, 300, 500, 500, 1).z === 2); }
console.log(out.join('\n')); console.log(fail ? `\n${fail} FAIL` : '\nALL PASS'); process.exit(fail ? 1 : 0);
