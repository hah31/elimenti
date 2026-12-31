/* Photographs one of ABN Construction Group's job pages with numbered pins, for /construction-company-websites/#job-page.
 *   NODE_PATH=/opt/npm-tools/node_modules node seo/tools/research/contractors/job_page_shot.js <outdir>
 * Then make the .webp files with cwebp or Pillow. The numbers match the list under the picture.
 */
const { chromium } = require('playwright');
const out = process.argv[2] || '.';
const URL_ = 'https://abnconstruction.com/portfolio/nutella-cafe/';
const SIZES = { desktop: { width: 1280, height: 1000, crop: 857 }, phone: { width: 390, height: 1000, crop: 838 } };
(async () => {
    const b = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox'] });
    for (const [k, v] of Object.entries(SIZES)) {
        const p = await b.newPage({ viewport: { width: v.width, height: v.height }, deviceScaleFactor: 2 });
        await p.goto(URL_, { waitUntil: 'load' });
        await p.waitForTimeout(2500);
        await p.evaluate(() => {
            // The smallest element whose own text starts with these words.
            const find = (re) => [...document.querySelectorAll('h1,h2,h3,p,span,div')].filter((e) => re.test(e.innerText || '') && e.offsetWidth).sort((a, b) => (a.innerText.length - b.innerText.length) || (b.compareDocumentPosition(a) & 2 ? 1 : -1))[0];
            const spots = ['h1', /^\s*2,800 sq ft/, /^\s*Design-build\s*$/, /^\s*ABN Construction completed/, /^\s*Get the caf/];
            const font = 'font:500 14px/24px system-ui,sans-serif;';
            const pin = (n, x, y) => { const d = document.createElement('div'); d.textContent = n; d.style.cssText = `position:absolute;z-index:99999;left:${x}px;top:${y}px;width:24px;height:24px;border-radius:50%;background:#fff;color:#6D1A36;text-align:center;${font}`; document.body.appendChild(d); };
            const textEnd = (e) => { const r = document.createRange(); r.selectNodeContents(e); const L = [...r.getClientRects()].filter((c) => c.width > 2); return L[L.length - 1]; };
            spots.forEach((re, i) => {
                const e = re === 'h1' ? document.querySelector('h1') || find(/^\s*Nutella Caf/) : find(re); if (!e) { console.log('missing', re); return; }
                const c = textEnd(e);
                pin(i + 1, c.right + 10, c.top + scrollY + c.height / 2 - 12);
            });
            const d = document.createElement('div'); d.textContent = 6; d.style.cssText = `position:absolute;z-index:99999;left:${innerWidth - 40}px;top:104px;width:24px;height:24px;border-radius:50%;background:#fff;color:#6D1A36;text-align:center;${font}`; document.body.appendChild(d);
        });
        await p.screenshot({ path: `${out}/abn-job-${k}.png`, clip: { x: 0, y: 0, width: v.width, height: v.crop } });
        console.log(k, 'done');
        await p.close();
    }
    await b.close();
})();
