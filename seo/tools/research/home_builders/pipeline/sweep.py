"""3. Open each homepage once: does it load, and does its own text say it builds custom homes?"""
import os
WORK = os.path.join(os.environ['BUILDER_STUDY_DIR'], '')  # the private work folder; it names businesses, so it never goes in the repo
"""One homepage request per domain: does it load, and does its own text say it builds custom homes?"""
import asyncio, aiohttp, json, re, ssl, sys, time, gzip, os
from selectolax.lexbor import LexborHTMLParser as P
UA='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Mobile Safari/537.36'
H={'User-Agent':UA,'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8','Accept-Language':'en-US,en;q=0.9'}
CH=re.compile(r"custom[\s\-]+(?:built[\s\-]+|designed[\s\-]+|luxury[\s\-]+|new[\s\-]+|single[\s\-]family[\s\-]+|dream[\s\-]+|residential[\s\-]+|timber[\s\-]+frame[\s\-]+|log[\s\-]+)?(?:home|house|residence)s?\b|custom[\s\-]+(?:home[\s\-]*)?build(?:er|ers|ing|s)?\b|build[^.]{0,40}\bcustom\b[^.]{0,20}\bhomes?\b",re.I)
async def get(s,u,t):
    async with s.get(u,timeout=aiohttp.ClientTimeout(total=t,sock_connect=12),max_redirects=8) as r:
        b=b''
        ct=r.headers.get('content-type','')
        if 'html' in ct or 'text' in ct or not ct:
            async for c in r.content.iter_chunked(131072):
                b+=c
                if len(b)>2_500_000: break
        return r.status,str(r.url),b.decode(r.charset or 'utf-8','replace'),ct[:40]
async def one(s,d,sem):
    async with sem:
        k=d['key']; o={'key':k}
        err=None
        for u in ([f'https://{k}/', f'https://www.{k}/', f'http://{k}/'] if '/' not in k else [d['url']]):
            try:
                st,fu,html,ct=await get(s,u,25); o.update(st=st,url=fu,n=len(html)); break
            except Exception as e:
                err=type(e).__name__; html=None
        if html is None: o['err']=err; return o
        try:
            t=P(html); ti=t.css_first('title'); o['title']=(ti.text() if ti else '')[:200].strip()
            m=[x for x in t.css('meta') if (x.attributes.get('name') or '').lower()=='description']; o['desc']=((m[0].attributes.get('content') or '') if m else '')[:300]
            o['h1']=[re.sub(r'\s+',' ',h.text()).strip()[:160] for h in t.css('h1')][:3]
            t.strip_tags(['script','style','noscript','template','svg'])
            tx=re.sub(r'\s+',' ',t.body.text(separator=' ') if t.body else ''); o['tl']=len(tx)
            o['ch']=len(CH.findall(tx)); o['cht']=bool(CH.search(o['title']+' . '+o['desc']+' . '+' '.join(o['h1'])))
            o['snip']=tx[:260]
        except Exception as e: o['perr']=str(e)[:80]
        return o
async def main():
    D=[d for d in json.load(open(os.path.join(WORK, 'frame/domains.json'))) if d['os']!='permanently_closed' and d['n']<=10 and not d['chain']]
    fn=os.path.join(WORK, 'frame/sweep.jsonl'); done=set()
    if os.path.exists(fn): done={json.loads(l)['key'] for l in open(fn)}
    D=[d for d in D if d['key'] not in done]; print(len(D),'to do',flush=True)
    ctx=ssl.create_default_context(); con=aiohttp.TCPConnector(limit=140,limit_per_host=3,ssl=ctx); sem=asyncio.Semaphore(130); t0=time.time()
    async with aiohttp.ClientSession(headers=H,connector=con,trust_env=True) as s:
        f=open(fn,'a'); T=[asyncio.create_task(one(s,d,sem)) for d in D]; i=0; ok=c=0
        for x in asyncio.as_completed(T):
            r=await x; i+=1; f.write(json.dumps(r)+'\n'); ok+=bool(r.get('st') and r['st']<400); c+=bool(r.get('ch') or r.get('cht'))
            if i%1500==0: f.flush(); print(i,round(time.time()-t0),'s ok',ok,'custom',c,flush=True)
        f.close(); print('done',i,ok,c,round(time.time()-t0))
asyncio.run(main())
