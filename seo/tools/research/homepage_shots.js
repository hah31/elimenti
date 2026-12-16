// Loads each site as a desktop (1440x900) and as a phone (390x844), hides cookie notices,
// saves one screenshot of the first screen of each, and records what the page says.
// Used for the example guides (contractors and car clubs, December 15, 2026).
// Usage: NODE_PATH=<playwright> node seo/tools/research/homepage_shots.js sites.json outdir [concurrency]
//   sites.json: [{"slug","url","wait"?,"hide"?,"clickClose"?}]. Look at every picture before publishing it: sliders get
//   caught mid-change and some pop-ups need their own "hide" selector.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const [sitesPath, outDir, conc = '3'] = process.argv.slice(2);
const sites = JSON.parse(fs.readFileSync(sitesPath, 'utf8'));
fs.mkdirSync(outDir, { recursive: true });

const HIDE = `
#onetrust-consent-sdk,#onetrust-banner-sdk,.onetrust-pc-dark-filter,#CybotCookiebotDialog,#CybotCookiebotDialogBodyUnderlay,
.cky-consent-container,.cky-overlay,.cky-modal,#cookie-law-info-bar,.cli-modal,#cookie-notice,.cmplz-cookiebanner,#cmplz-cookiebanner-container,
.osano-cm-window,.osano-cm-dialog,.termly-styles-root,#termly-code-snippet-support,.iubenda-cs-container,#iubenda-cs-banner,
#hs-eu-cookie-confirmation,.hs-cookie-notification-position-bottom,.cc-window,.cc-banner,.cookie-banner,.cookie-notice,.cookie-consent,#cookie-banner,
#cookie-consent,.gdpr,.gdpr-banner,#gdpr-cookie-message,.moove-gdpr-info-bar-container,#moove_gdpr_cookie_info_bar,.eu-cookie-compliance-banner,
#sliding-popup,.truste_box_overlay,#truste-consent-track,.qc-cmp2-container,#usercentrics-root,#axeptio_overlay,.ch2-container,.ch2-dialog,
.sqs-cookie-banner-v2,[data-hook="consent-banner-root"],.wt-cli-cookie-bar,#wt-cli-cookie-banner,.cookie-bar,#CookieConsent,.cookieconsent,
#cookieChoiceInfo,.consent-banner,.cookies-banner,.cookie-popup,.pum-overlay,.userway_buttons_wrapper,#userwayAccessibilityIcon,
iframe[title*="chat" i],#hubspot-messages-iframe-container,.drift-frame-controller,#drift-widget,.intercom-lightweight-app,#tidio-chat,
.acsb-trigger,#podium-widget,#podium-bubble,.grecaptcha-badge{display:none !important;visibility:hidden !important}
html,body{overflow-x:hidden}
`;

const UA_D = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36';
const UA_M = 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1';

const read = () => {
  const vis = e => { const r = e.getBoundingClientRect(); const c = getComputedStyle(e); return r.width > 0 && r.height > 0 && c.visibility !== 'hidden' && c.display !== 'none'; };
  const t = e => (e.innerText || e.textContent || '').replace(/\s+/g, ' ').trim();
  return {
    title: document.title,
    description: (document.querySelector('meta[name="description" i]') || {}).content || null,
    h1: [...document.querySelectorAll('h1')].map(t).filter(Boolean).slice(0, 8),
    h2: [...document.querySelectorAll('h2,h3')].map(t).filter(Boolean).slice(0, 80),
    headerLinks: [...document.querySelectorAll('header a, nav a, [role=navigation] a, .header a, #header a')].map(a => t(a) + ' -> ' + a.href).filter((x, i, arr) => x.length > 6 && arr.indexOf(x) === i).slice(0, 140),
    footerLinks: [...document.querySelectorAll('footer a, .footer a, #footer a')].map(a => t(a) + ' -> ' + a.href).filter((x, i, arr) => x.length > 6 && arr.indexOf(x) === i).slice(0, 90),
    allLinks: [...document.querySelectorAll('a[href]')].map(a => t(a).slice(0, 90) + ' -> ' + a.href).filter((x, i, arr) => arr.indexOf(x) === i).slice(0, 320),
    tel: [...new Set([...document.querySelectorAll('a[href^="tel:" i]')].map(a => a.getAttribute('href')))],
    mail: [...new Set([...document.querySelectorAll('a[href^="mailto:" i]')].map(a => a.getAttribute('href')))].slice(0, 12),
    forms: document.querySelectorAll('form').length,
    generator: (document.querySelector('meta[name="generator" i]') || {}).content || null,
    wp: /\/wp-content\//.test(document.documentElement.innerHTML),
    text: document.body.innerText,
  };
};

