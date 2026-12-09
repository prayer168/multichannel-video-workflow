/* Science animation components (2.47.0) — pure functions, return SVG strings or numbers.
 * Browser: <script src="science_components.js"></script> → window.SciKit
 * Node:    const K = require('./science_components.js')
 * Every component is driven by time t (seconds), so frames are reproducible.
 * Proven in 《消失的冬天》(2026-12-09): wind streamlines, island/terrain-following flow, 3D flashlight cone,
 * sun-consistent shadows, sun-lit Earth picker, handwriting + ballpoint pen.
 */
(function (root) {
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const lerp = (a, b, t) => a + (b - a) * t;
  const hash = (a, b) => { let h = (a * 374761393 + b * 668265263) | 0; h = (h ^ (h >>> 13)) * 1274126177 | 0; return ((h ^ (h >>> 16)) >>> 0) / 4294967295; };

  /* ---------- WIND: particles advected through a velocity field, drawn as fading trails ----------
   * field(x,y) -> [vx,vy] px/s (screen, y down) or null where air cannot be drawn (land/obstacle/ground).
   * Never draw wind as straight arrows: wind must curve with the field (rotation, divergence, obstacles, terrain). */
  function windFlow(t, field, o = {}) {
    const n = o.n || 220, P = o.life || 3.2, dt = 1 / 20, L = o.trail || 14, x0 = o.x0 || 0, y0 = o.y0 || 0, w = o.w || 1920, h = o.h || 1080;
    const col = o.col || '#ffffff', sw = o.sw || 2.6, op = o.op || 0.9; let s = '';
    for (let i = 0; i < n; i++) {
      const ph = hash(i, 7) * P, age = (t + ph) % P, cyc = Math.floor((t + ph) / P);
      let x = x0 + hash(i, cyc * 2 + 1) * w, y = y0 + (o.bias ? Math.pow(hash(i, cyc * 2 + 2), o.bias) : hash(i, cyc * 2 + 2)) * h;
      const steps = Math.floor(age / dt), pts = [[x, y]]; let dead = false;
      for (let k = 0; k < steps; k++) { const v = field(x, y); if (!v) { dead = true; break; } x += v[0] * dt; y += v[1] * dt; pts.push([x, y]); if (pts.length > L + 1) pts.shift(); }
      if (pts.length < 3) continue; const life = Math.sin(Math.PI * age / P), fade = dead ? 0.35 : 1, seg = Math.ceil(pts.length / 3);
      for (let g = 0; g < 3; g++) { const q = pts.slice(g * seg, Math.min(pts.length, (g + 1) * seg + 1)); if (q.length < 2) continue;
        s += `<polyline points="${q.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ')}" fill="none" stroke="${col}" stroke-width="${(sw * (0.55 + g * 0.3)).toFixed(2)}" stroke-linecap="round" opacity="${(op * life * fade * [0.18, 0.45, 0.95][g]).toFixed(3)}"/>`; }
      if (!dead) { const [hx, hy] = pts[pts.length - 1]; s += `<circle cx="${hx.toFixed(1)}" cy="${hy.toFixed(1)}" r="${(sw * 0.9).toFixed(1)}" fill="${col}" opacity="${(op * life).toFixed(3)}"/>`; }
    }
    return `<g>${s}</g>`;
  }
  /* Potential flow around an elliptical island. S,N = screen points of the island's two ends; ratio = width/length.
   * Returns f(x,y,ux,uy) -> [vx,vy] tangent to the coast, or null inside the island. */
  function islandObstacle(S, N, ratio) {
    const cx = (S[0] + N[0]) / 2, cy = (S[1] + N[1]) / 2, dx = N[0] - S[0], dy = N[1] - S[1], half = Math.hypot(dx, dy) / 2, a = half * 1.04, b = a * ratio, ca = dx / (2 * half), sa = dy / (2 * half);
    return (x, y, ux, uy) => { const px = x - cx, py = y - cy, u = px * ca + py * sa, w = -px * sa + py * ca, X = u / a, Y = w / b; if (X * X + Y * Y < 1) return null;
      const Uu = (ux * ca + uy * sa) / a, Uw = (-ux * sa + uy * ca) / b, z2r = X * X - Y * Y, z2i = 2 * X * Y, den = z2r * z2r + z2i * z2i;
      const qr = (Uu * z2r + Uw * z2i) / den, qi = (Uw * z2r - Uu * z2i) / den, cr = Uu - qr, ci = -Uw - qi, vu = cr * a, vw = -ci * b;
      return [vu * ca - vw * sa, vu * sa + vw * ca]; };
  }
  /* Northern-hemisphere high pressure: clockwise outflow (screen y down → rotation vector (-dy, dx)). Low pressure: counter-clockwise inflow. */
  function pressureCell(hx, hy, scale, high = true) {
    return (x, y) => { const dx = (x - hx) / scale, dy = (y - hy) / scale, g = Math.exp(-(dx * dx + dy * dy) * 0.35);
      return high ? [(-dy * 0.9 + dx * 0.55) * g, (dx * 0.9 + dy * 0.55) * g] : [(dy * 0.9 - dx * 0.55) * g, (-dx * 0.9 - dy * 0.55) * g]; };
  }
  /* Terrain-following flow over a cross-section. ground(x) = screen y of the surface; gy = sea level y; D = decay height (px). */
  function terrainFlow(ground, gy, speed = 190, D = 330) {
    const T = x => gy - ground(x);
    return (x, y) => { if (y > ground(x) - 3) return null; const hy = gy - y; let h0 = hy; for (let k = 0; k < 5; k++) h0 = Math.max(0, hy - T(x) * Math.exp(-h0 / D));
      const e = Math.exp(-h0 / D), dT = (T(x + 6) - T(x - 6)) / 12, vy = -dT * e, m = Math.hypot(1, vy); return [speed / m * (1 + 0.25 * e), speed * vy / m * (1 + 0.25 * e)]; };
  }

  /* ---------- LIGHT: 3D flashlight cone on paper (world cm, z up) ---------- */
  const V = { add: (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]], sub: (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], mul: (a, k) => [a[0] * k, a[1] * k, a[2] * k],
    dot: (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], cross: (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]] };
  V.norm = a => V.mul(a, 1 / Math.hypot(...a));
  function camera(pos, target, f, cx, cy) { const fw = V.norm(V.sub(target, pos)), rt = V.norm(V.cross(fw, [0, 0, 1])), up = V.cross(rt, fw);
    return P => { const d = V.sub(P, pos), z = V.dot(d, fw); return [cx + f * V.dot(d, rt) / z, cy - f * V.dot(d, up) / z]; }; }
  function inPoly(x, y, poly) { let c = false; for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) { const [xi, yi] = poly[i], [xj, yj] = poly[j]; if (((yi > y) != (yj > y)) && (x < (xj - xi) * (y - yi) / (yj - yi) + xi)) c = !c; } return c; }
  /* Flashlight aimed at (ax,ay,0), tilt deg from vertical, lens-to-aim distance D (keep D fixed when comparing!), cone half-angle al.
   * Returns lens ring, spot polygon (cone ∩ paper) and the number of 1 cm cells lit. */
  function flashSetup(ax, ay, tilt, D = 22, al = 11, lensR = 2.4) {
    const th = tilt * Math.PI / 180, dir = V.norm([Math.sin(th), 0, -Math.cos(th)]), A = [ax, ay, 0], lens = V.sub(A, V.mul(dir, D));
    const apex = V.sub(lens, V.mul(dir, lensR / Math.tan(al * Math.PI / 180))), u = V.norm(V.cross(dir, [0, 1, 0])), w = V.cross(dir, u), ca = Math.cos(al * Math.PI / 180), sa = Math.sin(al * Math.PI / 180);
    const spot = [], ring = [];
    for (let i = 0; i < 72; i++) { const f = i / 72 * 2 * Math.PI, rd = V.add(V.mul(dir, ca), V.add(V.mul(u, sa * Math.cos(f)), V.mul(w, sa * Math.sin(f)))), s = -apex[2] / rd[2];
      spot.push(V.add(apex, V.mul(rd, s))); ring.push(V.add(lens, V.add(V.mul(u, lensR * Math.cos(f)), V.mul(w, lensR * Math.sin(f))))); }
    let cells = 0; const sp2 = spot.map(p => [p[0], p[1]]); for (let gx = -60; gx < 60; gx++) for (let gy = -40; gy < 40; gy++) if (inPoly(gx + .5, gy + .5, sp2)) cells++;
    return { dir, lens, spot, ring, cells, tilt };
  }

  /* ---------- SHADOWS & SUN ---------- */
  /* Shadow of a point at height h (px) on flat ground in a side view: offset along the ground away from the sun.
   * sunSide = +1 if the sun is to the right of the object, -1 if left. elevDeg = sun elevation. */
  const shadowOffset = (h, elevDeg, sunSide) => -sunSide * h / Math.tan(elevDeg * Math.PI / 180);
  /* Pick a sun-lit Earth sprite: light angle (deg, 0 = from screen right, 90 = from top) and depth bucket.
   * zs > 0: sun nearer the camera than Earth (Earth behind the sun on the orbit) → lit side faces viewer. */
  function earthLightBucket(ex, ey, sx, sy, zs = 0, step = 15) { const ph = Math.atan2(-(sy - ey), sx - ex) * 180 / Math.PI;
    return { k: ((Math.round(ph / step) % (360 / step)) + 360 / step) % (360 / step), z: zs > 0.33 ? 2 : zs < -0.33 ? 0 : 1, angle: ph }; }

  /* ---------- HANDWRITING & PEN (diaries, logs, checklists) ---------- */
  const hand = (x, y, size, txt, o = {}) => `<text x="${x}" y="${y}" font-family="${o.font || 'WenKai'}" font-size="${size}" fill="${o.fill || '#1f3f8a'}" opacity="${o.op === undefined ? 1 : o.op}" text-anchor="${o.anchor || 'start'}">${txt}</text>`;
  /* Text that appears character by character from time st at rate cps; returns {svg, tip:[x,y]|null} for placing the pen. */
  function writeText(t, st, x, y, size, txt, cps = 15, o = {}) { const n = Math.floor(clamp((t - st) * cps / txt.length) * txt.length); if (n <= 0) return { svg: '', tip: null };
    return { svg: hand(x, y, size, txt.slice(0, n), o), tip: n < txt.length ? [x + n * size * 0.56, y - size * 0.2] : null }; }
  /* Hand-drawn circle/ellipse that grows with progress p (0..1). */
  function penLoop(cx, cy, rx, ry, p, col = '#c8361f', sw = 5) { const N = Math.floor(80 * clamp(p)); let d = '', tip = null;
    for (let i = 0; i <= N; i++) { const a = -Math.PI / 2 + i / 80 * 2.1 * Math.PI, wob = 1 + 0.03 * Math.sin(i * .7), X = cx + Math.cos(a) * rx * wob, Y = cy + Math.sin(a) * ry * wob; d += (i ? 'L' : 'M') + X.toFixed(1) + ' ' + Y.toFixed(1); if (i === N && p < 1) tip = [X, Y]; }
    return { svg: N ? `<path d="${d}" stroke="${col}" stroke-width="${sw}" fill="none" stroke-linecap="round" opacity=".9"/>` : '', tip }; }
  const ballpoint = (x, y, ang = -35) => `<g transform="translate(${x} ${y}) rotate(${ang})"><polygon points="0,0 10,-4 10,4" fill="#c9c9c9"/><polygon points="0,0 4,-1.5 4,1.5" fill="#1f3f8a"/><rect x="10" y="-7" width="34" height="14" rx="3" fill="#2a3d7a"/><rect x="44" y="-8" width="150" height="16" rx="7" fill="#f2f4f7"/><rect x="60" y="-10" width="70" height="4" rx="2" fill="#2a3d7a"/><rect x="190" y="-6" width="16" height="12" rx="4" fill="#2a3d7a"/></g>`;

  const K = { clamp, lerp, hash, windFlow, islandObstacle, pressureCell, terrainFlow, V, camera, inPoly, flashSetup, shadowOffset, earthLightBucket, hand, writeText, penLoop, ballpoint };
  if (typeof module !== 'undefined' && module.exports) module.exports = K; else root.SciKit = K;
})(typeof window !== 'undefined' ? window : globalThis);
