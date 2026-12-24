"""Sites that show the firm's town or ZIP code but not its phone number: does the firm's name appear on the site too?"""
import os
import sys,json,re,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from detect import *
from norm import nname
from merge import merged, F
fin={}
for l in open(f'{W}/crawl/final.jsonl'):
    o=json.loads(l)
    if o['kind']=='read' and o['belongs'] in('town','zip'): fin[(o['st'],o['site'])]=o
def names(s):
    out=set()
    for n in [s['name']]+[x['n'] for x in s['lic'].values()]:
        n=re.sub(r'\bd\s?/?b\s?/?a\b.*$','',n or '',flags=re.I); k=nname(n)
        if len(k)>=4: out.add(k)
    return out
res={}; C=collections.Counter()
for k,r,t in merged():
    if k not in fin: continue
    ps=[p for p in r['pages'] if not p.get('err') and p.get('s',200)<400]
    al=nname(' . '.join((p.get('title') or '')+' '+(p.get('text') or '')+' '+(p.get('attr') or '') for p in ps)); sq=al.replace(' ','')
    dom=re.sub(r'[^a-z0-9]','',k[1].split('.')[0]); hit=''
    for n in names(F[k]):
        q=n.replace(' ','')
        if re.search(r'\b'+re.escape(n)+r'\b',al) or (len(q)>=8 and q in sq): hit='name on the site'; break
        if len(q)>=6 and (q==dom or (len(q)>=9 and q in dom)): hit='name in the address'; break
    res['|'.join(k)]=hit or 'no'; C[(hit or 'no',fin[k]['status']=='none')]+=1
json.dump(res,open(f'{W}/crawl/namecheck.json','w'))
print(C)
bad=[k for k,v in res.items() if v=='no']; print(len(bad)); import random; random.seed(2)
for k in random.sample(bad,45):
    st,s=k.split('|'); f=F[(st,s)]; print(st,s,'|',f['name'],'|',[x['n'] for x in f['lic'].values()][:2],'|',fin[(st,s)]['status'],'|',(fin[(st,s)].get('title') or '')[:70])
