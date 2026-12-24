"""Second look in a real browser at a random set of sites where the text check found no number.
Usage: python3 browser_check.py PICK.json OUTDIR [parallel]  -> OUTDIR/<st>_<site>.json, .jpg (full homepage), _c.jpg (contact page)"""
import asyncio, json, sys, os, re
from playwright.async_api import async_playwright
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36'
SCROLL="""async()=>{const h=()=>document.documentElement.scrollHeight;let y=0;for(let i=0;i<26&&y<h();i++){window.scrollTo(0,y);y+=800;await new Promise(r=>setTimeout(r,110));}window.scrollTo(0,0);await new Promise(r=>setTimeout(r,350));return h();}"""
TXT="""()=>{const t=[document.body?document.body.innerText:''];document.querySelectorAll('img[alt]').forEach(i=>t.push(i.alt));document.querySelectorAll('[aria-label]').forEach(i=>t.push(i.getAttribute('aria-label')));
 const w=(n)=>{if(n.shadowRoot){t.push(n.shadowRoot.textContent.slice(0,5000))}};document.querySelectorAll('*').forEach(w);return t.join(' \\n ').slice(0,200000)}"""
async def shot(page,url,path,out,key):
    try:
        r=await page.goto(url,wait_until='load',timeout=35000)
        await page.wait_for_timeout(1800); h=await page.evaluate(SCROLL)
        out[key+'_status']=r.status if r else None; out[key+'_url']=page.url
        t=await page.evaluate(TXT)
        for f in page.frames[1:8]:
            try: t+=' \n '+(await f.evaluate("()=>document.body?document.body.innerText.slice(0,20000):''"))
            except Exception: pass
        out[key+'_text']=t; out[key+'_title']=await page.title()
        await page.screenshot(path=path,type='jpeg',quality=72,clip={'x':0,'y':0,'width':1366,'height':min(max(h,700),9000)},full_page=True,timeout=30000)
        out[key+'_shot']=os.path.basename(path)
    except Exception as e: out[key+'_err']=str(e).split('\n')[0][:200]
async def main(a):
    P=json.load(open(a[1])); D=a[2]; os.makedirs(D,exist_ok=True); n=int(a[3]) if len(a)>3 else 3
    P=[p for p in P if not os.path.exists(f"{D}/{p['st']}_{p['site']}.json")]; print('to look at',len(P),flush=True)
    async with async_playwright() as pw:
        prox=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
        b=await pw.chromium.launch(args=['--disable-dev-shm-usage','--no-sandbox'],proxy={'server':prox} if prox else None)
        sem=asyncio.Semaphore(n); k=0
        async def one(p):
            nonlocal k
            async with sem:
                o={'st':p['st'],'site':p['site']}; c=None
                try:
                    c=await b.new_context(user_agent=UA,viewport={'width':1366,'height':900},ignore_https_errors=False,locale='en-US')
                    pg=await c.new_page(); base=f"{D}/{p['st']}_{p['site']}"
                    await asyncio.wait_for(shot(pg,p['home'],base+'.jpg',o,'home'),80)
                    if p.get('contact') and not o.get('home_err'): await asyncio.wait_for(shot(pg,p['contact'],base+'_c.jpg',o,'contact'),70)
                except Exception as e: o['crash']=repr(e)[:150]
                finally:
                    if c:
                        try: await c.close()
                        except Exception: pass
                json.dump(o,open(f"{D}/{p['st']}_{p['site']}.json",'w')); k+=1
                if k%25==0: print(k,flush=True)
        await asyncio.gather(*[one(p) for p in P]); await b.close(); print('done',k)
asyncio.run(main(sys.argv))
