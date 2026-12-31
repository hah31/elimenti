/* Makes the reprintable picture of the street for /research/contractor-website-study/.
 * Needs the built site on a local server:
 *   python3 -m http.server 8765
 *   NODE_PATH=/opt/npm-tools/node_modules node seo/tools/research/contractors/street_png.js http://127.0.0.1:8765
 */
const { chromium } = require('playwright');
const path = require('path');
const base = process.argv[2] || 'http://127.0.0.1:8765';
const out = path.join(__dirname, '../../../../research/contractor-website-study/jobs-on-the-website-and-permits-since.png');
(async () => {
    const b = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox'] });
    const p = await b.newPage({ viewport: { width: 1600, height: 640 }, deviceScaleFactor: 1.5 });
    await p.goto(base + '/research/contractor-website-study/', { waitUntil: 'load' });
    await p.evaluate(() => {
        const sprite = document.querySelector('.street-sprite').outerHTML, pic = document.querySelector('.street-pic').outerHTML;
        document.body.innerHTML = sprite + '<div id="card"><h1>The website stopped. The work didn’t.</h1>' + pic + '<p id="credit">Medians for 135 contractors who hadn’t added a job to their website in over two years, matched to city building permits. Elimenti, contractor website study, December 2026. elimenti.com/research/contractor-website-study</p></div>';
        const s = document.createElement('style');
        s.textContent = 'body{background:#FAF8F5}#card{padding:64px 80px 0}#card h1{font-weight:300;font-size:64px;line-height:1.05;letter-spacing:-.03em;margin:0 0 96px;color:#171315}#card .street-pic{max-width:none;padding:0}#card .street-pic p{font-size:24px;margin-top:16px}#credit{margin-top:64px;font-size:17px;color:#6A6266;max-width:none}';
        document.head.appendChild(s);
    });
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(400);
    await p.screenshot({ path: out });
    await b.close();
    console.log('wrote', out);
})();
