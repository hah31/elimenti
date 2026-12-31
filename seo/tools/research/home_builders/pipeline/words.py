"""7. How many homepages use each word and phrase."""
import os
WORK = os.path.join(os.environ['BUILDER_STUDY_DIR'], '')  # the private work folder; it names businesses, so it never goes in the repo
import sys,json,re,collections,random
from load import sites
from pick import cls,NM
from who import *
CL={'dream':r'\bdreams?\b','dream home':r'\bdream (?:home|house)s?\b','vision':r'\bvisions?\b','craftsmanship':r'\bcraftsmanship\b','quality':r'\bquality\b','attention to detail':r'\battention to (?:every )?detail','passion':r'\bpassion','trust':r'\btrust','luxury':r'\bluxur','timeless':r'\btimeless','exceptional':r'\bexceptional','bring ... to life':r'\b(?:bring(?:ing)?|brought)\b[^.\n]{0,40}\bto life\b','turn/make dream a reality':r'\b(?:reality|come true)\b','exceed expectations':r'\bexceed','unparalleled/unmatched':r'\bun(?:paralleled|matched|surpassed|rivaled)\b','one of a kind/unique':r'\b(?:one[- ]of[- ]a[- ]kind|unique)\b','concept to completion':r'\b(?:concept|start|beginning|blueprint|design|dirt|ground) (?:up )?(?:to|through) (?:completion|finish|end|keys|move-in|reality)','integrity':r'\bintegrity\b','family':r'\bfamily[- ](?:owned|run|operated|business)','award':r'\baward','forever home':r'\bforever home','lifestyle':r'\blifestyle','elevate':r'\belevat','seamless':r'\bseamless','tailored':r'\btailored','innovative':r'\binnovat','excellence':r'\bexcellence\b','transparent':r'\btransparen','honest':r'\bhonest'}
CL={k:re.compile(v,re.I) for k,v in CL.items()}
SPAM=re.compile(r"\bcasinos?\b|slot ?gacor|\btogel\b|\bjudi\b|gamstop|\bpokies\b|sportsbook|\bviagra\b|\bcialis\b|\bpayday loans?\b|\bbandar\b|\bsitus\b|free spins|online betting|\bescorts?\b|replica watch|best365",re.I)
FK=set(json.load(open(os.path.join(WORK, 'frame/final_keys.json')))); W8=['dream','quality','craftsmanship','vision','trust','attention to detail','luxury','exceptional']; w8=collections.Counter(); ex=collections.Counter(); EX={'every step of the way':r'every step of the way','bring your vision to life':r'\bbring(?:ing)? (?:your|their|our clients.?) (?:\w+ )?visions? to life','build your dream home':r'\bbuild(?:ing)? (?:your|the|their|a) (?:\w+ )?dream (?:home|house)','years of experience':r'\byears of (?:\w+ )?experience\b','from concept to completion':r'\bfrom (?:\w+ )?concept (?:to|through) completion','stand the test of time':r'stand(?:s)? the test of time','not just a house / more than a house':r'(?:not just|more than|n.t just) (?:a |build(?:ing)? )?(?:a )?(?:house|home|homes|houses)\b','award-winning':r'award[- ]winning','premier':r'\bpremier\b','one home at a time':r'one (?:home|house) at a time'}; EX={k:re.compile(v,re.I) for k,v in EX.items()}
n=0; C=collections.Counter(); H=collections.Counter(); G=collections.Counter(); NAV=collections.Counter(); BTN=collections.Counter(); SP=[]; NOH1=0; FONT=collections.Counter(); FF=collections.Counter(); YR=collections.Counter(); H1L=[]; sig=collections.Counter(); NAMES=[]; dc=collections.Counter()
BT=re.compile(r"(?:skip to|toggle|menu|search|close|open|submit|previous|next|cookie|accept|^\d+$|^\W*$|^home$|scroll|slide|play|pause|loading|cart|decline|preferences)",re.I)
for r in sites():
    if not r.get('pages') or r['key'] not in FK: continue
    n+=1; p=r['pages'][0]; t=p['text']; low=re.sub(r'\s+',' ',t.lower())
    for k,rx in CL.items():
        if rx.search(t): C[k]+=1
    w8[sum(bool(CL[k].search(t)) for k in W8)]+=1; ex.update(k for k,v in EX.items() if v.search(low))
    dc[min(len(CL['dream'].findall(t)),12)]+=1
    h=[x for x in (p.get('h1') or []) if len(x)>2]
    if not h: NOH1+=1
    else:
        a=re.sub(r"[^a-z0-9' ]+",' ',h[0].lower()); a=re.sub(r'\s+',' ',a).strip(); H[a]+=1; H1L.append((r['key'],h[0]))
    w=re.findall(r"[a-z']+",low); s=set()
    for k in (4,5,6):
        for i in range(len(w)-k): s.add(' '.join(w[i:i+k]))
    G.update(s)
    NAV.update({x.lower().strip(' .+▾▼>') for x in (p.get('nav') or [])})
    b=[x.lower().strip(' .>→»') for x in (p.get('btn') or []) if not BT.search(x) and 2<len(x)<34]
    if b: BTN[b[0]]+=1
    for f in (p.get('fonts') or []):
        for z in set(re.findall(r'family=([A-Za-z0-9+%]+)',f)): FONT[z.replace('+',' ').replace('%20',' ')]+=1
    if SPAM.search(t): SP.append((r['key'],re.sub(r'\s+',' ',t[max(0,SPAM.search(t).start()-60):SPAM.search(t).end()+60])))
    y=[int(v) for v in re.findall(r'(?:©|copyright|\(c\))[^0-9]{0,40}(20[0-2]\d)(?:\s*[-–]\s*(20[0-2]\d))?',t,re.I) for v in v if v]
    if y: YR[max(y)]+=1
    sig.update(k for k,v in (p.get('sig') or {}).items() if v); NAMES.append(NM[r['key']]['name'] or '')
print('n',n); print('of 8 words',[(k,round(100*v/n,1)) for k,v in sorted(w8.items())]); print('PHR',[(k,v,round(100*v/n,1)) for k,v in ex.most_common()]); json.dump({'n':n,'words':{k:v for k,v in C.items()},'phr':dict(ex),'w8':dict(w8),'noh1':NOH1,'years':dict(YR)},open(os.path.join(WORK, 'frame/words.json'),'w')); print('CLICHES',[(k,round(100*v/n,1)) for k,v in C.most_common()]); print('dream count dist',sorted(dc.items()))
print('no h1',round(100*NOH1/n,1)); print('H1 top',H.most_common(45))
stop=re.compile(r"^(the|and|of|to|in|a|we|our|your|for|is|with|you|that|on|are|or|from|as|by|it|this|be|will|have|at|an|all|can|up|s|us|i) |privacy|cookie|reserved|email|address|phone|contact|menu|skip|content|facebook|instagram|site|website|website by|terms|message|submit|required|field|consent|texts?\b|recaptcha|google|javascript|browser|home about|gallery|rights")
print('PHRASES',[(k,round(100*v/n,1)) for k,v in G.most_common(6000) if not stop.search(k)][:70])
print('NAV',[(k,round(100*v/n)) for k,v in NAV.most_common(34)]); print('BTN',BTN.most_common(30)); print('FONT',FONT.most_common(16)); print('YEARS',sorted(YR.items())); print('sig',[(k,round(100*v/n)) for k,v in sig.most_common()])
print('SPAM',len(SP)); [print('  ',x[0],'|',x[1][:150]) for x in SP[:40]]
json.dump(H1L,open(os.path.join(WORK, 'frame/h1.json'),'w'))
