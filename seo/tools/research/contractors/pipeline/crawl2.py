"""Read one contractor website: the homepage, and on WordPress the public dates of its photos, page edits, posts and every project. Text and dates only."""
import re,random,asyncio,aiohttp,json,ssl,urllib.parse,time,gzip,sys,os
from selectolax.lexbor import LexborHTMLParser as P
from crawl1 import get,disallowed,ok,UA,PT,NOPT
STK=re.compile(r'(shutterstock|istock|adobe_?stock|depositphotos|dreamstime|gettyimages|pexels|unsplash|pixabay|bigstock|123rf|canstock|stocksy|envato|freepik|stock-?photo|nsplsh_|/isteam/stock/|/isteam/getty/|/isteam/ip/static/stock)',re.I)
IMG=re.compile(r'[^\s"\'()<>\\,]{3,300}\.(?:jpe?g|png|webp|avif)',re.I)
FREE=re.compile(r'[a-z0-9._%+\-]{2,40}@(gmail|yahoo|aol|hotmail|outlook|comcast|att|sbcglobal|msn|icloud|bellsouth|verizon|live|me|cox|charter|earthlink|ymail|protonmail|mac)\.(?:com|net)\b',re.I)
def feats(h,t,o):
    x=t.css_first('title'); o['title']=re.sub(r'\s+',' ',x.text() if x else '').strip()[:200]
    o['h1']=[re.sub(r'\s+',' ',a.text()).strip()[:160] for a in t.css('h1')][:3]
    M={}
    for m in t.css('meta'):
        k=(m.attributes.get('name') or m.attributes.get('property') or '').lower()
        if k and k not in M: M[k]=(m.attributes.get('content') or '')[:300]
    o['desc']=M.get('description',''); o['gen']=M.get('generator','')[:60]; o['robots']=M.get('robots',''); o['vp']='viewport' in M
    L=[]; tel=0; mail=[]
    for a in t.css('a'):
        hr=(a.attributes.get('href') or '').strip()
        if hr.lower().startswith('tel:'): tel+=1; continue
        if hr.lower().startswith('mailto:'): mail.append(hr[7:60].split('?')[0].lower()); continue
        if hr and len(hr)<260 and not hr.lower().startswith('javascript'): L.append((hr,re.sub(r'\s+',' ',a.text()).strip()[:60]))
    o['tel']=tel; o['mail']=mail[:4]; o['links']=L[:220]; o['forms']=len(t.css('form')); o['ifr']=len(t.css('iframe'))
    ims=set(IMG.findall(h)); o['nimg']=len(ims); s=[u for u in ims if STK.search(u)]; o['stock']=[u.split('/')[-1][:90] for u in s][:4]; o['nstock']=len(s)
    o['ld']='application/ld+json' in h
    t.strip_tags(['script','style','noscript','template','svg','head']); b=t.body; x=re.sub(r'\s+',' ',b.text(separator=' ') if b else '')
    o['words']=len(x.split()); o['text']=x[:6000]; o['foot']=x[-1500:] if len(x)>6000 else ''
    cy=[int(y) for y in re.findall(r'(?:©|&copy;|\(c\)|copyright)[^0-9]{0,40}(?:19|20)\d\d\s*[-–—]\s*((?:19|20)\d\d)',x,re.I)]+[int(y) for y in re.findall(r'(?:©|&copy;|\(c\)|copyright)[^0-9]{0,40}((?:19|20)\d\d)',x,re.I)]+[int(y) for y in re.findall(r'((?:19|20)\d\d)\s*(?:©|copyright)',x,re.I)]
    o['cy']=max(cy) if cy else None
    o['phone']=len(re.findall(r'(?<!\d)(?:\+?1[\s.\-]?)?\(?[2-9]\d{2}\)?[\s.\-]{1,3}\d{3}[\s.\-]{1,2}\d{4}(?!\d)',x)); o['free']=[m.group(0).lower()[:60] for m in FREE.finditer(x)][:2]
    o['lorem']=bool(re.search(r'lorem ipsum',x,re.I)); o['jawp']=bool(re.search(r'just another wordpress site',h,re.I))
