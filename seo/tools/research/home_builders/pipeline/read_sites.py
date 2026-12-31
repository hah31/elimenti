"""Read each custom home builder's website: homepage plus up to ~15 pages that are most likely to answer a family's questions.
Stores text, not judgments, so definitions can change without refetching. Respects robots.txt, never tries to pass a bot check,
and sends Squarespace-hosted sites through a slow lane because they share servers."""
import asyncio, aiohttp, gzip, json, sys, re, time, urllib.parse, os, ssl, random
from selectolax.lexbor import LexborHTMLParser as P
UA='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Mobile Safari/537.36'
H={'User-Agent':UA,'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8','Accept-Language':'en-US,en;q=0.9'}
SKIP=re.compile(r'\.(pdf|jpe?g|png|gif|webp|svg|zip|docx?|xlsx?|mp4|mov|ics|css|js|xml|json)(\?|$)|/(wp-login|wp-admin|cart|checkout|my-account|feed|wp-json|tag|category|author|page/\d|search|login|account|privacy|terms|cookie|sitemap|accessibility)\b|^(mailto|tel|sms|javascript|data|fax):',re.I)
C=[('cost',2,r'(^|[^a-z])(cost|costs|pric(e|es|ing)|budget|budgeting|per[- ]sq|square[- ]foot|how[- ]much|afford|investment)([^a-z]|$)'),
('contract',2,r'cost[- ]plus|fixed[- ]price|contract(?!or)|allowance|change[- ]order|open[- ]book|transparen'),
('time',1,r'how[- ]long|time-?\s?line|time-?\s?frame'),
('process',2,r'process|how[- ](it|we)[- ](works?|build)|our[- ]approach|what[- ]to[- ]expect|\bsteps?\b|journey|road-?\s?map|build(ing)?[- ]with[- ](us|a)|client[- ]experience|the[- ]experience|getting[- ]started'),
('faq',1,r'\bfaqs?\b|frequently|questions'),
('about',2,r'about|our[- ]story|who[- ]we[- ]are|\bteam\b|\bmeet\b|our[- ]company|history|our[- ]people|leadership'),
('warranty',1,r'warrant|after[- ]?care|service[- ]request'),
('reviews',1,r'testimonial|reviews?|what[- ](our[- ])?(clients|customers|homeowners)|client[- ]stor|references|praise|happy'),
('contact',1,r'contact|get[- ]in[- ]touch|consultation|inquir|enquir|start[- ](your|a|here)|request|connect|lets[- ]talk'),
('portfolio',1,r'portfolio|galler|projects?|our[- ]homes|our[- ]work|featured|completed|recent[- ]work|custom[- ]homes?$'),
('finance',1,r'financ|\bloans?\b|lend(er|ing)|mortgage'),
('lot',1,r'(your|build[- ]on|find|buy)[- a-z]{0,12}(lot|land)|\blots?\b|\bland\b|home-?sites?'),
('service',3,r'custom[- ]home|services?|why[- ](us|choose|build)|what[- ]we[- ]do|design[- ]?(and[- ])?build|features|included|specification|standard|energy|green|building[- ]science|quality')]
C=[(k,n,re.compile(r,re.I)) for k,n,r in C]
PROJ=re.compile(r'/(portfolio|portfolio-item|portfolio-items|projects?|galler(y|ies)|our-homes|homes|our-work|work|custom-homes|featured[a-z-]*|completed[a-z-]*|avada_portfolio|project_category|houses)/[^/]{3,}',re.I)
BLOG=re.compile(r'/(blog|news|post|posts|articles?|journal|insights|resources)/|/20[12]\d/\d\d/',re.I)
PHASE=int(os.environ.get('PHASE','1'))
AIB=['gptbot','oai-searchbot','chatgpt-user','claudebot','claude-user','claude-searchbot','perplexitybot','google-extended','ccbot','bytespider','applebot-extended','meta-externalagent','amazonbot']
WS=re.compile(r'[ \t\r\f\v\u00a0\u200b\u200c\u200d\ufeff]+')
def clean(s): return re.sub(r'\s*\n\s*','\n',WS.sub(' ',s)).strip()
def one(s,n=160): return re.sub(r'\s+',' ',s or '').strip()[:n]
def parse(html,home=False):
    t=P(html); o={}
    x=t.css_first('title'); o['title']=one(x.text() if x else '',250)
    M={}
    for m in t.css('meta'):
        k=(m.attributes.get('name') or m.attributes.get('property') or '').lower()
        if k and k not in M: M[k]=(m.attributes.get('content') or '')[:500]
    o['desc']=M.get('description',''); o['gen']=M.get('generator',''); o['vp']='viewport' in M; o['robots']=M.get('robots',''); o['pub']=M.get('article:modified_time') or M.get('article:published_time')
    L=[]; seen=set()
    for a in t.css('a'):
        h=(a.attributes.get('href') or '').strip()
        if h and len(h)<500: L.append((h,one(a.text(),80)))
    o['links']=L[:500]
    o['h1']=[one(h.text()) for h in t.css('h1')][:4]; o['h2']=[one(h.text(),120) for h in t.css('h2')][:14]
    F=[]
    for f in t.css('form')[:6]:
        f1={'n':0,'labels':[],'opts':[]}
        for i in f.css('input,textarea,select'):
            ty=(i.attributes.get('type') or i.tag).lower()
            if ty in('hidden','submit','button','search','image'): continue
            f1['n']+=1
            for k in ('placeholder','aria-label','name'):
                v=i.attributes.get(k)
                if v: f1['labels'].append(one(v,60)); break
            if i.tag=='select': f1['opts'].append([one(q.text(),40) for q in i.css('option')][:14])
        f1['labels']+=[one(l.text(),60) for l in f.css('label,legend')][:25]
        if f1['n']>=2: F.append(f1)
    o['forms']=F[:3]; o['iframes']=[(f.attributes.get('src') or f.attributes.get('data-src') or '')[:180] for f in t.css('iframe')][:8]
    im=t.css('img'); o['img']=len(im); o['alt']=sum(1 for i in im if len((i.attributes.get('alt') or '').strip())>3)
    if home:
        nav=[]
        for sel in ('nav a','header a','[role=navigation] a','.menu a','[class*=nav] a'):
            for a in t.css(sel):
                x=one(a.text(),40)
                if x and x.lower() not in [n.lower() for n in nav]: nav.append(x)
            if len(nav)>=3: break
        o['nav']=nav[:24]
        o['btn']=[one(b.text(),50) for b in t.css('a[class*=btn],a[class*=button],button,a[class*=Button],a[role=button],[class*=btn] a,[class*=button] a,[data-testid*=button] a') if one(b.text(),50)][:10]
        o['fonts']=re.findall(r'fonts\.googleapis\.com/css2?\?([^"\'<> ]{5,400})',html)[:4]; o['ff']=[x[0] for x in __import__('collections').Counter(re.findall(r'font-family:\s*["\']?([A-Za-z][A-Za-z0-9 \-]{2,30})',html)).most_common(6)]
        low=html.lower()
        o['sig']={k:bool(re.search(v,low)) for k,v in {'slider':r'rev_slider|rs-module|swiper-container|swiper-wrapper|flexslider|slick-slide|owl-carousel|metaslider|smart-?slider|n2-ss|slideshow|carousel','video':r'<video|vimeo\.com/video|youtube\.com/embed|background-video|wixui-video','houzz':r'houzz\.com','insta':r'instagram\.com','fb':r'facebook\.com','buildertrend':r'buildertrend','coconstruct':r'co-?construct','jobtread':r'jobtread','nahb':r'\bnahb\b','ga':r'gtag\(|google-analytics|googletagmanager','ld':r'application/ld\+json','localbiz':r'"@type"\s*:\s*"?\[?"?(homeandconstructionbusiness|generalcontractor|localbusiness|homebuilder|organization)','chat':r'tawk\.to|intercom|drift\.com|livechat|podium|birdeye'}.items()}
        o['tel']=len(re.findall(r'href=["\']tel:',low))
    t.strip_tags(['script','style','noscript','template','svg','head'])
    b=t.body; o['text']=clean(b.text(separator='\n') if b else '')[:45000]
    return o
