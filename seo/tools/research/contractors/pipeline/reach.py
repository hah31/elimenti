"""For sites whose only jobs are theme samples: does the job page load, and can a visitor reach it from the homepage in two clicks?"""
import json,collections,asyncio,aiohttp,ssl,re,html,urllib.parse
from nat import load,jobs; from clean import key,LAT; from contractor import is_contractor; from crawl1 import get,UA
N=load(['n0.jsonl.gz','n1.jsonl.gz','n2.jsonl.gz','n3.jsonl.gz']); X=load(['mp.jsonl.gz','g0.jsonl.gz','g1.jsonl.gz'])
D=collections.defaultdict(set)
for r in N+X:
    for e in jobs(r)[0]: D[key(e)].add(r['d'])
L=[]
for r in N:
    if not is_contractor(r) or r.get('plat')!='wordpress': continue
    x=jobs(r)[0]; sm=[e for e in x if LAT.search(e[3] or '') or len(D[key(e)])>=3]
    if len(sm)>=3 and len(sm)==len(x): L.append((r,sm))
print(len(L))
async def one(s,sem,r,sm):
    async with sem:
        paths={urllib.parse.urlparse(e[2]).path.rstrip('/') for e in sm if e[2]}; st,u,h,_=await get(s,sm[0][2],25,1500000); ok=st==200 and any(re.sub(r'\W+','',html.unescape(e[3]).lower())[:14] in re.sub(r'\W+','',re.sub(r'<[^>]+>',' ',html.unescape(h)).lower()) for e in sm[:1])
        st0,u0,h0,_=await get(s,r['u'],25,2000000); clicks=None
        def has(t): return any(p and (p+'/"' in t or p+'"' in t or p+"'" in t or p+"/'" in t) for p in paths)
        if has(h0): clicks=1
        else:
            host=urllib.parse.urlparse(u0 or r['u']).netloc; ln=[]
            for m in re.findall(r'href=["\']([^"\'#]+)',h0):
                a=urllib.parse.urljoin(u0 or r['u'],html.unescape(m)); q=urllib.parse.urlparse(a)
                if q.netloc.replace('www.','')==host.replace('www.','') and not re.search(r'\.(css|js|png|jpe?g|webp|svg|ico|xml|pdf|woff2?)|wp-json|feed|xmlrpc',a) and a not in ln: ln.append(a)
            ln.sort(key=lambda a:not re.search(r'project|portfolio|work|galler|case',a))
            for a in ln[:18]:
                t=(await get(s,a,20,1500000))[2]
                if t and has(t): clicks=2; break
        return dict(d=r['d'],live=ok,st=st,clicks=clicks,titles=[html.unescape(e[3]) for e in sm][:14],u=sm[0][2])
async def main():
    sem=asyncio.Semaphore(25); con=aiohttp.TCPConnector(limit=60,ssl=ssl.create_default_context())
    async with aiohttp.ClientSession(headers={'User-Agent':UA},connector=con,trust_env=True) as s:
        o=await asyncio.gather(*[asyncio.wait_for(one(s,sem,r,sm),200) for r,sm in L],return_exceptions=True)
    o=[x for x in o if isinstance(x,dict)]; json.dump(o,open('reach.json','w')); print('checked',len(o),'sample page loads',sum(x['live'] for x in o),'one click',sum(x['clicks']==1 for x in o),'two clicks',sum(x['clicks']==2 for x in o))
    c=collections.Counter(t for x in o if x['live'] for t in set(x['titles'])); print(c.most_common(40))
    for x in o:
        if any('Velodrome' in t or 'Manchester Airport' in t for t in x['titles']): print(x['d'],x['live'],x['st'],x['clicks'],x['u'])
asyncio.run(main())
