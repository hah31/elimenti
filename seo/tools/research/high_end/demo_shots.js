// Takes the seven pictures of demo.html. Usage, with the repo served locally:
//   NODE_PATH=<playwright> node seo/tools/research/high_end/demo_shots.js http://127.0.0.1:8765 OUTDIR
const { chromium } = require('playwright');
const [base, out] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 });
  for (let i = 0; i < 7; i++) {
    await p.goto(`${base}/seo/tools/research/high_end/demo.html?step=${i}`, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.screenshot({ path: `${out}/step-${i}.png` });
  }
  await b.close();
})();
