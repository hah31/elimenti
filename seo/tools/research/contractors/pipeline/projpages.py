"""Open the newest project pages on each contractor's site and keep the words that belong to the job (lines repeated on the site's other project pages are menus and footers)."""
import asyncio,aiohttp,ssl,json,gzip,sys,re,collections,time,os
from selectolax.lexbor import LexborHTMLParser as P
from crawl1 import get,UA
JOBT=re.compile(r'^(projects?|portfolio|portfolios|avada_portfolio|dt_portfolio|portfolio[-_]items?|portfolio[-_]page|fw-portfolio|cpt_portfolio|jetpack-portfolio|astra-portfolio|case[-_]stud(?:y|ies)|works?|our[-_]works?|nproject|[a-z]{2,6}[-_](?:project|portfolio)s?|project[-_]?(?:item|page|post)s?|featured[-_]?(?:project|work)s?|completed[-_]projects?|recent[-_]projects?|showcase|us_portfolio|bdg?_portfolio|et_portfolio|themify_portfolio|gallery_project|care-projects|mc-projects|what-we-build)$',re.I)
def lines(h):
    t=P(h); im=len(set(re.findall(r'[^\s"\'()<>\\,]{3,300}\.(?:jpe?g|png|webp|avif)',h,re.I)))
    x=t.css_first('title'); ti=(x.text() if x else '').strip()[:160]
    t.strip_tags(['script','style','noscript','template','svg','head','nav','header','footer','form']); b=t.body
    return ti,im,[re.sub(r'\s+',' ',l).strip() for l in (b.text(separator='\n') if b else '').split('\n') if l.strip()]
async def site(s,sem,d,L,out):
    async with sem:
        pg=[]
        for u,dt,ti in L:
            st,uu,h,hd=await get(s,u,22,2500000)
            if st==200 and h:
                try: a,im,x=lines(re.sub(r'data:[a-z]+/[a-z+.\-]+;base64,[A-Za-z0-9+/=]+','',h)); pg.append(dict(u=uu,d=dt,ti=ti or a,im=im,l=x))
                except Exception: pass
        c=collections.Counter(l for p in pg for l in set(p['l']))
        for p in pg:
            p['t']='\n'.join(l for l in p['l'] if len(pg)==1 or c[l]<2)[:6000]; p.pop('l')
        if pg: out.write(json.dumps(dict(d=d,p=pg))+'\n')
async def main(inp,outp):
    X=json.load(open(inp)); out=gzip.open(outp,'wt'); sem=asyncio.Semaphore(50); T=time.time(); con=aiohttp.TCPConnector(limit=100,limit_per_host=2,ssl=ssl.create_default_context())
    async with aiohttp.ClientSession(headers={'User-Agent':UA},connector=con,trust_env=True) as s:
        await asyncio.gather(*[asyncio.wait_for(site(s,sem,d,L,out),240) for d,L in X],return_exceptions=True)
    out.close(); print(len(X),'sites',round(time.time()-T),'s')
if __name__=='__main__': asyncio.run(main(sys.argv[1],sys.argv[2]))
