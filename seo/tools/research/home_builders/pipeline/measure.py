"""5. Run the 16 questions over every page that was read."""
import os
WORK = os.path.join(os.environ['BUILDER_STUDY_DIR'], '')  # the private work folder; it names businesses, so it never goes in the repo
import sys,json,re,collections,random,time
from multiprocessing import Pool
from load import sites
from answers import *
from pick import cls,NM,head
BUILDER={'INCLUDED','CHANGES','CONTRACT','SUPERVISION','COMMUNICATION','PAYMENT','CAPACITY','VISITS','LOT','ENERGY','DESIGN'}
def run(r):
    if not r.get('pages'): return {'key':r['key'],'cls':'nopage'}
    k=cls(r)
    if k not in('head','head+','body'): return {'key':r['key'],'cls':k}
    P=[p for p in r['pages'] if p.get('text')]
    o={'key':r['key'],'cls':k,'np':len(P),'st':NM[r['key']]['state'],'a':{}}
    T=[(p['k'],p['u'],p['text']) for p in P if not re.search(r'privacy|terms-|cookie|disclaimer|accessib',p['u'],re.I)]; TB=[x for x in T if x[0]!='reviews']
    for q,rx in RX.items():
        for kd,u,t in (TB if q in BUILDER else T):
            m=rx.search(t)
            if m: o['a'][q]=[kd,snip(t,*m.span())]; break
    # process: need a page or a heading, not only the word
    pr=[(kd,u,t) for kd,u,t in T if kd=='process' and len(t)>700]
    hd=[h for p in P for h in (p.get('h1') or [])+(p.get('h2') or []) if re.search(r"\bprocess\b|how (it|we) works?|what to expect|steps? to|\bstep (1|one)\b|phase (1|one)\b",h,re.I)]
    o['procpage']=bool(pr); o['prochead']=hd[:2]
    for kd,u,t in T:
        ok=False
        for w in WARLEN.finditer(t):
            c=t[max(0,w.start()-70):w.end()+60]
            if 'warr' in c.lower() and not WARBAD.search(c): o['a']['WARLEN']=[kd,snip(t,*w.span())]; ok=True; break
        if ok: break
    for kd,u,t in TB:
        w=FIX.search(t)
        if w: o['a']['FIX']=[kd,snip(t,*w.span())]; break
    tl=[]
    for kd,u,t in TB:
        s=timeline(t)
        if s: tl.append([kd,s,u])
        if len(tl)>=3: break
    if tl: o['a']['TIMELINE']=tl[0][:2]; o['tl']=tl
    M=[]
    for kd,u,t in T:
        for z in money(t): M.append([kd,z[0],z[1],u])
        if len(M)>=14: break
    o['money']=M[:14]
    o['costwords']=bool(re.search(r"how much (?:does|will|would)|cost (?:to build|per square|of building)|price per square|\bbudget",' '.join(t for _,_,t in T),re.I))
    o['past']=any(kd in('portfolio','project') and len(t)>50 for kd,_,t in T) or bool(re.search(r"\b(portfolio|gallery|our work|projects|our homes)\b",' '.join((r['pages'][0].get('nav') or [])),re.I))
    f=[f for p in P for f in (p.get('forms') or [])]
    op=' | '.join(' ; '.join(x) for z in f for x in z['opts']); lb=' | '.join(' ; '.join(z['labels']) for z in f)
    o['form']=max([z['n'] for z in f] or [0]); o['form_budget']=bool(re.search(r'budget|price range|invest',lb+op,re.I) or MON.search(op)); o['form_lot']=bool(re.search(r'\blot\b|\bland\b|property address|acre',lb+op,re.I)); o['form_time']=bool(re.search(r'time-?\s?(?:line|frame)|when (?:would|do|are)|start date|how soon|move[- ]?in',lb+op,re.I))
    return o
if __name__=='__main__':
    t0=time.time(); out=[]
    with Pool(2) as p:
        for i,o in enumerate(p.imap_unordered(run,sites(),chunksize=8)):
            out.append(o)
    json.dump(out,open(os.path.join(WORK, 'frame/measured.json'),'w')); X=[o for o in out if o['cls'] in('head','head+','body')]
    print(round(time.time()-t0),'s',collections.Counter(o['cls'] for o in out)); n=len(X)
    for q in list(RX)+['TIMELINE','WARLEN','FIX']: 
        print(f"{q:14}{100*sum(q in o['a'] for o in X)/n:6.1f}%   head {100*sum(q in o['a'] for o in X if o['cls']=='head')/sum(o['cls']=='head' for o in X):5.1f}%")
    print('sqft',100*sum(any(m[1]=='sqft' for m in o['money']) for o in X)/n,'big',100*sum(any(m[1]=='big' for m in o['money']) for o in X)/n,'any',100*sum(bool(o['money']) for o in X)/n)
    print('process page',100*sum(o['procpage'] or bool(o['prochead']) for o in X)/n,'past work',100*sum(o['past'] for o in X)/n,'form',100*sum(o['form']>1 for o in X)/n,'budget',100*sum(o['form_budget'] for o in X)/n,'lot',100*sum(o['form_lot'] for o in X)/n,'time',100*sum(o['form_time'] for o in X)/n,'pages',sum(o['np'] for o in X))
