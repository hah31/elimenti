"""Homepage basics from the stored HTML: platform, tap-to-call, email, dates, leftovers from templates, stock photos."""
import os
import sys, re, json, collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from detect import *
PLAT=[('Wix',r'static\.wixstatic\.com|wix-bolt|_wixCssImports|x-wix-request-id'),('Squarespace',r'static1\.squarespace\.com|squarespace-cdn\.com|This is Squarespace|SQUARESPACE_CONTEXT'),
 ('Shopify',r'cdn\.shopify\.com|Shopify\.theme'),('GoDaddy Website Builder',r'img1\.wsimg\.com/isteam|content="Starfield|websites\.godaddy\.com'),('Duda',r'cdn-website\.com|multiscreensite\.com|dudamobile|dmAlbum'),
 ('Webflow',r'data-wf-site=|website-files\.com'),('Weebly',r'editmysite\.com|weebly\.com/'),('Showit',r'showit\.(?:co|site)|static\.showit'),('HubSpot',r'content="HubSpot|hs-sites\.com|hubspotusercontent'),
 ('Framer',r'framerusercontent\.com'),('Drupal',r'content="Drupal|drupal-settings-json|/sites/default/files/'),('Joomla',r'content="Joomla|/media/jui/|/media/system/js/'),
 ('WordPress',r'/wp-content/|/wp-includes/|content="WordPress|wp-json')]
PLAT=[(n,re.compile(p,re.I)) for n,p in PLAT]
TEL=re.compile(r'href\s*=\s*["\']?\s*tel:',re.I)
PH=re.compile(r'(?:\+?1[\s.-]?)?\(?\b([2-9]\d{2})\)?[\s.-]?(\d{3})[\s.-](\d{4})\b')
FREE=re.compile(r'[A-Za-z0-9._%+\-]+@(gmail|yahoo|aol|hotmail|outlook|comcast|sbcglobal|msn|att|icloud|live|verizon|bellsouth|cox|ymail|me|charter|earthlink|frontier|centurylink|q|roadrunner|embarqmail|mac|optonline|juno|netzero|ameritech|pacbell|windstream|rocketmail|proton|protonmail)\.(?:com|net|me)\b',re.I)
OWNM=re.compile(r'[A-Za-z0-9._%+\-]+@([A-Za-z0-9.\-]+\.[A-Za-z]{2,})')
CF=re.compile(r'data-cfemail="([0-9a-f]+)"|/cdn-cgi/l/email-protection#([0-9a-f]+)',re.I)
def cf(h):
    try: k=int(h[:2],16); return ''.join(chr(int(h[i:i+2],16)^k) for i in range(2,len(h),2))
    except Exception: return ''
