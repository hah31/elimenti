import json,re,collections,statistics as s,sys
def load(f): return [json.loads(l) for l in open(f)]
BAD=re.compile(r'just a moment|access denied|verify you are human|one moment, please|suspended|for sale',re.I)
EM=re.compile(r'[\w.+-]+@[\w-]+\.[a-z.]{2,}',re.I)
def an(r):
    h=r.get('home') or {}
    if h.get('err') or (h.get('status') or 0)>=400 or BAD.search(h.get('title','')) : return None
    pg=[h]+[x for x in [r.get('port')]+(r.get('info') or []) if x and not x.get('err') and (x.get('status') or 0)<400]
    o=dict(d=r['d'],pages=len(pg))
    f=[]
    for p in pg:
        fl=[x for x in p['fields']]
        if len(fl)>=3: f.append((len(fl),p['url'],[x[1] for x in fl]))
        fr=[u for u in p['frames'] if re.search(r'typeform|jotform|hsforms|dubsado|honeybook|google.com/forms|formstack|wufoo|cognito|airtable|paperform|squarespace.*form|wixforms|studiodesigner|fillout|tally',u,re.I)]
        if fr: f.append((99,p['url'],fr))
    f.sort(reverse=True); o['form']=f[:1]
    txt=' '.join(p['text'] for p in pg); o['email']=bool(EM.search(txt)) or any(p['mailto'] for p in pg); o['phone']=bool(re.search(r'\(?\d{3}\)?[\s.\-]{1,2}\d{3}[\s.\-]\d{4}|\+\d{1,3}[\s\d().-]{8,}',txt))
    o['money']=[txt[max(0,m.start()-90):m.end()+60].replace('\n',' ') for m in re.finditer(r'\$\s?\d[\d,.]*\s?[kKmM]?|minimum (project|investment|budget|fee)|design fee|(project|investment|budget) minimum|hourly rate|starting at',txt)][:3]
    fm=' '.join(sum([x[2] for x in f],[])); o['asks']={k:bool(re.search(p,fm,re.I)) for k,p in dict(budget='budget|invest',timeline='timeline|when|start date|timing|completion|date',location='location|address|city|town|where|zip',scope='scope|type of|service|square|rooms|residential|project',hear='hear|referr|find us').items()}
    pr=[p for p in (r.get('proj') or []) if not p.get('err') and (p.get('status') or 0)<400]; o['projwords']=[p['words'] for p in pr]; o['projimgs']=[p['imgs'] for p in pr]; o['kids']=len(r.get('kids') or []); o['how']=r.get('how'); o['pt']=[(p['title'][:60],p['url'][-50:],p['words'],p['imgs']) for p in pr]
    return o
if __name__=='__main__':
    A=[an(r) for r in load(sys.argv[1])]; U=[a for a in A if a]; print(len(A),'usable',len(U))
    for k in('form','email','phone','money'): print(k,sum(bool(a[k]) for a in U))
    print('email no form',sum(a['email'] and not a['form'] for a in U),'neither',[a['d'] for a in U if not a['email'] and not a['form']])
    for a in U:
        if a['form']: print('FORM',a['d'],a['form'][0][0],a['form'][0][1][-40:],a['form'][0][2][:14],{k for k,v in a['asks'].items() if v})
    for a in U:
        if a['money']: print('MONEY',a['d'],a['money'][:2])
    if len(sys.argv)>2:
        for a in U: print('P',a['d'],a['how'],a['kids'],a['pt'])
