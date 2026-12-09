const { chromium } = require(process.env.PW_CORE || '/tmp/pw/node_modules/playwright-core');
const fs = require('fs');

(async () => {
  const svgPath = process.argv[2];
  const outPath = process.argv[3];
  const W = 2560, H = 1440;

  const svg = fs.readFileSync(svgPath, 'utf8');
  // El SVG ya lleva el texto a trazados, así que no necesita fuentes externas.
  let fonts = '';
  try { fonts = fs.readFileSync('/tmp/bannerwork/fonts.css', 'utf8'); } catch (e) {}

  const html = `<!doctype html><html><head><meta charset="utf-8"><style>
    ${fonts}
    * { margin:0; padding:0; }
    html,body { width:${W}px; height:${H}px; overflow:hidden; background:#0B241F; }
    svg { display:block; width:${W}px; height:${H}px; }
  </style></head><body>${svg}</body></html>`;

  const browser = await chromium.launch({
    executablePath: process.env.CHROME_PATH || '/tmp/chromium',
    args: ['--no-sandbox', '--disable-gpu', '--font-render-hinting=none', '--force-color-profile=srgb'],
  });
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  await page.setContent(html, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(350);
  await page.screenshot({ path: outPath, type: 'png' });
  await browser.close();
  console.log('rendered', outPath);
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
