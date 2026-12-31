import json,re,collections,statistics as s
R=[json.loads(l) for l in open('dupage.jsonl')]; W=json.load(open('wp.json'))
print(collections.Counter(r.get('err','ok') for r in R))
bad=re.compile(r'one moment, please|just a moment|account suspended|domain (is )?for sale|buy this domain|slot gacor|judi online|parked',re.I)
ok=[r for r in R if not r.get('err') and r['len']>1500 and not bad.search(r['title']+r['text'][:400])]
d={}
for r in ok: d.setdefault(re.sub(r'^www\.','',re.sub(r'https?://','',r['final']).split('/')[0]),r)
ok=list(d.values()); wp=[r for r in ok if r['wp']]
print('read',len(ok),'wordpress',len(wp),collections.Counter(p for r in ok for p in r['plat'][:1] if not r['wp']).most_common())
def ver(r):
    for g in r['gen']:
        m=re.match(r'WordPress ([\d.]+)$',g)
        if m: return m[1]
    return r.get('wpfeed')
V=[(r,ver(r)) for r in wp]; K=[(r,v) for r,v in V if v]
print('version shown',len(K),collections.Counter('.'.join(v.split('.')[:2]) for _,v in K).most_common(20)); full=collections.Counter(v for _,v in K); print(full.most_common(15))
from functools import reduce
t=lambda v:tuple(int(x) for x in v.split('.'))
# latest patch of every branch on Nov 18, 2026
latest={'7.2':'7.2','7.1':'7.1.5','7.0':'7.0.9','6.9':'6.9.12','6.8':'6.8.13','6.7':'6.7.12','6.6':'6.6.12','6.5':'6.5.15','6.4':'6.4.15','6.3':'6.3.15','6.2':'6.2.16','6.1':'6.1.17','6.0':'6.0.19','5.9':'5.9.21','5.8':'5.8.20','5.7':'5.7.22','5.6':'5.6.24','5.5':'5.5.25','5.4':'5.4.26','5.3':'5.3.28','5.2':'5.2.31','5.1':'5.1.29','5.0':'5.0.32','4.9':'4.9.36','4.8':'4.8.35','4.7':'4.7.40'}
br=lambda v:'.'.join(v.split('.')[:2])
miss=[(r['d'],v) for r,v in K if br(v) not in latest or t(v)<t(latest[br(v)])]
print('missing a patch for own branch',len(miss),'of',len(K)); print('before 7.2',sum(t(v)<(7,2) for _,v in K),'before 7.0',sum(t(v)<(7,0) for _,v in K),'before 6.0',sum(t(v)<(6,0) for _,v in K))
pl=[len(r['plugins']) for r in wp]; print('plugins visible: quartiles',s.quantiles(pl,n=4),'max',max(pl)); C=collections.Counter(p for r in wp for p in r['plugins']); print(C.most_common(45))
print('builders', {k:sum(any(re.fullmatch(x,p) for p in r['plugins']+r['theme']) for r in wp) for k,x in dict(elementor='elementor',divi='Divi|divi.*',wpbakery='js_composer',beaver='bb-plugin|beaver-builder.*',avada='Avada|fusion-builder').items()})
json.dump([dict(d=r['d'],v=ver(r),plugins=r['plugins'],gen=r['gen'],cat=r['cat'],town=r['town']) for r in wp],open('dup_wp.json','w'))
