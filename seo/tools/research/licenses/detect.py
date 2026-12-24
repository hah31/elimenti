"""Detection rules for the contractor license study. Everything works on stored page text."""
import os
import re, csv, collections, datetime as dt, json, gzip
W=os.environ.get('LICENSE_STUDY_DIR','license-study')
T=str.maketrans({'O':'0','Q':'0','I':'1','L':'1'})
def wn(s): return re.sub(r'[^A-Z0-9]','',(s or '').upper())
def wz(s): return wn(s).translate(T)
def num_hits(text,no):
    no=no.lstrip('0')
    if len(no)<3: return []
    g=[]; x=no
    while x: g.insert(0,x[-3:]); x=x[:-3]
    core=r'[, .]?'.join(re.escape(y) for y in g)   # 0000000 / 0,000,000 / 0 000 000
    out=[m.start() for m in re.finditer(r'(?<!\d)(?<!\d[.\-/,])(?<!\$)0{0,3}'+core+r'(?!\d|[.\-/,]\d)',text)]
    # California prints the class code in front: C10-0000000, C-36 / 000000
    if len(no)>=6: out+=[m.start() for m in re.finditer(r'(?<!\d)(?<!\d[.\-/,])(?<!\$)0{0,3}'+r'[ ,.]?'.join(no)+r'(?!\d|[.\-/,]\d)',text)]   # spaces in odd places
    if len(no)>=5: out+=[m.end(1) for m in re.finditer(r'((?<![A-Za-z0-9])[ABCD]\s?-?\s?\d{1,2}[A-Za-z]?\s?[.\-/,]\s?)0{0,3}'+core+r'(?!\d|[.\-/,]\d)',text)]
    return out
CTX=re.compile(r'licen[sc]|\blic\b|lic[.#:]|cslb|\bccb\b|tecl|tacb?l|tdlr|oregon:|contractor|regist|#|\bno\.|number|bonded',re.I)
FLNO=re.compile(r'(?<![A-Za-z])((?:C[GBR]C|C[ACFPMUVSI]C|CCC|CRS|SCC|E[CRFGYSTHZ]|R[GBRACFPMXQSU])[\s#:.\-]{0,3}[A-Z]?\d{5,8})(?!\d)')
ILNO=re.compile(r'(?<!\d)(10[45])[.\-\s]{0,3}(\d{6})(?!\d)')
TDLRN=re.compile(r'\bTDLR[\s#:.\-]{0,5}(?:(?:No\.?|Number|Lic(?:ense|\.)?)[\s#:.\-]{0,4}){0,2}0*(\d{4,6})(?!\d)',re.I)
TACL=re.compile(r'T\.?A\.?C\.?[AB]?L\.?\s?[AB]?[\s#:.\-/]{0,4}[AB]?[\s\-/]{0,2}0*(\d{2,8})\s?[CERB]{0,2}(?![A-Za-z0-9])',re.I)
TECL=re.compile(r'T\.?E\.?C\.?L\.?[\s#:.\-]{0,5}(?:No\.?|Number|License)?[\s#:.\-]{0,4}0*(\d{3,6})(?!\d)',re.I)
WANO=re.compile(r'(?<![A-Za-z0-9])([A-Z0-9][A-Z0-9&]{4,6}[*\-\s.]{0,3}[A-Z0-9]?[*\-\s.]{0,2}[0-9O]{3}[*\-\s.]{0,1}[A-Z0-9]{2})(?![A-Za-z0-9])')
def own(st,nos,text,up=None):
    """The firm's own number is in the text."""
    if st=='WA':
        z=wz(text) if up is None else up
        return any(wz(n) in z for n in nos)
    if st=='FL':
        have={wn(m) for m in FLNO.findall(text)}
        want={wn(n) for n in nos}
        # certified numbers are printed with or without the leading zeros and letter codes
        f=lambda x:(x[:3],x[3:].lstrip('0CA')) if x[:3].isalpha() else (x[:2],x[2:].lstrip('0'))
        if {f(h) for h in have}&{f(w) for w in want}: return True
        z=wz(text) if up is None else up     # a dash inside the code, the letter O typed for zero
        if any(wz(n) in z for n in nos): return True
        for n in nos:
            d=re.sub(r'^\D+','',n).lstrip('0'); h=num_hits(text,d)
            if len(d)>=6 and h: return True
            if len(d)==5 and any(CTX.search(text[max(0,i-40):i+len(d)+15]) for i in h): return True
        return False
    if st=='IL':
        have={a+b for a,b in ILNO.findall(text)}
        return bool(have&{re.sub(r'\D','',n) for n in nos}) or any(num_hits(text,re.sub(r'\D','',n)) for n in nos)
    if st=='TX':
        ta={x.lstrip('0') for x in TACL.findall(text)}; te={x.lstrip('0') for x in TECL.findall(text)}
        for n in nos:
            k,d=n.split(' ',1); d=d.lstrip('0')
            if k=='TACL' and d in ta: return True
            if k=='TECL' and d in te: return True
            if len(d)>=4 and any(CTX.search(text[max(0,h-60):h+len(d)+20]) for h in num_hits(text,d)): return True
        return False
    for n in nos:
        h=num_hits(text,n)
        if not h: continue
        if len(n.lstrip('0'))>=6: return True
        if any(CTX.search(text[max(0,i-60):i+len(n)+25]) for i in h): return True
    return False
