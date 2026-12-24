"""Finish the sites the second try reached: same page choice as crawl.py, fetched with curl (which also opens http-only sites).
Usage: python3 again.py RETRY.jsonl OUT.jsonl.gz [concurrency]"""
import asyncio, gzip, json, sys, os, re, random, time, urllib.parse
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from crawl import parse, rules, allowed, SKIP, WANT
from retry import get
from detect import WALL, PARK
async def one(o):
    pg=o['page']; pg['u']=o['final']; pg['k']='home'; pg['s']=200
    out={'site':o['site'],'st':o['st'],'pages':[pg],'html':o.get('html',''),'raw_n':len(o.get('html','')),'home':{'url':o['final'],'st':200},'via':o['res']}
    t=(pg.get('title') or '')+' '+pg['text'][:400]
    if WALL.search(t) or 'request is being verified' in t or (PARK.search(t) and len(pg['text'])<1500): return out
    fu=urllib.parse.urlparse(o['final']); sch=fu.scheme; base=f'{sch}://{fu.netloc}'
    rb=await get(base+'/robots.txt'); rb=rb['body'][:20000] if rb['code']==200 and '<html' not in rb['body'][:300].lower() else ''
    dis=rules(rb); out['robots_block_all']=('/' in dis); out['robots_n']=len(rb)
    seen={o['final'].split('#')[0].rstrip('/')}; cand=[]; pick=[]
    for h,x in pg['links']:
        if SKIP.search(h): continue
        try: a=urllib.parse.urljoin(o['final'],h).split('#')[0]; q=urllib.parse.urlparse(a)
        except ValueError: continue
        if q.netloc.replace('www.','')!=fu.netloc.replace('www.','') or q.scheme not in ('http','https'): continue
        a=sch+'://'+a.split('://',1)[1]
        if ' ' in a: a=a.replace(' ','%20')
        if a.rstrip('/') in seen or not allowed(q.path or '/',dis): continue
        seen.add(a.rstrip('/')); cand.append((a,q.path.lower()+' '+x.lower()))
    for k,rx in WANT:
        n=0
        for a,x in cand:
            if rx.search(x) and all(a!=y[0] for y in pick):
                pick.append((a,k)); n+=1
                if n>=(1 if k in('contact','faq','service') else 2): break
    pick=pick[:6]
    for a,x in cand:
        if len(pick)>=4: break
        if all(a!=y[0] for y in pick): pick.append((a,'other'))
    for a,k in pick:
        await asyncio.sleep(0.25+random.random()*0.35)
        g=await get(a)
        if g['rc'] or not g['code']: out['pages'].append({'u':a,'k':k,'err':str(g['rc'])}); continue
        d=parse(g['body'][:3000000]); out['pages'].append({'u':g['url'],'k':k,'s':g['code'],'title':d['title'],'text':d['text'],'attr':d['attr'],'ld':d['ld'],'iframes':d['iframes']})
    return out
async def main(a):
    S={}
    for l in open(a[1]):
        o=json.loads(l)
        if o['res'].startswith('ok_'): S[(o['st'],o['site'])]=o
    done=set()
    if os.path.exists(a[2]):
        try:
            for l in gzip.open(a[2],'rt'): r=json.loads(l); done.add((r['st'],r['site']))
        except Exception as e: print('resume note',e)
    S=[o for k,o in S.items() if k not in done]; print(len(S),flush=True)
    sem=asyncio.Semaphore(int(a[3]) if len(a)>3 else 24); f=gzip.open(a[2],'at',compresslevel=5); n=0; t0=time.time()
    async def w(o):
        nonlocal n
        async with sem:
            try: r=await asyncio.wait_for(one(o),240)
            except Exception as e: r={'site':o['site'],'st':o['st'],'err':'crash','msg':repr(e)[:200],'pages':[]}
            f.write(json.dumps(r)+'\n'); n+=1
            if n%50==0: f.flush(); print(n,round(time.time()-t0),'s',flush=True)
    await asyncio.gather(*[w(o) for o in S]); f.close(); print('done',n,round(time.time()-t0))
if __name__=='__main__': asyncio.run(main(sys.argv))