class Net:
    def __init__(s,ss): s.s=ss; s.lock=asyncio.Lock(); s.next=0.0
    async def slot(s,gap):
        async with s.lock:
            now=time.time(); w=max(0,s.next-now); s.next=max(now,s.next)+gap
        if w: await asyncio.sleep(w)
    async def raw(s,u,tmo,cap):
        try:
            async with s.s.get(u,timeout=aiohttp.ClientTimeout(total=tmo,sock_connect=12),max_redirects=8) as r:
                b=b''
                async for c in r.content.iter_chunked(131072):
                    b+=c
                    if len(b)>cap: break
                return {'st':r.status,'url':str(r.url),'ct':r.headers.get('content-type','')[:50],'sv':r.headers.get('server','')[:40].lower(),'xp':r.headers.get('x-powered-by','')[:40],'html':b.decode(r.charset or 'utf-8','replace') if not u.endswith('.gz') else ''}
        except Exception as e: return {'err':type(e).__name__}
    async def get(s,u,site,tmo=25,cap=2_500_000):
        for a in range(4):
            if site.get('sq'): await s.slot(0.27)
            r=await s.raw(u,tmo,cap)
            if 'squarespace' in r.get('sv',''): site['sq']=True
            if r.get('st')==429:
                if site.get('sq') and PHASE==1: return r
                await asyncio.sleep(6+5*a+random.random()*4); continue
            return r
        return r
