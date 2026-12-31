"""Sort each website into builder, other trade, production builder or doubtful, from its own words."""
import os
WORK = os.path.join(os.environ['BUILDER_STUDY_DIR'], '')  # the private work folder; it names businesses, so it never goes in the repo
import sys,json,collections,random,re
from who import *; from load import sites
NM={x['key']:x for x in json.load(open(os.path.join(WORK, 'frame/custom.json')))}
CH=re.compile(r"custom[\s\-]+(?:built[\s\-]+|designed[\s\-]+|luxury[\s\-]+|new[\s\-]+|dream[\s\-]+)?(?:home|house|residence)s?\b|custom[\s\-]+(?:home[\s\-]*)?build(?:er|ers|ing)\b",re.I)
NAME=re.compile(r"home|build|custom|construct|craft|design|develop|house|contract|resid|co\b|inc|llc|\bsons\b|bros|brothers|group",re.I)
PROD=re.compile(r"quick[- ]?move[- ]?in|move[- ]in[- ]ready|available homes|our communities|find your home|new homes for sale|communities (in|we)|townhomes|townhouses",re.I)
def front(p): return re.sub(r'\s+',' ',(p.get('text') or ''))[:3000]
def cls(r):
    p=r['pages'][0]; h=head(p); nm=NM[r['key']]['name'] or ''
    t=sum(len(x.get('text') or '') for x in r['pages'])
    if t<600: return 'thin'
    n=NOT.findall(h+' | '+nm); cu=bool(CUST.search(h)); m=bool(HEAD.search(h)); f=front(p); k=len(CH.findall(p.get('text') or '')); kf=len(CH.findall(f))
    if m and cu and not n: return 'head'
    if n and not (m and cu and re.search(r'custom (luxury )?(home|house)s? ?build|custom home',h,re.I) and len(set(x.lower() for x in n))<=1 and not re.search(r'realt|roof|plumb|electric|shed|tiny|modular|manufactured|mobile|magazine|directory|web design|association|real estate',' '.join(n),re.I)): return 'other trade'
    if n: return 'head+'     # custom home builder that also names one side trade
    if k>=2 or (kf>=1 and NAME.search(nm)): 
        return 'prod' if (PROD.search(f) and k<3) else 'body'
    return 'passing'
if __name__=='__main__':
    c=collections.Counter(); S=collections.defaultdict(list)
    for r in sites():
        if not r.get('pages'): continue
        k=cls(r); c[k]+=1; p=r['pages'][0]; S[k].append((r['key'],NM[r['key']]['name'],head(p)[:90],front(p)[:150]))
    print(c); random.seed(21)
    for k in ('head+','body','prod','passing','other trade'):
        print('=====',k)
        for x in random.sample(S[k],min(len(S[k]),14 if k!='body' else 30)): print(x[1][:28],'|',x[2][:80],'|',x[3][:120])
