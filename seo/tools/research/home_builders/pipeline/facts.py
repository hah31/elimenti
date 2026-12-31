"""6. Platform, menu, questions page, copyright year and hidden spam, from the homepage code."""
import os
WORK = os.path.join(os.environ['BUILDER_STUDY_DIR'], '')  # the private work folder; it names businesses, so it never goes in the repo
import sys,json,re,collections
from load import sites
from pick import cls,NM
from multiprocessing import Pool
PLAT=[('Wix',r'static\.wixstatic\.com|parastorage\.com|_wixCssImports'),('Squarespace',r'static1\.squarespace\.com|squarespace-cdn|Static\.SQUARESPACE'),('GoDaddy builder',r'img1\.wsimg\.com|Go Daddy Website Builder|GoDaddy Website Builder'),('Webflow',r'assets\.website-files\.com|cdn\.prod\.website-files|data-wf-site'),('Duda',r'irp\.cdn-website\.com|dudaone|dudamobile|multiscreensite'),('Weebly',r'editmysite\.com|weeblycloud'),('Shopify',r'cdn\.shopify\.com'),('HubSpot',r'hs-scripts\.com[^"]*"[^>]*></script>[\s\S]*hubspotusercontent|_hcms/'),('Showit',r'showit\.co|static\.showit'),('Framer',r'framerusercontent'),('Joomla',r'name="generator" content="Joomla|/media/jui/|/components/com_'),('Drupal',r'Drupal\.settings|/sites/default/files|name="Generator" content="Drupal'),('WordPress',r'/wp-content/|/wp-includes/|wp-json')]
PLAT=[(k,re.compile(v,re.I)) for k,v in PLAT]
SQFT=re.compile(r"\b\d[\d,\.]{2,7}\s?\+?\s?(?:-|–|to)?\s?(?:\d[\d,]{2,7}\s?)?(?:sq\.?\s?(?:ft|feet|foot)|square[- ]f(?:ee|oo)t|s\.?f\.?\b)",re.I)
YEAR=re.compile(r"(?:completed|built|finished|year|completion)[^.\n]{0,24}\b(?:19|20)\d\d\b|\b(?:spring|summer|fall|winter|january|february|march|april|may|june|july|august|september|october|november|december) 20\d\d\b",re.I)
ARCH=re.compile(r"\barchitect(?:s|ure|ural)?\s*(?:firm|by|:|-|–)|\bdesign(?:ed)? by\b|designer\s*:|interior design(?:er)?\s*(?::|by)",re.I)
PRICE=re.compile(r"\$\s?\d[\d,]{4,}|\$\s?\d+(?:\.\d+)?\s?(?:m|million|k)\b",re.I)
PHOTO=re.compile(r"photo(?:s|graphy|graphs|grapher)?\s*(?:by|:|credit|courtesy)",re.I)
SPAM=re.compile(r"\bcasinos?\b|slot ?gacor|\btogel\b|gamstop|\bpokies\b|sportsbook|\bviagra\b|\bcialis\b|free spins|online betting|best365|\bbahis\b",re.I)
def run(r):
    if not r.get('pages'): return None
    k=cls(r)
    if k not in('head','head+','body'): return None
    h=r.get('html','') ; o={'key':r['key'],'cls':k,'st':NM[r['key']]['state'],'town':NM[r['key']]['town']}
    o['plat']=next((n for n,rx in PLAT if rx.search(h)),'other'); 
    if 'squarespace' in r.get('sv',''): o['plat']='Squarespace'
    if o['plat']=='WordPress': o['pb']=next((n for n,rx in (('Elementor',r'elementor'),('Divi',r'et_pb_|/themes/Divi'),('WPBakery',r'js_composer|vc_row'),('Beaver Builder',r'fl-builder'),('Avada',r'fusion-|/Avada')) if re.search(rx,h)),'')
    t=r['pages'][0]['text']; y=[int(v) for z in re.findall(r'(?:©|copyright|\(c\))[^0-9]{0,40}(20[0-2]\d)(?:\s*[-–]\s*(20[0-2]\d))?',t,re.I) for v in z if v]; o['yr']=max(y) if y else None
    o['last']=r.get('sm',{}).get('last',''); o['smn']=r.get('sm',{}).get('n',0); o['proj_n']=r.get('sm',{}).get('proj',0); o['blog_n']=r.get('sm',{}).get('blog',0)
    pj=[p for p in r['pages'] if p.get('k')=='project' and len(p.get('text') or '')>60 and '/blog' not in p['u']]
    nav=set(x.strip().lower() for x in t.split('\n')) # strip menu lines from project pages
    P=[]
    for p in pj:
        body='\n'.join(l for l in p['text'].split('\n') if l.strip().lower() not in nav); im=p.get('img') or 0
        P.append({'sqft':bool(SQFT.search(body)),'year':bool(YEAR.search(body)),'arch':bool(ARCH.search(body)),'price':bool(PRICE.search(body)),'words':len(re.findall(r"[A-Za-z']+",body)),'img':im,'alt':p.get('alt') or 0,'town':bool(NM[r['key']]['town'] and re.search(re.escape(NM[r['key']]['town']),body,re.I)) or bool(re.search(r"\b[A-Z][a-z]+(?: [A-Z][a-z]+)?, (?:[A-Z]{2}|[A-Z][a-z]+)\b",body)),'u':p['u']})
    o['pj']=P; o['faq']=any(p.get('k')=='faq' and len(p.get('text') or '')>500 for p in r['pages']); o['kinds']=sorted(set(p.get('k') for p in r['pages']))
    m=SPAM.search(t); o['spam']=re.sub(r'\s+',' ',t[max(0,m.start()-50):m.end()+50]) if m else None
    c=re.findall(r'(?:site|website|web ?design|designed|developed|built|powered|created|design)\s*(?:&|and|\w+)?\s*(?:by|:)\s*([A-Z][A-Za-z0-9&\.\' ]{2,34})',t[-1500:]); o['by']=c[-1].strip() if c else None
    o['ai']=r.get('ai_block') or []; o['robots_all']=r.get('robots_all'); o['len']=len(t); o['h1']=(r['pages'][0].get('h1') or [''])[0]; o['title']=r['pages'][0].get('title'); o['desc']=bool(r['pages'][0].get('desc')); o['tel']=r['pages'][0].get('tel'); o['nav']=len(r['pages'][0].get('nav') or []); o['np']=len(r['pages'])
    return o
