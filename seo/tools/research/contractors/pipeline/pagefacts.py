"""What the job pages say: words, sizes, how long, dates. Run on the sites whose lists hold real jobs."""
import gzip,json,re,random,sys,statistics
from facts2 import *
R=[json.loads(l) for l in gzip.open('pp2.jsonl.gz','rt')]; from realjobs import judge
JT={d:[a for _,a in x] for d,x,*_ in json.load(open('joblists.json'))}
R=[r for r in R if judge(JT.get(r['d'],['x']))=='jobs']
P=[(r['d'],p) for r in R for p in r['p']]
print('sites',len(R),'pages',len(P)); w=sorted(len(p['t'].split()) for d,p in P); n=len(w); print('words p25/med/p75',w[n//4],w[n//2],w[3*n//4],'<=10 words',round(100*sum(a<=10 for a in w)/n),'<=5',round(100*sum(a<=5 for a in w)/n),'images med',statistics.median(p['im'] for d,p in P))
def sh(f): return round(100*sum(bool(f((p['ti'] or '')+'\n'+p['t'])) for d,p in P)/n,1)
for k,f in dict(dur=dur,sched=SCHED.search,size=SIZE.search,year=YEAR.search,place=PLACE.search,hard=HARD.search,cost=COST.search).items(): print(k,sh(f))
D=[]
for d,p in P:
    x=dur(p['t'])
    for a,c in x[:2]: D.append((d,p['ti'][:40],c))
random.seed(5); random.shuffle(D); print('dur matches',len(D),'pages',len({(d,t) for d,t,c in D}))
json.dump(D,open('dur.json','w'))
for i,(d,t,c) in enumerate(D[:110]): print(i,'|',t,'|',c)
