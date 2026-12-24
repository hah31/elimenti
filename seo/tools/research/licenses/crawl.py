"""Read each contractor's homepage and up to six more pages (contact, about, credentials, FAQ, services).
Usage: python3 crawl.py IN.json OUT.jsonl.gz [concurrency] [limit]
Stores text, not judgments: analysis runs on the stored text, so definitions can change without refetching."""
import asyncio, aiohttp, gzip, json, sys, re, time, urllib.parse, os, ssl, random
from selectolax.lexbor import LexborHTMLParser as HTMLParser
UA='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Mobile Safari/537.36'
H={'User-Agent':UA,'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8','Accept-Language':'en-US,en;q=0.9'}
WANT=[('lic',re.compile(r'licen[sc]|credential|certif|insur|bonded|accredit',re.I)),('contact',re.compile(r'contact|get-in-touch|reach-us|estimate|quote',re.I)),('about',re.compile(r'about|who-we-are|our-story|our-company|company|our-team|meet',re.I)),('faq',re.compile(r'\bfaqs?\b|questions|why-(choose|us)',re.I)),('service',re.compile(r'service|what-we-do|residential|commercial',re.I))]
SKIP=re.compile(r'\.(pdf|jpe?g|png|gif|webp|svg|zip|docx?|xlsx?|mp4|mov|ics)(\?|$)|/(wp-login|wp-admin|cart|checkout|my-account|feed)|^(mailto|tel|sms|javascript|data):',re.I)
MAXB=3_000_000
def parse(html):
    t=HTMLParser(html); o={}
    o['title']=(t.css_first('title').text() if t.css_first('title') else '')[:300]
    def meta(n):
        for m in t.css('meta'):
            if (m.attributes.get('name') or m.attributes.get('property') or '').lower()==n: return (m.attributes.get('content') or '')[:600]
        return None
    o['desc']=meta('description'); o['vp']=meta('viewport'); o['robots']=meta('robots'); o['gen']=meta('generator'); o['ogsite']=meta('og:site_name')
    o['ld']=[s.text()[:6000] for s in t.css('script') if (s.attributes.get('type') or '').lower()=='application/ld+json'][:8]
    links=[]
    for a in t.css('a'):
        h=a.attributes.get('href')
        if h: links.append((h.strip()[:500],re.sub(r'\s+',' ',a.text())[:80]))
    o['links']=links[:400]
    o['imgs']=[(i.attributes.get('src') or i.attributes.get('data-src') or i.attributes.get('data-lazy-src') or '')[:300] for i in t.css('img')][:150]
    o['attr']=' | '.join(x for x in ([(i.attributes.get('alt') or '') for i in t.css('img')]+[(e.attributes.get('aria-label') or '') for e in t.css('[aria-label]')]+[(e.attributes.get('title') or '') for e in t.css('[title]')]) if x and x.strip())[:20000]
    o['h1']=[re.sub(r'\s+',' ',h.text()).strip()[:200] for h in t.css('h1')][:4]
    o['form']=bool(t.css_first('form textarea') or t.css_first('form input[type=email]'))
    o['iframes']=[(f.attributes.get('src') or '')[:200] for f in t.css('iframe')][:10]
    t.strip_tags(['script','style','noscript','template','svg'])
    b=t.body
    o['text']=re.sub(r'[ \t\r\f\v\u00a0\u200b]+',' ',re.sub(r'\s*\n\s*','\n',b.text(separator=' ') if b else ''))[:120000]
    return o
class Net:
    def __init__(s,sess): s.s=sess
    async def get(s,url,tmo=25):
        t0=time.time()
        try:
            async with s.s.get(url,timeout=aiohttp.ClientTimeout(total=tmo,sock_connect=15),max_redirects=8,allow_redirects=True) as r:
                ct=r.headers.get('content-type','')
                b=b''
                if 'html' in ct or 'xml' in ct or 'text' in ct or not ct:
                    async for ch in r.content.iter_chunked(65536):
                        b+=ch
                        if len(b)>MAXB: break
                enc=r.charset or 'utf-8'
                try: tx=b.decode(enc,'replace')
                except LookupError: tx=b.decode('utf-8','replace')
                return {'st':r.status,'url':str(r.url),'ct':ct[:60],'n':len(b),'ms':round(1000*(time.time()-t0)),'html':tx,'hd':{k.lower():v[:200] for k,v in r.headers.items() if k.lower() in ('server','x-powered-by','x-wix-request-id','x-shopify-stage','cf-mitigated','x-generator','x-pingback','via')},'hist':[str(h.url) for h in r.history][:6]}
        except aiohttp.ClientConnectorCertificateError as e: return {'err':'cert','msg':str(e)[:200]}
        except aiohttp.ClientHttpProxyError as e: return {'err':f'proxy{e.status}','msg':str(e.message)[:150]}
        except asyncio.TimeoutError: return {'err':'timeout'}
        except aiohttp.TooManyRedirects: return {'err':'redirects'}
        except aiohttp.ClientError as e: return {'err':'client','msg':(type(e).__name__+' '+str(e))[:200]}
        except Exception as e: return {'err':'other','msg':(type(e).__name__+' '+str(e))[:200]}
async def dns(net,h):
    out={}
    for t in ('A','AAAA'):
        r=await net.get(f'https://dns.google/resolve?name={h}&type={t}',15)
        try: j=json.loads(r.get('html','')); out[t]=(j.get('Status'),[a['data'] for a in j.get('Answer',[]) if a.get('type') in (1,28)][:4])
        except Exception: out[t]=(None,[])
    return out