def in_code(st,nos,html):
    """The firm's own number is in the homepage's code but not in its text: page title, a link to the state's record, script data, a file name."""
    if not html: return False
    if st=='WA':
        z=wz(html); return any(wz(n) in z for n in nos)
    for n in nos:
        d=(re.sub(r'^\D+','',n) if st in('FL','TX','IL') else n).lstrip('0')
        if len(d)<5: continue
        for m in re.finditer(r'(?<![\dA-Za-z.%])'+re.escape(d)+r'(?![\dA-Za-z%])',html):
            if CTX.search(html[max(0,m.start()-80):m.end()+30]): return True
    return False
LAB=r'(?:licen[sc]e|\blic\b|lic(?=[.#:\s]*\d)|cslb|\bccb\b|regist(?:ration|ered)?|contractor(?:s)?(?:\s+(?:no|number|#))|l\s*&\s*i)'
CLS=r'(?:(?<![A-Za-z0-9])[ABCD]\s?-?\s?\d{1,2}[A-Za-z]?(?:\W{1,4}|\s?(?:and|&)\s?)){0,5}'
GEN={'CA':re.compile(LAB+r'[^\d\n]{0,30}'+CLS+r'[^\d\n]{0,14}(?<!\d)#?\s?((?:\d{1,2}[, .]?)?\d{3}[, .]?\d{3}|\d{5})(?!\d|[-.]\d)',re.I),
     'OR':re.compile(LAB+r'[^\d\n]{0,30}(?<!\d)#?\s?(\d{4,6})(?!\d|[-.]\d)',re.I),
     'TX':re.compile(r'(?:tecl|tacl[ab]?|licen[sc]e|\blic\b)[^\d\n]{0,20}(?<!\d)#?\s?(\d{3,8})(?!\d|[-.]\d)',re.I),
     'IL':re.compile(r'(?:roof\w*\s+)?(?:licen[sc]e|\blic\b)[^\d\n]{0,30}(?<!\d)#?\s?(\d{3}[.\-\s]?\d{4,6}|\d{5,9})(?!\d|[-.]\d)',re.I)}
def other(st,text):
    """License-style numbers of any kind."""
    if st=='WA':
        out=[]
        for m in WANO.finditer(text):
            k=wn(m.group(1))
            if 10<=len(k)<=12 and re.search(r'[A-Z]{3}',k[:7]) and re.fullmatch(r'[0-9O]{3}[A-Z0-9]{2}',k[-5:]) and not re.search(r'\d{7}',k): out.append(m.group(1).strip())
        return out
    if st=='FL': return FLNO.findall(text)
    if st=='IL': return [a+b for a,b in ILNO.findall(text)] or GEN['IL'].findall(text)
    if st=='TX': return TACL.findall(text)+TECL.findall(text)+GEN['TX'].findall(text)
    return GEN[st].findall(text)
LICWORD=re.compile(r'\blicen[sc]ed\b|\blicencia',re.I)
BOND=re.compile(r'\bbonded\b',re.I)
LBI=re.compile(r'\blicen[sc]ed\b[^.\n]{0,30}\bbonded\b[^.\n]{0,30}\binsured\b|\blicen[sc]ed\b[^.\n]{0,30}\binsured\b[^.\n]{0,30}\bbonded\b|\bbonded\b[^.\n]{0,30}\binsured\b|\binsured\b[^.\n]{0,20}\bbonded\b|\blicen[sc]ed\b[^.\n]{0,20}\bbonded\b|\bbonded\b[^.\n]{0,20}\blicen[sc]ed\b',re.I)
WALL=re.compile(r'one moment, please|request is being verified|just a moment|checking your browser|attention required|verify you are human|verifying you are human|access denied|are you a robot|enable javascript and cookies|ddos protection|captcha|security check|pardon our interruption|bot verification|client challenge',re.I)
PARK=re.compile(r'domain (?:is|may be) for sale|buy this domain|this domain (?:name )?(?:is|has been) (?:for sale|registered|parked|expired)|parked free|domain has expired|domain expired|courtesy of godaddy|sedoparking|parkingcrew|bodis|hugedomains|dan\.com|afternic|is for sale|get this domain|website expired|this site can.t be reached|related searches:?\s',re.I)
SOON=re.compile(r'coming soon|under construction|launching soon|website is down|site is (?:currently )?(?:down|unavailable|offline|under maintenance)|maintenance mode|account (?:has been )?suspended|this account has been suspended|site not found|website is no longer available|site is temporarily unavailable|store is unavailable|it works!|apache2 (?:ubuntu|debian) default page|welcome to nginx|index of /|default web page|future home of|web hosting by|site not published|website unavailable|no longer in business|error establishing a database connection|page isn.t (?:available|working)',re.I)
def load(p):
    try:
        for ln in gzip.open(p,'rt'):
            try: yield json.loads(ln)
            except Exception: continue
    except EOFError: return
def kind(r):
    """What a visitor meets at the address: read / wall / parked / down / thin / http error / no connection."""
    if r.get('err'): return 'noload:'+r['err']
    h=r['pages'][0]; s=h['s']; tx=h['text']; ti=h.get('title') or ''; raw=r.get('html') or ''
    if WALL.search(ti) or (len(tx)<700 and WALL.search(tx)): return 'wall'
    if s in (403,429,401,406,503,469,474,421): return 'wall'
    if s>=400: return 'http%d'%s
    if len(raw)<400 and '/lander' in raw: return 'parked'
    if len(tx)<1500 and (PARK.search(tx) or PARK.search(ti)): return 'parked'
    if len(tx)<900 and (SOON.search(tx) or SOON.search(ti)): return 'down'
    if len(tx)<250: return 'thin'
    return 'read'
def nos_of(f):
    a=list(f['lic'])
    for n in f.get('alllic',{}):
        n='TECL '+n if f['st']=='TX' else n
        if n not in a: a.append(n)
    return a
