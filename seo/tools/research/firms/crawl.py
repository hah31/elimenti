import json,re,sys,html,time
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin,urlsplit
import requests, urllib3
from lxml import html as LH
UA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36','Accept-Language':'en-US,en;q=0.9','Accept':'text/html,application/xhtml+xml'}
E=json.load(open('exp.json')); D={}
for c,us in E.items():
    for u in us:
        d=re.sub(r'^www\.','',urlsplit(u).netloc.lower()); D.setdefault(d,{'url':u,'cities':[]})['cities'].append(c)
KEY=re.compile(r'process|faq|frequently|question|pricing|price|cost|package|how.we.work|how.it.works|our.approach|approach|web.?design|website|web.?dev|services?$|about|small.business',re.I)
SKIP=re.compile(r'\.(jpg|png|pdf|webp|zip|svg|mp4)$|/blog/|/portfolio/|/case|/tag/|/category/|/author/|/wp-|/news/|/20\d\d/|privacy|terms|login|cart',re.I)
def text(b):
    try: t=LH.fromstring(b)
    except Exception: return '',[]
    links=[(a.get('href') or '',' '.join((a.text_content() or '').split())) for a in t.iter('a')]
    for e in t.xpath('//script|//style|//noscript|//svg|//template'): 
        e.drop_tree()
    for e in t.iter('p','div','li','h1','h2','h3','h4','h5','td','br','section','tr','span'): e.tail=('\n' if e.tag!='span' else ' ')+(e.tail or '')
    return re.sub(r'[ \t\xa0]+',' ',re.sub(r'\s*\n\s*','\n',t.text_content())),links
def get(s,u):
    for k in range(2):
        try:
            r=s.get(u,headers=UA,timeout=20)
            return r
        except Exception as e: err=str(e)[:80]
    return err
def one(d):
    try: return one_(d)
    except Exception as e: return {'domain':d,**D[d],'pages':{},'err':'crash '+str(e)[:80]}
def one_(d):
    s=requests.Session(); rec={'domain':d,**D[d],'pages':{}}
    r=get(s,D[d]['url']); 
    if isinstance(r,str): r2=get(s,'https://www.'+d+'/'); r=r2
    if isinstance(r,str): rec['err']=r; return rec
    rec['status']=r.status_code; rec['final']=r.url
    if r.status_code!=200: return rec
    b=r.content[:3000000]; tx,links=text(b); rec['pages'][r.url]=tx[:60000]
    host=urlsplit(r.url).netloc.replace('www.',''); cand={}
    for h,a in links:
        try: u=urljoin(r.url,h).split('#')[0].split('?')[0]; p=urlsplit(u)
        except ValueError: continue
        if p.scheme not in('http','https') or p.netloc.replace('www.','')!=host or SKIP.search(u) or u.rstrip('/')==r.url.rstrip('/'): continue
        sc=0; q=(p.path+' '+a)
        if re.search(r'process|how.we.work|how.it.works|approach',q,re.I): sc=5
        elif re.search(r'faq|frequently|question',q,re.I): sc=5
        elif re.search(r'pric|cost|package|plans',q,re.I): sc=5
        elif re.search(r'web.?(site)?.?(design|dev)|websites?$',q,re.I): sc=4
        elif re.search(r'about|services',q,re.I): sc=2
        if sc: cand[u]=max(cand.get(u,0),sc-0.01*len(p.path))
    for u in sorted(cand,key=lambda x:-cand[x])[:9]:
        time.sleep(.4); r=get(s,u)
        if not isinstance(r,str) and r.status_code==200 and 'html' in r.headers.get('content-type','html'): rec['pages'][u]=text(r.content[:3000000])[0][:60000]
    return rec
if __name__=='__main__':
    import os
    done={json.loads(l)['domain'] for l in open('firms.jsonl')} if os.path.exists('firms.jsonl') else set()
    todo=[d for d in D if d not in done]; f=open('firms.jsonl','a'); n=0
    with ThreadPoolExecutor(20) as ex:
        from concurrent.futures import as_completed
        for r in (x.result() for x in as_completed([ex.submit(one,d) for d in todo])):
            f.write(json.dumps(r)+'\n'); f.flush(); n+=1
            if n%50==0: print(n,flush=True)