async def robots(net,base):
    r=await net.get(base+'/robots.txt',12)
    return r['html'][:20000] if r.get('st')==200 and 'text/plain' in r.get('ct','') else ''
def rules(txt):
    """Disallow rules for all crawlers (User-agent: *)."""
    dis=[]; ua=[]; last=None
    for ln in txt.splitlines():
        ln=ln.split('#')[0].strip()
        if ':' not in ln: continue
        k,v=[x.strip() for x in ln.split(':',1)]; k=k.lower()
        if k=='user-agent':
            if last!='user-agent': ua=[]
            ua.append(v.lower())
        elif k=='disallow' and '*' in ua and v: dis.append(v)
        last=k
    return dis
def allowed(path,dis):
    for d in dis:
        rx='^'+re.escape(d).replace(r'\*','.*').replace(r'\$','$')
        if re.search(rx,path): return False
    return True
async def site(net,s):
    u=s['url'].strip(); u=u if '://' in u else 'http://'+u
    p=urllib.parse.urlparse(u); host=p.netloc
    out={'site':s['site'],'st':s['st'],'pages':[]}
    first=f'https://{host}{p.path or "/"}' if not re.search(r'utm_|gclid|fbclid',p.query) and len(p.path)<=1 else f'https://{host}/'
    r=await net.get(first)
    if r.get('err') and r['err'] not in ('cert',):
        alt=host[4:] if host.startswith('www.') else 'www.'+host
        r2=await net.get(f'https://{alt}/')
        if not r2.get('err'): r=r2; out['alt']=True
        else:
            out['dns']=await dns(net,host); out['dns_alt']=await dns(net,alt)
            if r2.get('err')=='cert': r=r2
    if r.get('err'):
        out['err']=r['err']; out['msg']=r.get('msg'); return out
    html=r.pop('html'); out['raw_n']=len(html); out['home']={k:v for k,v in r.items()}
    out['html']=html[:400000]
    pg=parse(html); pg['u']=r['url']; pg['k']='home'; pg['s']=r['st']; out['pages'].append(pg)
    if r['st']>=400: return out
    fu=urllib.parse.urlparse(r['url']); base=f'{fu.scheme}://{fu.netloc}'
    rb=await robots(net,base); dis=rules(rb); out['robots_block_all']=('/' in dis); out['robots_n']=len(rb)
    seen={r['url'].split('#')[0].rstrip('/')}; pick=[]
    cand=[]
    for h,t in pg['links']:
        if SKIP.search(h): continue
        a=urllib.parse.urljoin(r['url'],h).split('#')[0]; q=urllib.parse.urlparse(a)
        if q.netloc.replace('www.','')!=fu.netloc.replace('www.','') or q.scheme not in ('http','https'): continue
        a='https://'+a.split('://',1)[1]
        if a.rstrip('/') in seen or not allowed(q.path or '/',dis): continue
        seen.add(a.rstrip('/')); cand.append((a,q.path.lower()+' '+t.lower()))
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
        q=await net.get(a,20)
        if q.get('err'): out['pages'].append({'u':a,'k':k,'err':q['err']}); continue
        g=parse(q.pop('html')); 
        out['pages'].append({'u':q['url'],'k':k,'s':q['st'],'title':g['title'],'text':g['text'],'attr':g['attr'],'ld':g['ld'],'iframes':g['iframes']})
    return out
async def main(inp,outp,conc=30,limit=0):
    S=json.load(open(inp)); done=set()
    if os.path.exists(outp):
        try:
            for ln in gzip.open(outp,'rt'): done.add(json.loads(ln)['site'])
        except Exception as e: print('resume note',e)
    S=[s for s in S if s['site'] not in done]
    if limit: S=S[:limit]
    ctx=ssl.create_default_context()
    con=aiohttp.TCPConnector(limit=conc*2,limit_per_host=2,ssl=ctx,ttl_dns_cache=300,enable_cleanup_closed=True)
    q=asyncio.Queue(); [q.put_nowait(s) for s in S]; n=0; t0=time.time(); f=gzip.open(outp,'at',compresslevel=5)
    async with aiohttp.ClientSession(connector=con,headers=H,trust_env=True,cookie_jar=aiohttp.DummyCookieJar(),max_line_size=32768,max_field_size=65536) as sess:
        net=Net(sess)
        async def w():
            nonlocal n
            while True:
                try: s=q.get_nowait()
                except asyncio.QueueEmpty: return
                try: o=await asyncio.wait_for(site(net,s),200)
                except asyncio.TimeoutError: o={'site':s['site'],'st':s['st'],'err':'site_timeout','pages':[]}
                except Exception as e: o={'site':s['site'],'st':s['st'],'err':'crash','msg':repr(e)[:200],'pages':[]}
                f.write(json.dumps(o)+'\n'); n+=1
                if n%100==0: f.flush(); print(n,'of',len(S),round(time.time()-t0),'s',flush=True)
        await asyncio.gather(*[w() for _ in range(conc)])
    f.close(); print('done',n,round(time.time()-t0),'s')
if __name__=='__main__':
    a=sys.argv; asyncio.run(main(a[1],a[2],int(a[3]) if len(a)>3 else 30,int(a[4]) if len(a)>4 else 0))
