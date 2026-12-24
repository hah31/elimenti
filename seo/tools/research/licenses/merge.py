"""Merge the crawl, the retry and the second look into the study's totals. Only totals are written to the repo.
Usage: python3 merge.py [OUT.json]"""
import json, sys, collections, csv, re, math, statistics, os, glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from detect import *; from classify import record; from basics import basics
from books import book
from belongs import info, belongs
STATES=['CA','FL','IL','OR','TX','WA']
F={(s['st'],s['site']):s for s in json.load(open(f'{W}/crawl/sample.json'))}
steps=json.load(open(f'{W}/ov/steps.json'))
pct=lambda a,b: round(100*a/b,1) if b else None
def ci(a,n):
    p=a/n; return round(100*1.96*math.sqrt(p*(1-p)/n),1)
def years():
    out={}
    for r in csv.DictReader(open(f'{W}/lic/ca_all.csv',encoding='utf-8',errors='replace')):
        y=(r['IssueDate'] or '')[-4:]
        if y.isdigit(): out[('CA',r['LicenseNo'])]=int(y)
    for r in csv.DictReader(open(f'{W}/lic/wa.csv')):
        y=r['licenseeffectivedate'][:4]
        if y.isdigit(): out[('WA',r['contractorlicensenumber'])]=int(y)
    for r in csv.DictReader(open(f'{W}/lic/or.csv')):
        y=r['orig_regis_date'][-4:]
        if y.isdigit(): out[('OR',r['license_number'])]=int(y)
    return out
def merged():
    """One stored result per sampled site: the crawl, replaced by the re-read where the first try failed."""
    re2={}
    if os.path.exists(f'{W}/crawl/again.jsonl.gz'):
        for r in load(f'{W}/crawl/again.jsonl.gz'):
            if not r.get('err'): re2[(r['st'],r['site'])]=r
    rt={}
    for l in open(f'{W}/crawl/retry.jsonl'):  # second try: DNS, then https and http with curl
        o=json.loads(l); rt[(o['st'],o['site'])]={k:v for k,v in o.items() if k not in('page','html')}
        if o.get('page'): rt[(o['st'],o['site'])]['ptext']=(o['page'].get('title') or '')+' \n '+o['page']['text'][:1500]; rt[(o['st'],o['site'])]['raw']=(o.get('html') or '')[:600]
    seen=set()
    for r in load(f'{W}/crawl/main.jsonl.gz'):
        k=(r['st'],r['site'])
        if k in seen: continue
        seen.add(k); yield k,re2.get(k,r),rt.get(k)
def outcome(r,t):
    """What a customer meets at the address on the listing."""
    k=kind(r)
    if k=='read': return 'read'
    if k in('wall','thin','parked','down'): return k
    if t:
        if t['res']=='no_dns': return 'gone'
        if t['res'].startswith('ok_'):
            x=t.get('ptext',''); raw=t.get('raw','')
            if len(raw)<400 and '/lander' in raw or PARK.search(x[:1500]) and len(x)<1500: return 'parked'
            if WALL.search(x[:400]): return 'wall'
            if len(x)<950 and SOON.search(x): return 'down'
            return 'http_only' if t['res']=='ok_http' else 'thin'
        codes=[a[3] for a in t.get('tries',[])]; rcs=[a[2] for a in t.get('tries',[])]
        if any(c in(403,429,401,406,409,503) for c in codes): return 'wall'
        if any(c in(404,410) for c in codes): return 'missing'
        if any(c>=500 for c in codes): return 'server error'
        if 60 in rcs: return 'bad certificate'
        return 'no answer'
    if k in('http404','http410'): return 'missing'
    if k.startswith('http5'): return 'server error'
    return 'wall' if k.startswith('http4') else 'no answer'
if __name__=='__main__':
    Y=years(); recs=[]; I=info(list(F.values()))
    for k,r,t in merged():
        o=record(r,F[k]); o['outcome']=outcome(r,t); o['via']=r.get('via','')
        if o['kind']=='read':
            ps=[p for p in r['pages'] if not p.get('err') and p.get('s',200)<400]
            al=' \n '.join((p.get('title') or '')+' \n '+(p.get('text') or '')+' \n '+(p.get('attr') or '') for p in ps)
            o['belongs']=belongs(k[0],I[k],al,r.get('html')); o['home']=r['pages'][0]['u']
            o['contact']=next((p['u'] for p in r['pages'][1:] if p['k']=='contact' and not p.get('err')),None); o['robots_all']=bool(r.get('robots_block_all'))
        if o['kind']=='read' or o['outcome']=='read': o.update(basics(r))
        ys=[Y[(k[0],n)] for n in F[k]['lic'] if (k[0],n) in Y]; o['since']=min(ys) if ys else None
        recs.append(o)
    with open(f'{W}/crawl/final.jsonl','w') as f:
        for o in recs: f.write(json.dumps(o)+'\n')
    print(len(recs),collections.Counter(o['outcome'] for o in recs).most_common())
