"""How often the phone or ZIP on the permits agrees with the website's listing."""
import json,re,collections,random,duckdb
from an2 import rd
M=json.load(open('../permits/matched.json')); P=json.load(open('../permits/phones.json'))
c=duckdb.connect('ov.db',read_only=True)
from crawl1 import dom
ph=collections.defaultdict(set); zp=collections.defaultdict(set)
for w,p,zz in c.execute("select websites[1],phones,zip from p").fetchall():
    d=dom(w)
    if d in M:
        for a in (p or []): ph[d].add(re.sub(r'\D','',a)[-10:])
        if zz: zp[d].add(str(zz)[:5])
for f in ['mp.jsonl.gz']:
    for r in rd(f):
        for t in (r.get('phone') if isinstance(r.get('phone'),list) else [r.get('phone')]):
            t=re.sub(r'\D','',str(t))[-10:]
            if len(t)==10: ph[r['d']].add(t)
S=collections.Counter(); bad=[]
for d,x in M.items():
    for city,v in x.items():
        if city not in P: continue
        q=P[city].get(v['k'])
        if not q or not q[0]: S[city,'no phone in permits']+=1; continue
        same=bool(ph[d]&set(q[0])); zipm=bool(zp[d]&set(q[1])); area=bool({a[:3] for a in ph[d]}&{a[:3] for a in q[0]})
        S[city,'phone' if same else 'zip' if zipm else 'area code only' if area else 'neither']+=1
        if not same and not zipm: bad.append((city,v['name'],v['ov'],v['town'],sorted(ph[d])[:2],sorted(q[0].items(),key=lambda a:-a[1])[:2],sorted(zp[d])[:2],sorted(q[1].items(),key=lambda a:-a[1])[:2]))
for k,v in sorted(S.items()): print(k,v)
random.seed(4)
for b in random.sample(bad,25): print(b)