def rules(txt):
    dis=[]; ua=[]; last=None; ai=set()
    for ln in txt.splitlines():
        ln=ln.split('#')[0].strip()
        if ':' not in ln: continue
        k,v=[x.strip() for x in ln.split(':',1)]; k=k.lower()
        if k=='user-agent':
            if last!='user-agent': ua=[]
            ua.append(v.lower())
        elif k=='disallow' and v:
            if '*' in ua: dis.append(v)
            if v=='/':
                for b in AIB:
                    if b in ua: ai.add(b)
        last=k
    return dis,sorted(ai)
def allowed(p,dis):
    for d in dis:
        if re.match(re.escape(d).replace(r'\*','.*').replace(r'\$','$'),p): return False
    return True
async def site(net,s):
    k=s['key']; o={'key':k}; S={'sq':PHASE==2}
    urls=[s['url']] if '/' in k else [s['url'] if s['url'].startswith('https') else 'https://'+urllib.parse.urlparse(s['url']).netloc+'/', f'http://{k}/']
    r={'err':'none'}
    for u in urls:
        r=await net.get(u,S)
        if not r.get('err'): break
    if r.get('err'): o['err']=r['err']; return o
    if S.get('sq') and PHASE==1: return {'key':k,'defer':1}
    html=r['html']; o.update(st=r['st'],url=r['url'],sv=r['sv'],xp=r['xp'],n=len(html)); 
    if r['st']>=400: return o
    pg=parse(html,True); pg['u']=r['url']; pg['k']='home'; o['html']=html[:350000]; o['pages']=[pg]
    fu=urllib.parse.urlparse(r['url']); base=f'{fu.scheme}://{fu.netloc}'; h0=fu.netloc.replace('www.','')
    rb=await net.get(base+'/robots.txt',S,12,60000); txt=rb.get('html','') if rb.get('st')==200 and '<html' not in rb.get('html','')[:300].lower() else ''
    dis,ai=rules(txt); o['ai_block']=ai; o['robots_all']='/' in dis
    sm=re.findall(r'(?im)^\s*sitemap:\s*(\S+)',txt)[:4] or [base+'/sitemap.xml',base+'/wp-sitemap.xml']
    U={}; q=list(sm); n=0; got=0
    while q and n<9:
        x=q.pop(0); n+=1
        if x.endswith('.gz'): continue
        rr=await net.get(x,S,18,3_000_000)
        if rr.get('st')!=200: continue
        z=rr['html']; got+=1
        if '<sitemapindex' in z[:2000]:
            ch=re.findall(r'<loc>\s*(?:<!\[CDATA\[)?\s*([^<\]\s]+)',z)
            ch=[c.replace('&amp;','&') for c in ch if not re.search(r'categor|tag|author|image|video|product',c,re.I)]
            ch.sort(key=lambda c:0 if re.search(r'page|portfolio|project|galler|home',c,re.I) else 1); q=ch[:6]+q
        else:
            for m in re.finditer(r'<url>([\s\S]*?)</url>',z):
                l=re.search(r'<loc>\s*(?:<!\[CDATA\[)?\s*([^<\]\s]+)',m.group(1)); d=re.search(r'<lastmod>\s*(?:<!\[CDATA\[)?\s*([0-9\-]{10})',m.group(1))
                if l and len(U)<4000: U[l.group(1).replace('&amp;','&')]=d.group(1) if d else ''
        if '/sitemap.xml' in x and got and U and len(sm)==2: break
    o['sm']={'n':len(U),'proj':sum(1 for u in U if PROJ.search(u)),'blog':sum(1 for u in U if BLOG.search(u)),'last':max([v for v in U.values() if v] or ['']),'found':got}
    cand=[]; seen={r['url'].split('#')[0].rstrip('/')}
    def add(u,t):
        q1=urllib.parse.urlparse(u)
        if q1.scheme not in('http','https') or q1.netloc.replace('www.','')!=h0 or SKIP.search(u): return
        a='https://'+u.split('://',1)[1].split('#')[0]
        if a.rstrip('/') in seen or not allowed(q1.path or '/',dis): return
        seen.add(a.rstrip('/')); cand.append((a,urllib.parse.unquote(q1.path).lower().replace('_','-'),t.lower()))
    for h,t in pg['links']:
        try: add(urllib.parse.urljoin(r['url'],h),t)
        except Exception: pass
    for u in U: add(u,'')
    pick=[]; P2=set(); sq=S.get('sq'); cap=10 if sq else 14
    for k1,nn,rx in C:
        n=0
        for a,p,t in cand:
            if a in P2: continue
            deep=p.rstrip('/').rsplit('/',1)[-1]
            if rx.search(deep) or (t and len(t)<45 and rx.search(t)) or (k1 in('cost','contract','time','process','faq','warranty') and rx.search(p)):
                if k1 in('about','service','contact','reviews') and BLOG.search(p): continue
                pick.append((a,k1)); P2.add(a); n+=1
                if n>=nn: break
        if len(pick)>=cap: break
    pr=[c for c in cand if c[0] not in P2 and PROJ.search(c[1]) and not BLOG.search(c[1])]
    random.Random(k).shuffle(pr); pick=pick[:cap]+[(a,'project') for a,_,_ in pr[:3]]
    if len(pick)<5:
        for a,p,t in cand:
            if a not in P2 and all(a!=x[0] for x in pick): pick.append((a,'other'))
            if len(pick)>=6: break
    o['ncand']=len(cand)
    for a,k1 in pick:
        await asyncio.sleep(0.2+random.random()*0.3)
        g=await net.get(a,S,20,2_000_000)
        if g.get('err'): o['pages'].append({'u':a,'k':k1,'err':g['err']}); continue
        if g['st']>=400 or 'html' not in g['ct']: o['pages'].append({'u':a,'k':k1,'s':g['st']}); continue
        try: q2=parse(g['html'])
        except Exception as e: continue
        q2.pop('links',None); q2['u']=g['url']; q2['k']=k1; o['pages'].append(q2)
    o['sq']=bool(sq); return o
