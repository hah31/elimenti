"""Read a contractor's homepage, its pictures' addresses, and (on WordPress) the public dates of its newest photo, page edit, post and project."""
import duckdb,re,random,asyncio,aiohttp,json,ssl,urllib.parse,time,collections,gzip,sys,os
from selectolax.lexbor import LexborHTMLParser as P
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36'
PT=re.compile(r'project|portfolio|gallery|our-work|our_work|case|showcase|recent|completed|^work|works$|jobs?$',re.I)
NOPT=re.compile(r'envira|foogallery|modula|gallery_?album|slider|elementor|template|careers?|job_listing|jp_|fusion_gallery|nextgen|ngg|wpjm|openings|position|status|case_type|product',re.I)
def dom(u):
    try: h=urllib.parse.urlparse(u if '://' in u else 'http://'+u).netloc.lower().split(':')[0]
    except Exception: return ''
    return h[4:] if h.startswith('www.') else h
async def get(s,u,t=22,cap=2500000):
    try:
        async with s.get(u,timeout=aiohttp.ClientTimeout(total=t,sock_connect=10),max_redirects=6) as r:
            b=b''
            async for c in r.content.iter_chunked(131072):
                b+=c
                if len(b)>cap: break
            return r.status,str(r.url),b.decode('utf-8','replace'),r.headers
    except Exception as e: return 0,type(e).__name__,'',{}
def disallowed(txt):
    dis=[]; ua=[]; last=None
    for ln in txt.splitlines():
        ln=ln.split('#')[0].strip()
        if ':' not in ln: continue
        k,v=[x.strip() for x in ln.split(':',1)]; k=k.lower()
        if k=='user-agent':
            if last!='user-agent': ua=[]
            ua.append(v.lower())
        elif k=='disallow' and v and '*' in ua: dis.append(v)
        last=k
    return dis
def ok(path,dis):
    for d in dis:
        if re.match(re.escape(d).replace(r'\*','.*').replace(r'\$','$'),path): return False
    return True
IMG=re.compile(r'(?:https?:)?//[^\s"\'()<>\\]{1,350}?\.(?:jpe?g|png|webp|avif)(?:/v1/[^\s"\'()<>\\]{0,300})?|/[^\s"\'()<>\\]{1,300}?\.(?:jpe?g|png|webp|avif)',re.I)
async def one(s,sem,d,cat,out):
    async with sem:
        o=dict(d=d,cat=cat)
        st,u,h,hd=await get(s,'https://'+d+'/')
        if st==0: st,u,h,hd=await get(s,'http://'+d+'/')
        o.update(st=st,u=u,n=len(h))
        if st==200 and h:
            h=re.sub(r'data:[a-z]+/[a-z+.\-]+;base64,[A-Za-z0-9+/=]+','',h); low=h.lower(); 
            try: t=P(h)
            except Exception: t=None
            if t:
                x=t.css_first('title'); o['title']=(x.text() if x else '').strip()[:160]
                o['h1']=[re.sub(r'\s+',' ',a.text()).strip()[:140] for a in t.css('h1')][:3]
                m=t.css_first('meta[name="description"]'); o['desc']=(m.attributes.get('content') or '')[:300] if m else ''
                m=t.css_first('meta[name="generator"]'); o['gen']=(m.attributes.get('content') or '')[:60] if m else ''
                L=[]
                for a in t.css('a'):
                    hr=(a.attributes.get('href') or '').strip()
                    if hr and len(hr)<300: L.append((hr,re.sub(r'\s+',' ',a.text()).strip()[:50]))
                o['links']=L[:260]
            o['imgs']=list(dict.fromkeys(x.replace('\\/','/') for x in IMG.findall(h.replace('\\/','/'))))[:250]
            if t:
                t.strip_tags(['script','style','noscript','template','svg','head']); b=t.body; o['text']=re.sub(r'\s+',' ',b.text(separator=' ') if b else '')[:9000]
            o['sv']=(hd.get('server') or '')[:40]
            o['wp']='wp-content' in low or 'wp-json' in low
            pu=urllib.parse.urlparse(u); base=f'{pu.scheme}://{pu.netloc}'
            rs,_,rt,_=await get(s,base+'/robots.txt',10,60000)
            dis=disallowed(rt) if rs==200 and '<html' not in rt[:300].lower() else []
            o['rob']=[x for x in dis if x in('/','/wp-json/','/wp-json','/*')]
            if o['wp']:
                m=re.search(r'<link[^>]+rel=["\']https://api\.w\.org/["\'][^>]+href=["\']([^"\']+)',h); root=(m.group(1) if m else base+'/wp-json/')
                q='?' not in root; root=root.rstrip('/')
                rp=urllib.parse.urlparse(root).path+'/wp/v2/media'
                if q and ok(rp,dis):
                    async def j(path):
                        x=await get(s,root+path,20,500000)
                        try: return x[0],json.loads(x[2]),x[3].get('X-WP-Total')
                        except Exception: return x[0],None,None
                    a,b,n=await j('/wp/v2/media?per_page=1&_fields=date,mime_type&media_type=image'); o['media']=[a,b[0]['date'] if isinstance(b,list) and b and 'date' in b[0] else None,n]
                    if a==200:
                        a,b,n=await j('/wp/v2/pages?per_page=1&orderby=modified&_fields=modified'); o['pages']=[a,b[0]['modified'] if isinstance(b,list) and b and 'modified' in b[0] else None,n]
                        a,b,n=await j('/wp/v2/posts?per_page=1&_fields=date'); o['posts']=[a,b[0]['date'] if isinstance(b,list) and b and 'date' in b[0] else None,n]
                        a,b,n=await j('/wp/v2/types')
                        if isinstance(b,dict) and a==200:
                            o['types']=[[k,v.get('name'),v.get('rest_base')] for k,v in b.items() if isinstance(v,dict)]
                            pr=[]
                            for k,nm,rb in o['types']:
                                if rb and (PT.search(k) or PT.search(nm or '')) and not NOPT.search(k):
                                    a,b2,n=await j(f'/wp/v2/{rb}?per_page=1&_fields=date,modified,link,title')
                                    if a==200 and isinstance(b2,list): pr.append([k,nm,n,b2[0].get('date') if b2 else None,b2[0].get('link') if b2 else None])
                            o['proj']=pr
        out.write(json.dumps(o)+'\n')
async def main(items,outp,conc=70):
    done=set()
    if os.path.exists(outp):
        for l in gzip.open(outp,'rt'):
            try: done.add(json.loads(l)['d'])
            except Exception: pass
    items=[x for x in items if x[0] not in done]; print(len(items),'to read',flush=True)
    out=gzip.open(outp,'at'); sem=asyncio.Semaphore(conc); con=aiohttp.TCPConnector(limit=conc*2,ssl=ssl.create_default_context(),ttl_dns_cache=300)
    async with aiohttp.ClientSession(headers={'User-Agent':UA,'Accept-Language':'en-US,en;q=0.9'},connector=con,trust_env=True,cookie_jar=aiohttp.DummyCookieJar()) as s:
        T=time.time(); n=0
        for i in range(0,len(items),300):
            await asyncio.gather(*[asyncio.wait_for(one(s,sem,d,c,out),150) for d,c in items[i:i+300]],return_exceptions=True); n+=len(items[i:i+300]); out.flush(); print(n,round(time.time()-T),'s',flush=True)
    out.close()
if __name__=='__main__':
    asyncio.run(main(json.load(open(sys.argv[1])),sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 70))