CY=re.compile(r'(?:©|&copy;|\(c\)|copyright)([^\n]{0,70})',re.I)
DUMMY=[('lorem ipsum',r'lorem ipsum'),('Wix sample address',r'500 terry fran[cç]'),('123-456-7890',r'\(?123\)?[\s.\-]456[\s.\-]7890'),('555-555-5555',r'\(?555\)?[\s.\-]555[\s.\-]5555|\(?555\)?[\s.\-]123[\s.\-]4567'),('wp tagline',r'just another wordpress site'),('hello world post',r'hello world!\s'),('sample email',r'info@mysite\.com|email@example\.com|your@email\.com|name@example|info@example\.com|youremail@'),('your company name',r'\byour company name\b|\[company name\]|\byour business name\b'),('123 main',r'\b123 (?:main|anywhere|demo) (?:st|street)\b|1234 street name|123 street')]
DUMMY=[(n,re.compile(p,re.I)) for n,p in DUMMY]
STOCK=re.compile(r'(shutterstock|istock(?:photo)?|adobe[_\-]?stock|gettyimages|depositphotos|dreamstime|bigstock|123rf|pexels|unsplash|pixabay|canstock(?:photo)?|freepik)',re.I)
SID=re.compile(r'(shutterstock|istock(?:photo)?|adobe[_\-]?stock|gettyimages|depositphotos|dreamstime|bigstock|pexels(?:-[a-z\-]+)?)[_\-%20 ]{0,4}(\d{6,11})',re.I)
SPAM=re.compile(r'\b(?:slot gacor|situs judi|judi online|togel|online casinos?|casino en ligne|buy viagra|viagra|cialis|payday loans?|essay writing service|casinos? online|porn|sildenafil|slot online|sportsbook)\b',re.I)
def basics(r):
    h=r.get('html') or ''; p=r['pages'][0]; tx=p['text']; o={}
    hd=' '.join(f'{k}: {v}' for k,v in (r.get('home') or {}).get('hd',{}).items())
    o['platform']=next((n for n,rx in PLAT if rx.search(h) or rx.search(hd)),None)
    if o['platform'] is None:
        L=' '.join(x[0] for x in p.get('links',[]))+' '.join(p.get('imgs',[]))
        o['platform']=next((n for n,rx in PLAT if rx.search(L)),'none found')
    o['tel']=bool(TEL.search(h)) or any((x[0] or '').lower().startswith('tel:') for x in p.get('links',[]))
    ph={''.join(m) for m in PH.findall(tx)}; o['phone']=bool(ph)
    al='\n'.join(q.get('text','') for q in r['pages'] if not q.get('err'))
    em=al+' '+' '.join(cf(a or b) for a,b in CF.findall(h))+' '+' '.join(x[0] for x in p.get('links',[]) if (x[0] or '').lower().startswith('mailto:'))
    o['free']=bool(FREE.search(em)); doms={d.lower().strip('.') for d in OWNM.findall(em)}
    o['ownmail']=any(r['site'].split('.')[0] in d for d in doms); o['anymail']=bool(doms)
    ys=[int(y) for m in CY.findall(tx) for y in re.findall(r'\b(19[89]\d|20[0-3]\d)\b',m)]
    o['year']=max(ys) if ys else None
    ti=(p.get('title') or '').strip(); o['title_home']=bool(re.match(r'home\b',ti,re.I)); o['no_title']=not ti
    o['no_desc']=not (p.get('desc') or '').strip(); o['no_vp']=not (p.get('vp') or '').strip(); o['noindex']=bool(re.search('noindex',p.get('robots') or '',re.I)) or bool(r.get('robots_block_all'))
    ld=' '.join(p.get('ld') or []); o['ld_local']=bool(re.search(r'"@type"\s*:\s*(?:\[[^\]]*)?"(?:LocalBusiness|HomeAndConstructionBusiness|GeneralContractor|RoofingContractor|Plumber|Electrician|HVACBusiness|HousePainter|ProfessionalService|Store|Locksmith)"',ld))
    o['form']=bool(p.get('form')); o['h1']=bool(p.get('h1'))
    o['dummy']=[n for n,rx in DUMMY if rx.search(al)]
    im=' '.join(p.get('imgs',[]))+' '+' '.join(re.findall(r'(?:src|srcset|href|content|url)\s*[=(]\s*["\']?([^"\')\s>]{5,300}\.(?:jpe?g|png|webp)[^"\')\s>]{0,40})',h[:400000],re.I))
    o['stock']=bool(STOCK.search(im)); o['sids']=sorted({(a.lower().split('-')[0].replace('_','').replace('photo',''),b) for a,b in SID.findall(im)})[:30]
    s=SPAM.findall(tx+' '+' '.join(t for _,t in p.get('links',[]))); o['spam']=len(s)
    return o
if __name__=='__main__':
    n=0; C=collections.Counter(); P=collections.Counter(); D=collections.Counter(); S=collections.defaultdict(set); ex=collections.defaultdict(list); Y=collections.Counter()
    for r in load(f'{W}/crawl/main.jsonl.gz'):
        if kind(r)!='read': continue
        n+=1; o=basics(r); P[o['platform']]+=1
        for k in ('tel','phone','free','ownmail','anymail','title_home','no_title','no_desc','no_vp','noindex','ld_local','form','h1','stock'): C[k]+=bool(o[k])
        C['phone_no_tel']+=o['phone'] and not o['tel']; C['year']+=bool(o['year']); C['old2']+=bool(o['year'] and o['year']<=2024); C['spam3']+=o['spam']>=2
        for d in o['dummy']: D[d]+=1; ex[d].append(r['site'])
        for s in o['sids']: S[s].add(r['site'])
        if o['spam']>=2: ex['spam'].append((r['site'],o['spam']))
        if o['noindex']: ex['noindex'].append(r['site'])
    print(n); print({k:f'{v} ({100*v/n:.1f}%)' for k,v in C.most_common()}); print([(k,v,round(100*v/n,1)) for k,v in P.most_common()]); print(D.most_common())
    print({k:v[:8] for k,v in ex.items()}); print('repeat stock ids',[(k,len(v)) for k,v in sorted(S.items(),key=lambda x:-len(x[1]))[:25]])
