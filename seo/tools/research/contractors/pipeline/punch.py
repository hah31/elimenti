"""Punch-list shares: what contractors' own homepages are missing."""
import sys,re,json,collections,datetime
from nat import load,jobs; from an2 import age,dist; from contractor import is_contractor,YES
F=json.load(open('frame.json'))
STATES='Alabama AL,Alaska AK,Arizona AZ,Arkansas AR,California CA,Colorado CO,Connecticut CT,Delaware DE,Florida FL,Georgia GA,Hawaii HI,Idaho ID,Illinois IL,Indiana IN,Iowa IA,Kansas KS,Kentucky KY,Louisiana LA,Maine ME,Maryland MD,Massachusetts MA,Michigan MI,Minnesota MN,Mississippi MS,Missouri MO,Montana MT,Nebraska NE,Nevada NV,New Hampshire NH,New Jersey NJ,New Mexico NM,New York NY,North Carolina NC,North Dakota ND,Ohio OH,Oklahoma OK,Oregon OR,Pennsylvania PA,Rhode Island RI,South Carolina SC,South Dakota SD,Tennessee TN,Texas TX,Utah UT,Vermont VT,Virginia VA,Washington WA,West Virginia WV,Wisconsin WI,Wyoming WY,District of Columbia DC'.split(',')
NM=[s.rsplit(' ',1)[0] for s in STATES]; AB=[s.rsplit(' ',1)[1] for s in STATES]
RS=re.compile(r'\b(?:'+'|'.join(NM)+r')\b',re.I); RA=re.compile(r'\b(?:'+'|'.join(AB)+r')\b')
GEN=re.compile(r'^\s*(home|homepage|home page|welcome|index|untitled|my site|main|new page)?\s*$',re.I)
def rep(R):
    C=[r for r in R if is_contractor(r)]; n=len(C); O=collections.OrderedDict(n=n)
    pc=lambda k,x,base=None: O.__setitem__(k,(round(100*sum(x)/len(base or C),1),len(base or C)))
    pc('title empty/home',[bool(GEN.match(r['title'])) for r in C])
    pc('title without a trade word',[not YES.search(r['title']) for r in C])
    towns=[ (F.get(r['d']) or {}) for r in C]
    pc('no h1',[not [h for h in r['h1'] if h] for r in C]); pc('h1 no trade word',[not any(YES.search(h) for h in r['h1']) for r in C])
    pc('h1 starts welcome',[any(re.match(r'\s*welcome',h,re.I) for h in r['h1']) for r in C])
    pc('no description',[not r['desc'].strip() for r in C])
    pc('no https',[r['tls']==0 for r in C]); pc('noindex',['noindex' in (r['robots'] or '').lower() for r in C])
    pc('no viewport',[not r['vp'] for r in C])
    pc('no tel link',[not r['tel'] for r in C]); T=[r for r in C if r['phone']]; pc('phone shown but not tappable',[not r['tel'] for r in T],T)
    Y=[r for r in C if r['cy'] and 1995<r['cy']<=2027]; pc('has copyright year',[bool(r in Y) for r in []] or [r['cy'] is not None for r in C]); pc('copyright 2025 or older',[r['cy']<2026 for r in Y],Y); pc('copyright 2024 or older',[r['cy']<2025 for r in Y],Y); pc('copyright 2021 or older',[r['cy']<2022 for r in Y],Y)
    pc('free email',[bool(r['free']) or any(re.search(r'@(gmail|yahoo|aol|hotmail|outlook|comcast|att|sbcglobal|msn|icloud|bellsouth)\.',m) for m in r['mail']) for r in C])
    pc('stock named',[r['nstock']>0 for r in C]); pc('stock 3+',[r['nstock']>2 for r in C]); pc('lorem',[r['lorem'] for r in C]); pc('jawp',[r['jawp'] for r in C])
    nav=[' '.join(t for h,t in r['links']).lower() for r in C]
    pc('has project page link',[bool(re.search(r'project|portfolio|gallery|our work|recent work|past work|photos|case stud',x)) for x in nav])
    pc('platform wordpress',[r['plat']=='wordpress' for r in C]); 
    for p in('wix','squarespace','godaddy','duda','weebly','webflow','shopify','joomla','drupal',''): pc('platform '+(p or 'other'),[r['plat']==p for r in C])
    return C,O
if __name__=='__main__':
    R=load(sys.argv[1:]); C,O=rep(R)
    for k,v in O.items(): print(k,v)
