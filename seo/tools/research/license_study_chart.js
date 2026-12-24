// Draw the contractor license study's chart as a PNG anyone can reuse (CC BY 4.0).
//
// Usage (from the repo root, after the summary JSON changes):
//   NODE_PATH=/opt/npm-tools/node_modules node seo/tools/research/license_study_chart.js
// Reads seo/data/contractor-licenses-2026-summary.json, writes
// research/contractor-license-number-study/license-numbers-by-state.png
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

const ROOT = path.resolve(__dirname, '..', '..', '..');
const S = JSON.parse(fs.readFileSync(path.join(ROOT, 'seo/data/contractor-licenses-2026-summary.json'), 'utf8'));
const OUT = path.join(ROOT, 'research/contractor-license-number-study/license-numbers-by-state.png');
const font = (f) => 'data:font/woff2;base64,' + fs.readFileSync(path.join(ROOT, 'assets/fonts', f)).toString('base64');
const NAME = {
  CA: ['California', 'all trades'], FL: ['Florida', 'all trades'], IL: ['Illinois', 'roofing licenses'],
  OR: ['Oregon', 'all trades'], TX: ['Texas', 'A/C and electrical'], WA: ['Washington', 'all trades'],
};
const rows = Object.entries(S.states).map(([k, v]) => [NAME[k][0], NAME[k][1], v.no_number_estimate_pct, v.websites_used]).sort((a, b) => b[2] - a[2]);
const n = S.all.websites_used.toLocaleString('en-US');
const bar = ([name, who, pct, sites]) => `<li><span class="l">${name}<small>${who}, ${sites.toLocaleString('en-US')} sites</small></span>
  <span class="t"><span class="b" style="width:${pct}%"></span><span class="v">${Math.floor(pct + 0.5)}%</span></span></li>`;

const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><style>
@font-face { font-family: 'Cormorant Garamond'; font-weight: 300 700; src: url(${font('cormorant-garamond-latin.woff2')}) format('woff2'); }
@font-face { font-family: 'Outfit'; font-weight: 100 900; src: url(${font('outfit-latin.woff2')}) format('woff2'); }
* { margin: 0; padding: 0; box-sizing: border-box; }
body { width: 1200px; height: 690px; background: #FAF8F5; color: #171315; font-family: 'Outfit', sans-serif; padding: 56px 64px; position: relative; }
h1 { font-family: 'Cormorant Garamond', serif; font-weight: 500; font-size: 46px; line-height: 1.08; letter-spacing: -0.01em; }
p.sub { margin-top: 12px; font-size: 20px; color: #6A6266; }
ol { list-style: none; margin-top: 34px; display: grid; gap: 18px; }
li { display: grid; grid-template-columns: 290px 1fr; align-items: center; gap: 20px; }
.l { font-size: 23px; line-height: 1.2; }
.l small { display: block; font-size: 16px; color: #6A6266; }
.t { display: flex; align-items: center; height: 40px; border-left: 1px solid #CFC6CA; }
.b { display: block; height: 100%; background: #6D1A36; border-radius: 0 4px 4px 0; }
.v { padding-left: 12px; font-size: 24px; font-weight: 500; font-variant-numeric: tabular-nums; }
.src { position: absolute; left: 64px; right: 64px; bottom: 36px; font-size: 16px; line-height: 1.45; color: #6A6266; }
</style></head><body>
<h1>Licensed contractors’ websites that show no license number</h1>
<p class="sub">Share of websites, by state, December 2026</p>
<ol>${rows.map(bar).join('')}</ol>
<p class="src">Source: Elimenti, contractor license number study, 2026. ${n} websites matched to active state licenses.<br>elimenti.com/research/contractor-license-number-study</p>
</body></html>`;

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 690 }, deviceScaleFactor: 2 });
  await page.setContent(html, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: OUT });
  await browser.close();
  execFileSync('python3', ['-c', `
from PIL import Image
f = ${JSON.stringify(OUT)}
Image.open(f).convert('RGB').quantize(128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(f, optimize=True)
`]);
  console.log('chart written:', path.relative(ROOT, OUT), Math.round(fs.statSync(OUT).size / 1024), 'KB');
})();