async function one(browser, s, mode) {
  const desktop = mode === 'desktop';
  const ctx = await browser.newContext({
    viewport: desktop ? { width: 1440, height: 900 } : { width: 390, height: 844 },
    deviceScaleFactor: desktop ? 1 : 2, isMobile: !desktop, hasTouch: !desktop,
    userAgent: desktop ? UA_D : UA_M, locale: 'en-US', timezoneId: 'America/Chicago',
    extraHTTPHeaders: { 'Accept-Language': 'en-US,en;q=0.9' },
  });
  const page = await ctx.newPage();
  page.on('dialog', d => d.dismiss().catch(() => {}));
  const rec = { slug: s.slug, url: s.url, mode, at: new Date().toISOString() };
  try {
    const r = await page.goto(s.url, { waitUntil: 'domcontentloaded', timeout: 45000 });
    rec.status = r ? r.status() : null;
    await page.waitForLoadState('load', { timeout: 25000 }).catch(() => { rec.loadTimeout = true; });
    await page.waitForTimeout(s.wait || 4500);
    await page.addStyleTag({ content: HIDE + (s.hide ? `${s.hide}{display:none !important}` : '') }).catch(() => {});
    if (s.clickClose) for (const sel of [].concat(s.clickClose)) await page.locator(sel).first().click({ timeout: 2500 }).catch(() => {});
    await page.waitForTimeout(700);
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.waitForTimeout(400);
    await page.screenshot({ path: path.join(outDir, `${s.slug}-${mode}.png`) });
    rec.finalUrl = page.url();
    // Scroll the whole page so lazy sections and counters load, then read it.
    await page.evaluate(async () => {
      const step = innerHeight * 0.8;
      for (let y = 0; y < Math.min(document.documentElement.scrollHeight, 24000); y += step) { scrollTo(0, y); await new Promise(r => setTimeout(r, 220)); }
    }).catch(() => {});
    await page.waitForTimeout(1500);
    Object.assign(rec, await page.evaluate(read));
    rec.scrollWidth = await page.evaluate(() => document.documentElement.scrollWidth);
  } catch (e) { rec.error = String(e.message || e).split('\n')[0]; }
  await ctx.close();
  fs.writeFileSync(path.join(outDir, `${s.slug}-${mode}.json`), JSON.stringify(rec, null, 1));
  return rec;
}

(async () => {
  const browser = await chromium.launch({
    executablePath: process.env.CHROME || '/usr/bin/google-chrome',
    proxy: process.env.HTTPS_PROXY ? { server: process.env.HTTPS_PROXY } : undefined,
    args: ['--disable-blink-features=AutomationControlled', '--autoplay-policy=no-user-gesture-required'],
  });
  const jobs = [];
  for (const s of sites) for (const m of (s.modes || ['desktop', 'phone'])) {
    if (process.env.RESUME && fs.existsSync(path.join(outDir, `${s.slug}-${m}.json`)) && !JSON.parse(fs.readFileSync(path.join(outDir, `${s.slug}-${m}.json`), 'utf8')).error) continue;
    jobs.push([s, m]);
  }
  let i = 0;
  await Promise.all(Array.from({ length: +conc }, async () => {
    while (i < jobs.length) {
      const [s, m] = jobs[i++];
      const r = await one(browser, s, m);
      console.log(`${s.slug} ${m} ${r.status || ''} ${r.error ? 'ERR ' + r.error.slice(0, 90) : (r.title || '').slice(0, 70)} ${(r.text || '').length}ch`);
    }
  }));
  await browser.close();
})();
