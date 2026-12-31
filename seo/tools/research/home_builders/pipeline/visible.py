"""11. Can a visitor see it? Open each page that had template filler text or gambling text and check whether it shows.

Reads frame/lorem.json (site -> pages with filler text) and code/spam_ruled.json from the private work folder.
Every homepage that matched a wide gambling pattern was read one at a time first: 18 matches, 13 real. The other five were a
charity casino night, two "hit the jackpot" reviews and two people called Judi.
"""
import asyncio, json, os
from playwright.async_api import async_playwright
W = os.path.join(os.environ['BUILDER_STUDY_DIR'], '')  # the private work folder; it names businesses, so it never goes in the repo
FILLER = r"lorem ipsum|dolor sit amet|curabitur|vestibulum|this is placeholder text|consectetur adipi|double-click on the element"
GAMBLING = r"casino|казино|slot ?gacor|togel|gamstop|idn ?poker|jaya ?poker|1xbet|mostbet|vavada|bahis|maxwin|winwin4d|kazino"
JS = r"""(src)=>{const rx=new RegExp(src,'i'),W=innerWidth,o=[];if(!document.body)return o;const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
while(n=w.nextNode()){if(!rx.test(n.textContent))continue;const e=n.parentElement;if(!e||/SCRIPT|STYLE|NOSCRIPT/.test(e.tagName))continue;let h=false;
for(let x=e;x&&x!==document.documentElement;x=x.parentElement){const s=getComputedStyle(x),b=x.getBoundingClientRect();if(s.display==='none'||s.visibility==='hidden'||(s.overflow==='hidden'&&(b.height<3||b.width<3))||b.right<0||b.left>W+2000||b.bottom+scrollY<0){h=true;break}}
const r=document.createRange();r.selectNodeContents(n);const b=r.getBoundingClientRect();o.push(!h&&b.width>=4&&b.height>=4)}return o}"""


async def look(browser, gate, urls, pattern):
    """'visible', 'hidden' or 'gone' for one site."""
    async with gate:
        page = await (await browser.new_context(viewport={'width': 1366, 'height': 900}, ignore_https_errors=True)).new_page()
        found = []
        for u in urls[:4]:
            try:
                await page.goto(u, wait_until='domcontentloaded', timeout=30000)
                await page.wait_for_timeout(2500)
                await page.evaluate('window.scrollTo(0,document.body.scrollHeight)')
                await page.wait_for_timeout(700)
                found += await page.evaluate(JS, pattern)
            except Exception:
                continue
            if any(found):
                break
        await page.context.close()
        return 'visible' if any(found) else 'hidden' if found else 'gone'


async def main():
    filler = json.load(open(W + 'frame/lorem.json'))['any']
    spam = {k: [f'https://{k}/', f'http://{k}/'] for k in json.load(open(W + 'code/spam_ruled.json'))['real']}
    async with async_playwright() as p:
        browser, gate = await p.chromium.launch(), asyncio.Semaphore(8)
        for name, group, pattern in (('filler', filler, FILLER), ('gambling', spam, GAMBLING)):
            r = await asyncio.gather(*[look(browser, gate, u, pattern) for u in group.values()])
            print(name, len(r), {x: r.count(x) for x in ('visible', 'hidden', 'gone')})
        await browser.close()

if __name__ == '__main__':
    asyncio.run(main())
