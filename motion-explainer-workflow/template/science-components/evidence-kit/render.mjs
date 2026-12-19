import { createCanvas } from '@napi-rs/canvas';
import { spawn } from 'node:child_process';
import { W, H, registerFonts } from './components.mjs';
// 逐格呼叫 draw(ctx, t)，原始 RGBA 直接送進 ffmpeg；--stills 只輸出指定秒數的靜幀供審查
export async function render(out, dur, fps, draw, { stills = null } = {}) {
  registerFonts();
  const cv = createCanvas(W, H), ctx = cv.getContext('2d');
  if (stills) {
    const fs = await import('node:fs');
    for (const s of stills) { ctx.save(); draw(ctx, s); ctx.restore(); fs.writeFileSync(out.replace(/\.mp4$/, `_t${String(s).replace('.', '_')}.jpg`), cv.toBuffer('image/jpeg', 90)); }
    return;
  }
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${W}x${H}`, '-r', String(fps), '-i', '-',
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const n = Math.round(dur * fps);
  for (let f = 0; f < n; f++) {
    ctx.save(); draw(ctx, f / fps); ctx.restore();
    const buf = Buffer.from(ctx.getImageData(0, 0, W, H).data.buffer);
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
}
