"""Jobs a city issued permits for since the newest job on the contractor's website."""
import json,collections,sys,re,statistics
from nat import load; from clean import pick,samples; from an2 import age,dist
M=json.load(open('../permits/matched_near.json')); PHO=json.load(open('../permits/phones.json'))
def addr(a): return re.sub(r'[^A-Z0-9]','',a.upper())
def since(d,date): return len({(c,addr(a)) for c,x in M[d].items() for a,p in x['permits'] if p[:10]>date[:10]})
def last(d): return max(p[:10] for x in M[d].values() for a,p in x['permits'])
def q(x): x=sorted(x); n=len(x); return dict(n=n,p25=x[n//4],med=x[n//2],p75=x[3*n//4],p80=x[int(.8*n)],p90=x[int(.9*n)],zero=round(100*sum(a==0 for a in x)/n),ge3=round(100*sum(a>=3 for a in x)/n),ge5=round(100*sum(a>=5 for a in x)/n),ge10=round(100*sum(a>=10 for a in x)/n),ge20=round(100*sum(a>=20 for a in x)/n),ge50=round(100*sum(a>=50 for a in x)/n))
if __name__=='__main__':
    R=load(sys.argv[1:]); C,J,S,tw,ex=pick(R); J=[t for t in J if t[0]['d'] in M]
    X=[r for r in R if r['d'] in M]; print('matched sites read',len(X),'loaded',sum(r['st']==200 for r in X)); print('with 3+ dated jobs',len(J))
    A=[t for t in J if last(t[0]['d'])>='2026-01-01']; print('and a permit in 2026',len(A)); print('newest job',dist([age(x[-1][0]) for r,x,n in A]))
    G=[(since(r['d'],x[-1][0]),r,x,n) for r,x,n in A]; print('addresses since',q([g[0] for g in G]))
    tot=[since(r['d'],'2018-12-31') for r,x,n in A]; print('addresses since 2019',q(tot)); print('jobs on site median',statistics.median(n for r,x,n in A))
    print('jobs on site vs permits: share with fewer jobs on site than addresses since 2019',round(100*sum(n<t for (r,x,n),t in zip(A,tot))/len(A)))
    by=collections.defaultdict(list)
    for g in G:
        for c in M[g[1]['d']]: by[c].append(g[0])
    for c,v in sorted(by.items(),key=lambda a:-len(a[1])): print(' ',c,len(v),statistics.median(v),round(100*sum(a>=10 for a in v)/len(v)))
    bc=collections.defaultdict(list)
    for g in G: bc[g[1]['cat']].append(g[0])
    for c,v in sorted(bc.items(),key=lambda a:-len(a[1]))[:12]: print('  cat',c,len(v),statistics.median(v),round(100*sum(a>=10 for a in v)/len(v)))
    # general contractors and builders only
    gc=[g[0] for g in G if g[1]['cat'] in('contractor','building_or_construction_service','building_contractor','construction_management','altering_and_remodeling_contractor','home_builder','commercial_contractor')]; print('general',q(gc))
    st=[g for g in G if age(g[2][-1][0])>24]; print('newest job over 2 yrs old',len(st),q([g[0] for g in st]))
    # photo-dated sites, any kind of site
    B=[r for r in C if r['d'] in M and last(r['d'])>='2026-01-01']; h=[since(r['d'],r['media'][1]) for r in B]; print('since newest photo',q(h),dist([age(r['media'][1]) for r in B]))
    json.dump([(g[0],g[1]['d'],g[3],g[2][-1][0]) for g in G],open('gap.json','w'))
