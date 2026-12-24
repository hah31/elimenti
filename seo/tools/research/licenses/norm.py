"""Shared helpers for the contractor license study: names, phones, domains."""
import re, urllib.parse
from rapidfuzz import fuzz
SUFFIX = re.compile(r"\b(inc|incorporated|llc|l l c|llp|lp|ltd|limited|corp|corporation|co|company|pllc|pc|dba|the|and|of|a)\b")
GENERIC = {'construction','contractor','contractors','contracting','services','service','group','builders','building','general','enterprises','enterprise','solutions','systems','home','homes','improvement','improvements','design','remodeling','electric','electrical','plumbing','roofing','heating','cooling','air','conditioning','hvac','mechanical','landscaping','landscape','painting','concrete','masonry','flooring','floors','tile','fence','fencing','custom','development','developers','install','installation','repair','maintenance','quality','professional','pro','pros','northwest','nw','california','washington','oregon','texas','florida','illinois','pacific','west','coast','north','south','east','american','america','usa','bay','area','valley','city','county','san','los','angeles','diego','seattle','portland','houston','dallas','austin','chicago','miami','tampa','orlando'}
def nname(s):
    s=(s or '').lower().replace('&',' and ').replace("'",'').replace('’','')
    s=re.sub(r'[^a-z0-9 ]+',' ',s); s=SUFFIX.sub(' ',s)
    return re.sub(r'\s+',' ',s).strip()
def digits(s): return re.sub(r'\D','',s or '')
def ph10(s):
    d=digits(s)
    if len(d)==11 and d[0]=='1': d=d[1:]
    return d if len(d)==10 and d[0] in '23456789' and len(set(d))>2 else ''
SECOND = {'co.uk','com.au','com.mx'}
def reg_domain(u):
    h=urllib.parse.urlparse(u if '://' in u else 'http://'+u).netloc.lower().split('@')[-1].split(':')[0]
    h=h[4:] if h.startswith('www.') else h
    p=h.split('.')
    if len(p)>=3 and '.'.join(p[-2:]) in SECOND: return '.'.join(p[-3:])
    return '.'.join(p[-2:]) if len(p)>=2 else h
def host(u):
    h=urllib.parse.urlparse(u if '://' in u else 'http://'+u).netloc.lower().split('@')[-1].split(':')[0]
    return h
HOSTED = {'facebook.com','fb.com','instagram.com','linkedin.com','twitter.com','x.com','youtube.com','tiktok.com','pinterest.com','yelp.com','google.com','goo.gl','g.page','business.site','nextdoor.com','houzz.com','angi.com','angieslist.com','homeadvisor.com','thumbtack.com','porch.com','bbb.org','buildzoom.com','manta.com','yellowpages.com','mapquest.com','linktr.ee','bit.ly','tinyurl.com','square.site','squareup.com','wixsite.com','weebly.com','wordpress.com','blogspot.com','godaddysites.com','webs.com','myshopify.com','etsy.com','ebay.com','amazon.com','craigslist.org','alignable.com','networx.com','bark.com','superpages.com','dexknows.com','chamberofcommerce.com','merchantcircle.com','local.com','foursquare.com','tripadvisor.com','apple.com','whatsapp.com','wa.me','t.me','canva.site','carrd.co','site123.me','jimdo.com','jimdofree.com','sites.google.com','book.housecallpro.com','housecallpro.com','jobber.com','getjobber.com','clienthub.getjobber.com','hibu.com','ueniweb.com','negocio.site','app.link','page.link','vcita.com','calendly.com','indeed.com','glassdoor.com','realtor.com','zillow.com','trulia.com','redfin.com','homedepot.com','lowes.com'}
# Hosted subdomains that ARE a business's own site (kept): wixsite, weebly, godaddysites, square.site, wordpress.com, business.site
OWN_SUB = {'wixsite.com','weebly.com','godaddysites.com','square.site','wordpress.com','blogspot.com','webs.com','carrd.co','canva.site','jimdofree.com','site123.me','ueniweb.com'}
def site_key(u):
    """Registrable domain, or the full host for hosted builders' subdomains; '' if it isn't the firm's own site."""
    d=reg_domain(u); h=host(u); h=h[4:] if h.startswith('www.') else h
    if not d or '.' not in d: return ''
    if d in OWN_SUB: return h if h!=d else ''
    if d in HOSTED: return ''
    if d.endswith(('.gov','.edu','.mil','.us')) and re.search(r'\.(k12|state|co|ci)\.',d): return ''
    if d.endswith(('.gov','.edu','.mil')): return ''
    return d
def name_match(lic_names, map_name, site):
    """True when the license holder's name and the map listing (or its domain) are the same firm."""
    m=nname(map_name); dom=re.sub(r'[^a-z0-9]','',(site or '').split('.')[0])
    for ln in lic_names:
        n=nname(ln)
        if not n: continue
        core=[t for t in n.split() if t not in GENERIC and len(t)>=3]
        mt=set(m.split())
        if core and any(t in mt for t in core) and fuzz.token_set_ratio(n,m)>=70: return True
        if fuzz.ratio(n,m)>=88: return True
        j=re.sub(r' ','',n)
        if len(j)>=6 and dom and (j in dom or (len(dom)>=6 and dom in j)): return True
        if core and any(len(t)>=5 and t in dom for t in core): return True
    return False
