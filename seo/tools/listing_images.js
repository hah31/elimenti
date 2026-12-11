// Rebuild the directory-listing photo of Elimenti's own site:
// seo/off-site-assets/work-elimenti-site.jpg, a 1080 x 1080 square with the homepage's
// first screen in a desktop browser frame and a phone frame (the same layout as the
// other work-*.jpg photos used on Yelp and Clutch).
//
// Usage (from the repo root, after `python3 seo/tools/build.py`):
//   python3 -m http.server 8765 &        # any static server of the repo root
//   node seo/tools/listing_images.js http://127.0.0.1:8765
// Needs Playwright with Chromium. Re-run it whenever the homepage hero changes, then
// re-upload the photo wherever it's listed (seo/off-site-kit.md, "Images").
const { chromium } = require('playwright');
const path = require('path');

const BASE = (process.argv[2] || 'http://127.0.0.1:8765').replace(/\/$/, '');
const ROOT = path.resolve(__dirname, '..', '..');
const OUT = path.join(ROOT, 'seo/off-site-assets/work-elimenti-site.jpg');

async function shot(browser, width, height, scale) {
  const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: scale });
  await page.goto(BASE + '/', { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  // Show everything in the first screen without waiting for scroll reveals.
  await page.addStyleTag({ content: '[data-reveal] > * { opacity: 1 !important; transform: none !important; transition: none !important; }' });
  await page.waitForTimeout(300);
  const png = await page.screenshot({ type: 'png' });
  await page.close();
  return 'data:image/png;base64,' + png.toString('base64');
}

(async () => {
  const browser = await chromium.launch();
  // Desktop at 1440 x 950 drawn into an 880 x 580 window; phone at 390 x 818 drawn into 250 x 524.
  const desktop = await shot(browser, 1440, 950, 1);
  const phone = await shot(browser, 390, 818, 2);

  const html = `<!doctype html><html><head><style>
* { margin: 0; padding: 0; box-sizing: border-box; }
body { width: 1080px; height: 1080px; background: #E3DCD4; position: relative; overflow: hidden; }
.win { position: absolute; left: 60px; top: 140px; width: 880px; border-radius: 14px; overflow: hidden;
       background: #EDE8E2; box-shadow: 0 30px 60px rgba(40, 25, 30, 0.18), 0 6px 16px rgba(40, 25, 30, 0.10); }
.bar { height: 30px; display: flex; align-items: center; gap: 8px; padding-left: 16px; }
.bar i { width: 11px; height: 11px; border-radius: 50%; display: block; }
.win img { display: block; width: 880px; height: 580px; object-fit: cover; object-position: top; }
.phone { position: absolute; left: 754px; top: 452px; width: 266px; height: 558px; border-radius: 36px; background: #171315;
         padding: 9px 8px; box-shadow: 0 30px 60px rgba(40, 25, 30, 0.25), 0 6px 16px rgba(40, 25, 30, 0.12); }
.phone img { display: block; width: 250px; height: 540px; border-radius: 28px; object-fit: cover; object-position: top; }
</style></head><body>
<div class="win"><div class="bar"><i style="background:#E0574F"></i><i style="background:#E3B847"></i><i style="background:#5DBB5F"></i></div><img src="${desktop}" alt=""></div>
<div class="phone"><img src="${phone}" alt=""></div>
</body></html>`;

  const page = await browser.newPage({ viewport: { width: 1080, height: 1080 }, deviceScaleFactor: 1 });
  await page.setContent(html, { waitUntil: 'load' });
  await page.screenshot({ path: OUT, type: 'jpeg', quality: 88 });
  await browser.close();
  console.log('wrote ' + path.relative(ROOT, OUT));
})();
