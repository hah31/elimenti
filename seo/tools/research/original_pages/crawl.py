import json,re,sys,concurrent.futures as cf,html,requests,urllib3
from urllib.parse import urljoin,urlparse
k,mode=sys.argv[1:3]; S=json.load(open(k+'.sample.json'))
UA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36','Accept':'text/html,application/xhtml+xml,*/*;q=0.8','Accept-Language':'en-US,en;q=0.9'}
def get(s,u,t=25):
    try:
        r=s.get(u,timeout=t,headers=UA); return r
    except Exception as e: return None
def sitemap(s,base):
    seen=set();urls=[];src=[]
    q=[]
    r=get(s,urljoin(base,'/robots.txt'))
    if r is not None and r.ok: q+=[x.strip() for x in re.findall(r'(?im)^sitemap:\s*(\S+)',r.text)]
    q+=[urljoin(base,p) for p in('/sitemap.xml','/sitemap_index.xml','/wp-sitemap.xml')]
    n=0
    while q and n<25:
        u=q.pop(0)
        if u in seen: continue
        seen.add(u);n+=1
        r=get(s,u)
        if r is None or not r.ok or '<' not in r.text[:300]: continue
        locs=[html.unescape(x.strip()) for x in re.findall(r'<loc>\s*(?:<!\[CDATA\[)?([^<\]]+)',r.text)]
        if '<sitemapindex' in r.text[:3000]: q=[x for x in locs]+q
        elif '<urlset' in r.text[:3000]: urls+=[(x,u) for x in locs]; src.append(u)
        if urls and not q: break
        if urls and all(z.endswith(('/sitemap.xml','/sitemap_index.xml','/wp-sitemap.xml')) for z in q): break
    return urls
def one(x):
    s=requests.Session(); r=get(s,x['url']) 
    if r is None or r.status_code>=400: r=get(s,'https://www.'+x['d']) or get(s,'https://'+x['d'])
    o=dict(x)
    if r is None: o['err']='no answer'; return o
    o['status']=r.status_code; o['final']=r.url; t=r.text; o['len']=len(t)
    if r.status_code>=400: o['err']='status'; return o
    o['gen']=re.findall(r'<meta[^>]+name=["\']generator["\'][^>]+content=["\']([^"\']+)',t,re.I)
    o['wp']=bool(re.search(r'/wp-(content|includes)/',t)); o['plugins']=sorted(set(re.findall(r'/wp-content/plugins/([a-z0-9_-]+)/',t,re.I)))
    o['theme']=sorted(set(re.findall(r'/wp-content/themes/([a-z0-9_-]+)/',t,re.I)))
    o['plat']=[n for n,p in dict(Squarespace='static1.squarespace|squarespace.com',Wix='wixstatic|parastorage',Shopify='cdn.shopify',Webflow='website-files|webflow',GoDaddy='img1.wsimg',Duda='multiscreensite|cdn-website.com',Weebly='editmysite').items() if re.search(p,t)]
    b=re.sub(r'<(script|style|noscript).*?</\1>',' ',t,flags=re.S|re.I); b=html.unescape(re.sub(r'<[^>]+>',' ',b)); o['text']=re.sub(r'\s+',' ',b)[:6000]
    o['title']=(re.findall(r'<title[^>]*>(.*?)</title>',t,re.S|re.I) or [''])[0].strip()[:200]
    if mode=='full':
        o['links']=sorted(set(urljoin(r.url,h) for h in re.findall(r'<a[^>]+href=["\']([^"\'#]+)',t,re.I)))[:600]
        o['sitemap']=sitemap(s,r.url)[:5000]
    else:
        o['wpfeed']=None
        if o['wp'] and not any(g.startswith('WordPress ') for g in o['gen']):
            q=get(s,urljoin(r.url,'/feed/')); 
            if q is not None and q.ok: o['wpfeed']=(re.findall(r'wordpress\.org/\?v=([\d.]+)',q.text) or [None])[0]
    return o
with cf.ThreadPoolExecutor(24) as ex, open(k+'.jsonl','w') as f:
    for o in ex.map(one,S): f.write(json.dumps(o)+'\n')