if __name__=='__main__':
    with Pool(2) as p: X=[o for o in p.imap_unordered(run,sites(),chunksize=8) if o]
    json.dump(X,open(os.path.join(WORK, 'frame/facts.json'),'w')); n=len(X); print(n)
    pc=lambda a:round(100*a/n,1)
    print('platform',[(k,pc(v)) for k,v in collections.Counter(o['plat'] for o in X).most_common()])
    wp=[o for o in X if o['plat']=='WordPress']; print('builders in WP',[(k or 'none',round(100*v/len(wp),1)) for k,v in collections.Counter(o['pb'] for o in wp).most_common()])
    y=[o['yr'] for o in X if o['yr']]; print('copyright shown',pc(len(y)),'<=2024 of shown',round(100*sum(v<=2024 for v in y)/len(y),1),'<=2022',round(100*sum(v<=2022 for v in y)/len(y),1))
    Q=[(o,p) for o in X for p in o['pj']]; m=len(Q); s=sum(bool(o['pj']) for o in X); print('project pages',m,'from',s,'sites')
    for f in ('sqft','year','arch','price','town'): print('  ',f,round(100*sum(p[f] for _,p in Q)/m,1),'by site any',round(100*sum(any(p[f] for p in o['pj']) for o in X if o['pj'])/s,1))
    import statistics as st
    print('words on project page median',st.median(p['words'] for _,p in Q),'under 50 words',round(100*sum(p['words']<50 for _,p in Q)/m,1),'none of size/year/architect',round(100*sum(not(p['sqft'] or p['year'] or p['arch']) for _,p in Q)/m,1))
    print('faq page',pc(sum(o['faq'] for o in X)),'spam',sum(bool(o['spam']) for o in X),'any AI crawler blocked',pc(sum(bool(o['ai']) for o in X)),'block all',pc(sum(bool(o['robots_all']) for o in X)),'tel link',pc(sum((o['tel'] or 0)>0 for o in X)),'desc',pc(sum(o['desc'] for o in X)))
    print('states',collections.Counter(o['st'] for o in X).most_common(60)); print('by',collections.Counter(o['by'] for o in X if o['by']).most_common(40))
