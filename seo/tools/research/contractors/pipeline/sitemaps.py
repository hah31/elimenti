"""For websites with only made-up jobs: are those pages in the sitemap?"""
import json,asyncio,aiohttp,ssl,re,urllib.parse,html
from crawl1 import get,UA
REAL=set(json.load(open('real.json')))  # read by hand: these turned out to be real jobs shared by one company's several sites. Kept out of the repo.
o=[x for x in json.load(open('reach.json')) if x['live'] and x['d'] not in REAL]
async def one(s,sem,x):
    async with sem:
        p=urllib.parse.urlparse(x['u']); b=f'{p.scheme}://{p.netloc}'; path=p.path.rstrip('/'); q=[]; seen=set(); meta=''
        st,u,h,_=await get(s,x['u'],25,1500000); m=re.search(r'<meta[^>]+name=["\']robots["\'][^>]*>',h or '',re.I); meta=(m.group(0) if m else '')
        rt=(await get(s,b+'/robots.txt',15,60000))[2] or ''; q=[a.strip() for a in re.findall(r'(?im)^sitemap:\s*(\S+)',rt)]+[b+'/wp-sitemap.xml',b+'/sitemap_index.xml',b+'/sitemap.xml']
        n=0
        while q and n<14:
            a=q.pop(0)
            if a in seen: continue
            seen.add(a); n+=1; t=(await get(s,a,20,2500000))[2] or ''
            if path+'/' in t or path+'<' in t: return x['d'],True,'noindex' in meta.lower()
            c=[html.unescape(k) for k in re.findall(r'<loc>\s*(?:<!\[CDATA\[)?\s*([^<\]\s]+\.xml[^<\]\s]*)',t)]; c.sort(key=lambda a:not re.search(r'portfolio|project|avada|galler|work|dt_',a)); q=[k for k in c if k not in seen]+q
        return x['d'],False,'noindex' in meta.lower()
async def main():
    sem=asyncio.Semaphore(25); con=aiohttp.TCPConnector(limit=60,ssl=ssl.create_default_context())
    async with aiohttp.ClientSession(headers={'User-Agent':UA},connector=con,trust_env=True) as s:
        r=await asyncio.gather(*[asyncio.wait_for(one(s,sem,x),300) for x in o],return_exceptions=True)
    r=[x for x in r if isinstance(x,tuple)]; print('checked',len(r),'in the sitemap',sum(x[1] for x in r),'noindex',sum(x[2] for x in r),'in the sitemap and not noindex',sum(x[1] and not x[2] for x in r))
asyncio.run(main())
