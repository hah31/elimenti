"""Ages and distributions, counted back from December 31, 2026."""
import gzip,json,datetime,re,collections,sys
T=datetime.date(2026,12,31)
def rd(f):
    R=[]
    try:
        for l in gzip.open(f,'rt'):
            try: R.append(json.loads(l))
            except Exception: pass
    except EOFError: pass
    return R
def age(s):
    try: return (T-datetime.date.fromisoformat(s[:10])).days/30.44
    except Exception: return None
def dist(x):
    x=sorted(a for a in x if a is not None); n=len(x)
    if not n: return {}
    q=lambda p:round(x[min(n-1,int(p*n))],1)
    return dict(n=n,p25=q(.25),med=q(.5),p75=q(.75),**{f'>{m}m':round(100*sum(a>m for a in x)/n) for m in (6,12,24,36,60)})
if __name__=='__main__':
    R=rd(sys.argv[1]); print(len(R),collections.Counter(r['st'] for r in R).most_common(8))
    ok=[r for r in R if r['st']==200]; wp=[r for r in ok if r.get('wp')]; print('ok',len(ok),'wp',len(wp))
    m=[r for r in wp if r.get('media') and r['media'][1]]; print('photo',dist([age(r['media'][1]) for r in m])); 
    print('page edit',dist([age(r['pages'][1]) for r in m if r.get('pages') and r['pages'][1]])); print('post',dist([age(r['posts'][1]) for r in m if r.get('posts') and r['posts'][1]]))
    pj=[]; c=collections.Counter()
    for r in m:
        for k,nm,n,d,l in (r.get('proj') or []):
            c[k]+=1
        L=[(d,int(n or 0)) for k,nm,n,d,l in (r.get('proj') or []) if d and int(n or 0)>0]
        if L: pj.append((max(a for a,b in L),sum(b for a,b in L)))
    print('sites with project entries',len(pj),dist([age(a) for a,b in pj]),'n projects median',sorted(b for a,b in pj)[len(pj)//2] if pj else None); print(c.most_common(25))
    G=[r for r in m if r['cat'] in('building_or_construction_service','contractor','building_contractor','construction_management')]; print('GC-ish photo',dist([age(r['media'][1]) for r in G]))
