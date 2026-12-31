"""Step 7. Up to four of the newest real jobs from each website in the sample."""
import json
from nat import load; from clean import pick
C,J,S,tw,ex=pick(load(['n0.jsonl.gz','n1.jsonl.gz','n2.jsonl.gz','n3.jsonl.gz']))
X=[[r['d'],[[e[2],e[0],e[3]] for e in sorted(x,key=lambda e:e[0],reverse=True) if e[2]][:4]] for r,x,n in J]; X=[x for x in X if x[1]]
json.dump(X,open('pick2.json','w')); print(len(X),sum(len(a[1]) for a in X))
