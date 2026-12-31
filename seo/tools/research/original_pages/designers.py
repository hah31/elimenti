import json,re,collections,statistics as s,sys
from des import load,EM,BAD
from urllib.parse import urlparse
def form(p):
    n=[x[1].lower() for x in p['fields'] if not re.search(r'search|privacy|do not sell|cookie|enable ',x[1],re.I)]; ty=[x[0].lower() for x in p['fields']]
    j=' | '.join(n)
    ok=re.search('mail',j) and (re.search(r'message|tell us|project|inquir|enquir|details|comment|describe|question|help you|about your|share',j) or 'textarea' in ty) and len(n)>=3
    return n if ok else None
def an(r,interior=False):
    h=r.get('home') or {}
    if h.get('err') or (h.get('status') or 0)>=400 or BAD.search(h.get('title','')): return None
    if h['words']<3 and h['imgs']==0: return None
    pg=[h]+[x for x in [r.get('port')]+(r.get('info') or []) if x and not x.get('err') and (x.get('status') or 0)<400]
    t=' '.join(p['text'] for p in pg)
    if interior and not re.search(r'interior|design',t,re.I): return None
    F=[(p['url'],form(p)) for p in pg if form(p)]; fr=[u for p in pg for u in p['frames'] if re.search(r'typeform|jotform|hsforms|dubsado|honeybook|google.com/forms|formstack|wufoo|cognito|airtable|paperform|fillout|tally\.so',u,re.I)]
    j=' | '.join(sum([f[1] for f in F],[]))
    price=[re.sub(r'\s+',' ',t[max(0,m.start()-80):m.end()+80]) for m in re.finditer(r'minimum (project|investment|budget|fee|engagement)|(project|investment|budget|design) minimum|hourly rate|per hour|/\s?hour|/hr|flat fee|design fee|projects? (typically )?(start|begin)s? (at|around|from)|starting (at|from) \$|consultation fee',t,re.I)]
    pr=[p for p in (r.get('proj') or []) if not p.get('err') and (p.get('status') or 0)<400 and p['imgs']>0]
    return dict(d=r['d'],form=bool(F or fr),F=F,fr=fr,budget=bool(re.search(r'budget|invest|\$',j)),timeline=bool(re.search(r'timeline|timing|start date|when |completion',j)),loc=bool(re.search(r'address|city|location|zip|town',j)),email=bool(EM.search(t)) or any(p['mailto'] for p in pg),phone=bool(re.search(r'\(?\d{3}\)?[\s.\-]{1,2}\d{3}[\s.\-]\d{4}',t)),price=price,kids=len(r.get('kids') or []),how=r.get('how'),words=[p['words'] for p in pr],imgs=[p['imgs'] for p in pr],np=len(pg),hw=h['words'],title=h['title'])
# run on the AD100 only: a second, random sample of designers was too mixed (sign shops, realtors) to use
for f,i in (('ad100.jsonl',0),):
    A=[an(r,i) for r in load(f)]; U=[a for a in A if a]; n=len(U); print('\n#####',f,len(A),n)
    for k in ('form','budget','timeline','loc','email','phone','price'): print(' ',k,sum(bool(a[k]) for a in U),round(100*sum(bool(a[k]) for a in U)/n))
    print('  no form but email',sum(a['email'] and not a['form'] for a in U))
    P=[a for a in U if a['kids']>=3 and a['words']]; print('  with project pages',len(P),'median projects',s.median(a['kids'] for a in P),'words',s.median(s.median(a['words']) for a in P),'imgs',s.median(s.median(a['imgs']) for a in P))
    for a in U:
        if a['budget'] or a['price']: print('  *',a['d'],'BUDGET' if a['budget'] else '',a['price'][:2])
    print('  forms:',[(a['d'],a['F'][0][0][-28:] if a['F'] else a['fr'][0][:50],len(a['F'][0][1]) if a['F'] else '') for a in U if a['form']][:60 if not i else 12])
    if i: print([a['d']+':'+a['title'][:40] for a in U][:140])
