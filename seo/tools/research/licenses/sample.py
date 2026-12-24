"""Apply the scope rules, record the counts at every step, draw the sample (fixed seed)."""
import os
import json, random, collections, sys, duckdb
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from norm import *; from trades import trade
W=os.environ.get('LICENSE_STUDY_DIR','license-study'); SEED=20261224
N={'CA':4000,'FL':3000,'WA':2600,'OR':2400,'TX':2600,'IL':9999}
c=duckdb.connect(); U={h:(n,nr) for h,n,nr in c.execute(f"select h,n,nr from '{W}/ov/us_hosts.parquet' where n>=3").fetchall()}
F={}; steps={}
def load(k): return json.load(open(f'{W}/ov/frame_{k}.json'))
tx={}
for k in ('TX','TXAC'):
    for s in load(k):
        x=tx.setdefault(s['site'],{**s,'st':'TX','lic':{}})
        for no,l in s['lic'].items(): x['lic'][('TECL ' if k=='TX' else 'TACL ')+no]=l
src={'CA':load('CA'),'FL':load('FL'),'WA':load('WA'),'OR':load('OR'),'TX':list(tx.values()),'IL':load('IL')}
allsample=[]; full=[]
for st,S in src.items():
    ch=0; out=0; keep=[]
    for s in S:
        h=host(s['url']); h=h[4:] if h.startswith('www.') else h
        n,nr=U.get(h,(1,1))
        if n>5 or nr>2: ch+=1; continue
        t=trade(s['cat'],s['name'],[l['cls'] for l in s['lic'].values()],st)
        if not t: out+=1; continue
        s['trade']=t; s['st']=st; keep.append(s)
    keep.sort(key=lambda s:s['site'])
    r=random.Random(f'{SEED}|{st}'); smp=keep if len(keep)<=N[st] else r.sample(keep,N[st])
    steps[st]={'matched_websites':len(S),'chains_dropped':ch,'other_line_of_business':out,'in_scope':len(keep),'sampled':len(smp),'trades_in_frame':dict(collections.Counter(s['trade'] for s in keep).most_common()),'trades_in_sample':dict(collections.Counter(s['trade'] for s in smp).most_common())}
    allsample+=smp; full+=[(st,s['site']) for s in keep]
    print(st,{k:v for k,v in steps[st].items() if not k.startswith('trades')}); print('   ',steps[st]['trades_in_sample'])
json.dump(steps,open(f'{W}/ov/steps.json','w'),indent=1)
random.Random(SEED).shuffle(allsample)
json.dump(allsample,open(f'{W}/crawl/sample.json','w'))
print('sample rows',len(allsample),'unique sites',len({s['site'] for s in allsample}),'frame rows',len(full),'unique',len({x[1] for x in full}))
