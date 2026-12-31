"""Loads the crawl files and picks the dated list of jobs out of each website."""
import sys,collections,datetime,json,re
from an2 import rd,age,dist; from contractor import is_contractor; from projpages import JOBT
def load(fs):
    X={}
    for f in fs:
        for r in rd(f): X[r['d']]=r
    return list(X.values())
def jobs(r):
    P=[p for p in (r.get('proj') or []) if JOBT.match(p['k'])]
    x=[e for p in P for e in p['x'] if e[0]]; n=sum(int(p['n'] or 0) for p in P)
    return sorted(x,key=lambda e:e[0]),n
if __name__=='__main__':
    R=load(sys.argv[1:]); C=[r for r in R if is_contractor(r)]; W=[r for r in C if r.get('plat')=='wordpress']
    print('read',len(R),'loaded',sum(r['st']==200 for r in R),'contractors',len(C),'wordpress',len(W),round(100*len(W)/len(C)))
    m=[r for r in W if r.get('media') and r['media'][1]]; print('photo',dist([age(r['media'][1]) for r in m]))
    J=[(r,)+jobs(r) for r in m]; J=[j for j in J if j[2]>=3 and len(j[1])>=3]; print('with 3+ jobs',len(J),'newest job',dist([age(j[1][-1][0]) for j in J]),'median n',sorted(j[2] for j in J)[len(J)//2])
    def days(a,b): return (datetime.date.fromisoformat(b)-datetime.date.fromisoformat(a)).days
    F=[j for j in J if j[2]<=100]; one=sum(days(j[1][0][0],j[1][-1][0])<=60 for j in F); print('all jobs within 60 days',one,len(F),round(100*one/len(F)));
    sh=[sum(days(j[1][0][0],e[0])<=60 for e in j[1])/len(j[1]) for j in F]; print('median share added in first 60 days',sorted(sh)[len(sh)//2])
    mo=[len(set(e[0][:7] for e in j[1])) for j in F]; print('months with additions',collections.Counter(min(x,12) for x in mo).most_common(12))
