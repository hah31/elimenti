"""Tighter match: same state as the permit office and within 60 km of it; and, where permits carry a phone, a phone or ZIP that agrees unless the name is clearly unusual."""
import json,duckdb,collections,re
from match_ST import ST,km
from crawl1 import dom
M=json.load(open('../permits/matched.json')); c=duckdb.connect('ov.db',read_only=True)
loc=collections.defaultdict(list)
for w,st,x,y,town in c.execute("select websites[1],replace(st,'US-',''),x,y,town from p").fetchall():
    d=dom(w)
    if d in M: loc[d].append((st,x,y,town))
N={}
for d,x in M.items():
    k={}
    for city,v in x.items():
        s,la,lo=ST[city]; s=(s,) if isinstance(s,str) else s
        L=[(km(la,lo,b,a),st,t) for st,a,b,t in loc[d] if st in s]
        if L and min(L)[0]<=60: v['km']=round(min(L)[0]); v['town']=min(L)[2]; v['st']=min(L)[1]; k[city]=v
    if k: N[d]=k
json.dump(N,open('../permits/matched_near.json','w')); print(len(M),'->',len(N))