async def main(inp,outp,conc):
    X=json.load(open(inp)); done=set()
    if os.path.exists(outp):
        try:
            for l in gzip.open(outp,'rt'): done.add(json.loads(l)['key'])
        except Exception as e: print('resume note',e)
    X=[x for x in X if x['key'] not in done]; print(len(X),'to read',flush=True)
    ctx=ssl.create_default_context(); con=aiohttp.TCPConnector(limit=conc*2,limit_per_host=2,ssl=ctx); sem=asyncio.Semaphore(conc); t0=time.time(); ok=pg=i=0
    async with aiohttp.ClientSession(headers=H,connector=con,trust_env=True,cookie_jar=aiohttp.DummyCookieJar()) as ss:
        net=Net(ss)
        async def job(x):
            async with sem:
                try: return await asyncio.wait_for(site(net,x),420)
                except Exception as e: return {'key':x['key'],'err':'job '+type(e).__name__}
        f=gzip.open(outp,'at',compresslevel=4); T=[asyncio.create_task(job(x)) for x in X]
        for z in asyncio.as_completed(T):
            r=await z; i+=1; f.write(json.dumps(r)+'\n'); ok+=bool(r.get('pages')); pg+=len(r.get('pages') or [])
            if i%200==0: f.flush(); print(i,round(time.time()-t0),'s ok',ok,'pages',pg,flush=True)
        f.close(); print('done',i,ok,pg,round(time.time()-t0),flush=True)
if __name__=='__main__': asyncio.run(main(sys.argv[1],sys.argv[2],int(sys.argv[3])))
