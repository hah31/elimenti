"""Keep the text of every site with no number found, so rule changes can be rechecked quickly; then pick more sites for the browser check."""
import sys,json,random,glob,os,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from detect import *
from merge import merged, F
fin={}
for l in open(f'{W}/crawl/final.jsonl'):
    o=json.loads(l)
    if o['kind']=='read' and o['belongs'] in('phone','town','zip'): fin[(o['st'],o['site'])]=o
NOTNUM=set(json.load(open(f'{W}/crawl/not_a_number.json')))   # pages where the match turned out to be a street number, a date or a contract number, checked by eye
fix=[]; none=set()
with open(f'{W}/crawl/none_text.jsonl','w') as f:
    for k,r,t in merged():
        o=fin.get(k)
        if not o or o['status']!='none': continue
        ps=[p for p in r['pages'] if not p.get('err') and p.get('s',200)<400]
        al=' \n '.join((p.get('title') or '')+' \n '+(p.get('text') or '')+' \n '+(p.get('attr') or '') for p in ps)
        if own(k[0],nos_of(F[k]),al): fix.append(k); continue
        if o.get('gen') and k[1] not in NOTNUM: continue
        if re.search(r'\bLCB\s*#?\s*\d{3,6}',al): continue   # Oregon's Landscape Contractors Board has its own numbers
        none.add(k); f.write(json.dumps({'st':k[0],'site':k[1],'text':al})+'\n')
json.dump([list(x) for x in fix],open(f'{W}/crawl/fix_own.json','w')); json.dump(sorted(list(x) for x in none),open(f'{W}/crawl/none_final.json','w'))
print('now own',len(fix),fix[:10],'none',len(none),collections.Counter(k[0] for k in none))
seen={tuple(os.path.basename(p)[:-5].split('_',1)) for p in glob.glob(f'{W}/second/*.json')}
print('already looked at and still none',collections.Counter(k[0] for k in none if k in seen))
N={'CA':120,'FL':110,'IL':60,'OR':90,'TX':90,'WA':70}; out=[]
for st,n in N.items():
    ks=sorted(k for k in none if k[0]==st and k not in seen); random.Random('third'+st).shuffle(ks)
    out+=[{'st':k[0],'site':k[1],'home':fin[k]['home'],'contact':fin[k]['contact']} for k in ks[:n]]
random.Random(6).shuffle(out)
if not os.path.exists(f'{W}/crawl/third.json'): json.dump(out,open(f'{W}/crawl/third.json','w')); print(len(out))
