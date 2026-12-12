// Render film.html frame by frame with Playwright.
//   node render.js stills <outdir> 1.0 5.2 9.0      -> PNG stills
//   node render.js video  <out.mp4> [fps] [start] [end] -> silent H.264 video
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');

(async () => {
  const [mode, out, ...rest] = process.argv.slice(2);
  const browser = await chromium.launch({ args: ['--allow-file-access-from-files', '--disable-web-security'] });
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  page.on('console', m => { if (m.type() === 'error') console.error('[page]', m.text()); });
  page.on('pageerror', e => console.error('[pageerror]', e.message));
  const url = 'file://' + path.resolve(__dirname, 'film.html') + '?render=1';
  await page.goto(url);
  await page.evaluate(() => window.ready);

  const grab = async (t, type = 'image/png', q) => {
    const b64 = await page.evaluate(([t, type, q]) => { window.render(t); return document.getElementById('c').toDataURL(type, q).split(',')[1]; }, [t, type, q]);
    return Buffer.from(b64, 'base64');
  };

  if (mode === 'stills') {
    fs.mkdirSync(out, { recursive: true });
    for (const s of rest) { fs.writeFileSync(path.join(out, `t_${s}.png`), await grab(parseFloat(s))); }
  } else {
    const fps = parseFloat(rest[0] || 30), start = parseFloat(rest[1] || 0);
    const end = parseFloat(rest[2] || await page.evaluate(() => window.DUR));
    const n = Math.round((end - start) * fps);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
    const t0 = Date.now();
    for (let i = 0; i < n; i++) {
      const buf = await grab(start + i / fps, 'image/jpeg', 0.95);
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if (i % 60 === 0) process.stderr.write(`frame ${i}/${n}  ${((Date.now() - t0) / 1000).toFixed(0)}s\n`);
    }
    ff.stdin.end();
    await new Promise(r => ff.on('close', r));
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
