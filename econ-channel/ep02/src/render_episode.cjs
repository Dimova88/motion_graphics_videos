#!/usr/bin/env node
/**
 * render_episode.cjs — renderiza un episodio de El Precio de Todo a MP4.
 *
 * Por qué existe: HyperFrames no se puede instalar en este sandbox (los
 * binarios de GitHub Releases están bloqueados). Playwright + Chromium +
 * ffmpeg hacen lo mismo y son deterministas.
 *
 * Diseño a prueba de pipes rotos
 * ------------------------------
 * Un pipe de 9000 PNGs entre Node y ffmpeg acaba en EPIPE si cualquiera de
 * los dos tose. Así que el render va en DOS FASES y es reanudable:
 *
 *   1. CAPTURA — escribe PNGs a disco: /tmp/ep02-frames/f000000.png ...
 *      Si se corta, se relanza y sigue por el último fotograma que haya.
 *   2. ENCODE — ffmpeg lee el directorio con -framerate y monta el MP4.
 *      Separado, con stderr visible y sin prisa.
 *
 * Uso:
 *   node src/render_episode.cjs --out renders/ep02-master.mp4 [--fps 30]
 *        [--frames /tmp/ep02-frames] [--encode-only] [--from 0] [--to 300]
 */
const { chromium } = require(process.env.PW || '/tmp/node_modules/playwright-core');
const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const FFMPEG = process.env.FF || '/home/user/.local/bin/ffmpeg';
const arg = (n, d) => { const i = process.argv.indexOf('--' + n); return i === -1 ? d : process.argv[i + 1]; };
const has = (n) => process.argv.includes('--' + n);

const INDEX = path.resolve(arg('index', 'index.html'));
const OUT = path.resolve(arg('out', 'renders/out.mp4'));
const FRAMES = path.resolve(arg('frames', '/tmp/ep02-frames'));
const FPS = parseInt(arg('fps', '30'), 10);
const CRF = arg('crf', '18');
const FROM = parseFloat(arg('from', '0'));
const TO = parseFloat(arg('to', '-1'));
const SCALE = parseInt(arg('scale', '1'), 10);
const MIX = path.resolve(arg('audio', 'assets/voice-mix.wav'));

const frameName = (i) => path.join(FRAMES, `f${String(i).padStart(6, '0')}.png`);

function encode(total) {
  const hasAudio = fs.existsSync(MIX);
  const args = [
    '-hide_banner', '-y',
    '-framerate', String(FPS), '-i', path.join(FRAMES, 'f%06d.png'),
    ...(hasAudio ? ['-i', MIX] : []),
    '-map', '0:v', ...(hasAudio ? ['-map', '1:a'] : []),
    ...(hasAudio ? ['-af', 'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=summary'] : []),
    '-c:v', 'libx264', '-preset', 'medium', '-crf', CRF, '-tune', 'animation',
    '-pix_fmt', 'yuv420p', '-r', String(FPS),
    ...(hasAudio ? ['-c:a', 'aac', '-b:a', '192k', '-ar', '48000'] : []),
    '-movflags', '+faststart', '-shortest',
    OUT,
  ];
  console.log('→ ffmpeg encode…', hasAudio ? '(con audio)' : '(sin audio)');
  const r = spawnSync(FFMPEG, args, { stdio: ['ignore', 'inherit', 'inherit'] });
  if (r.status !== 0) throw new Error('ffmpeg falló con código ' + r.status);
  const st = fs.statSync(OUT);
  console.log(`✓ ${OUT} · ${(st.size / 1048576).toFixed(1)} MB`);
}

(async () => {
  fs.mkdirSync(FRAMES, { recursive: true });

  // ---- puerta trasera: recomponer el MP4 sin volver a capturar ----
  if (has('encode-only')) {
    const n = fs.readdirSync(FRAMES).filter(f => f.endsWith('.png')).length;
    console.log(`encode-only: ${n} fotogramas en ${FRAMES}`);
    encode(n);
    return;
  }

  const browser = await chromium.launch({
    executablePath: process.env.CHROME || '/tmp/chromium/chromium',
    args: ['--no-sandbox', '--disable-dev-shm-usage', '--font-render-hinting=none',
           '--force-color-profile=srgb', '--disable-lcd-text', '--hide-scrollbars'],
  });
  const page = await browser.newPage({
    viewport: { width: 1920 * SCALE, height: 1080 * SCALE },
    deviceScaleFactor: 1,
  });
  page.on('pageerror', e => console.error('[pageerror]', e.message));

  await page.goto('file://' + INDEX, { waitUntil: 'networkidle' });
  await page.waitForFunction(() => window.__episode && window.__episode.ready, { timeout: 30000 });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);

  const total = await page.evaluate(() => window.__episode.total);
  const end = TO > 0 ? Math.min(TO, total) : total;
  const first = Math.round(FROM * FPS);
  const last = Math.round(end * FPS);
  console.log(`total ${total.toFixed(2)}s · fotogramas ${first}..${last} de ${Math.round(total * FPS)}`);

  const t0 = Date.now();
  let done = 0, skipped = 0;
  for (let f = first; f < last; f++) {
    const file = frameName(f);
    if (fs.existsSync(file) && fs.statSync(file).size > 1000) { skipped++; continue; }
    const t = f / FPS;
    await page.evaluate((tt) => window.__episode.seek(tt), t);
    const buf = await page.screenshot({ type: 'png', animations: 'disabled', caret: 'hide' });
    fs.writeFileSync(file, buf);
    done++;
    if (done % 150 === 0) {
      const el = (Date.now() - t0) / 1000;
      const eta = el / done * (last - first - done - skipped);
      console.log(`  ${f}/${last} · ${(done / el).toFixed(1)} fps · eta ${eta.toFixed(0)}s`);
    }
  }
  console.log(`capturados ${done} nuevos, ${skipped} ya existían`);
  await browser.close();
  encode(last - first);
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