async def one(s,sem,d,cat,out):
    async with sem:
        o=dict(d=d,cat=cat); st,u,h,hd=await get(s,'https://'+d+'/'); o['tls']=1
        if st==0: o['e1']=u; st,u,h,hd=await get(s,'http://'+d+'/'); o['tls']=0
        o.update(st=st,u=u,n=len(h))
        if st==200 and h:
            h=re.sub(r'data:[a-z]+/[a-z+.\-]+;base64,[A-Za-z0-9+/=]+','',h); low=h.lower()
            try: feats(h,P(h),o)
            except Exception as e: o['perr']=str(e)[:60]
            o['sv']=(hd.get('server') or '')[:30]; o['wp']='wp-content' in low or 'wp-json' in low
            o['plat']=next((n for n,k in (('wix','static.wixstatic.com'),('squarespace','static1.squarespace.com'),('godaddy','img1.wsimg.com'),('duda','irp.cdn-website.com'),('duda','multiscreensite'),('weebly','editmysite.com'),('webflow','data-wf-site'),('shopify','cdn.shopify.com'),('joomla','/media/jui/'),('joomla','joomla'),('drupal','drupal')) if k in low),'') if not o['wp'] else 'wordpress'
            if o['wp']:
                pu=urllib.parse.urlparse(u); base=f'{pu.scheme}://{pu.netloc}'
                rs,_,rt,_=await get(s,base+'/robots.txt',10,60000); dis=disallowed(rt) if rs==200 and '<html' not in rt[:300].lower() else []
                m=re.search(r'<link[^>]+rel=["\']https://api\.w\.org/["\'][^>]+href=["\']([^"\']+)',h); root=(m.group(1) if m else base+'/wp-json/')
                q='?' not in root; root=root.rstrip('/')
                if q and ok(urllib.parse.urlparse(root).path+'/wp/v2/media',dis):
                    async def j(path,cap=900000):
                        x=await get(s,root+path,22,cap)
                        try: return x[0],json.loads(x[2]),x[3].get('X-WP-Total')
                        except Exception: return x[0],None,None
                    a,b,n=await j('/wp/v2/media?per_page=1&_fields=date&media_type=image'); o['media']=[a,b[0].get('date') if isinstance(b,list) and b else None,n]
                    if a==200 and o['media'][1]:
                        a,b,n=await j('/wp/v2/media?per_page=1&_fields=date&media_type=image&order=asc'); o['media0']=b[0].get('date') if isinstance(b,list) and b else None
                        a,b,n=await j('/wp/v2/pages?per_page=1&orderby=modified&_fields=modified'); o['pages']=[a,b[0].get('modified') if isinstance(b,list) and b else None,n]
                        a,b,n=await j('/wp/v2/posts?per_page=1&_fields=date'); o['posts']=[a,b[0].get('date') if isinstance(b,list) and b else None,n]
                        a,b,n=await j('/wp/v2/types'); pr=[]
                        if isinstance(b,dict) and a==200:
                            for k,v in b.items():
                                if not isinstance(v,dict): continue
                                nm=v.get('name') or ''; rb=v.get('rest_base')
                                if rb and k not in('post','page','attachment') and (PT.search(k) or PT.search(nm)) and not NOPT.search(k):
                                    a,b2,n=await j(f'/wp/v2/{rb}?per_page=100&_fields=date,modified,link,title')
                                    if a==200 and isinstance(b2,list) and b2: pr.append(dict(k=k,nm=nm,n=n,x=[[e.get('date','')[:10],(e.get('modified') or '')[:10],e.get('link'),((e.get('title') or {}).get('rendered') or '')[:80]] for e in b2 if isinstance(e,dict)]))
                        o['proj']=pr
        out.write(json.dumps(o)+'\n')
async def main(items,outp,conc):
    done=set()
    if os.path.exists(outp):
        try:
            for l in gzip.open(outp,'rt'): done.add(json.loads(l)['d'])
        except Exception as e: print('resume',e)
    items=[x for x in items if x[0] not in done]; print(len(items),'to read',flush=True)
    out=gzip.open(outp,'at'); sem=asyncio.Semaphore(conc); con=aiohttp.TCPConnector(limit=conc*2,ssl=ssl.create_default_context(),ttl_dns_cache=300); T=time.time(); n=0
    async with aiohttp.ClientSession(headers={'User-Agent':UA,'Accept-Language':'en-US,en;q=0.9'},connector=con,trust_env=True,cookie_jar=aiohttp.DummyCookieJar()) as s:
        q=asyncio.Queue(); [q.put_nowait(x) for x in items]; c=[0]
        async def w():
            while True:
                try: d,ct=q.get_nowait()
                except asyncio.QueueEmpty: return
                try: await asyncio.wait_for(one(s,sem,d,ct,out),110)
                except BaseException as e:
                    if isinstance(e,asyncio.CancelledError): raise
                    out.write(json.dumps(dict(d=d,cat=ct,st=-1,u=type(e).__name__))+'\n')
                c[0]+=1
                if c[0]%500==0: out.flush(); print(c[0],round(time.time()-T),'s',flush=True)
        await asyncio.gather(*[w() for _ in range(conc)])
    out.close(); print('done',flush=True)
if __name__=='__main__': asyncio.run(main(json.load(open(sys.argv[1])),sys.argv[2],int(sys.argv[3])))
