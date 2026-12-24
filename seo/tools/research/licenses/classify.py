"""Turn stored pages into one record per website. Private output: names of sites never leave the work folder."""
import os
import sys, json, re, collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from detect import *; from books import book, flkey; from norm import name_match, nname
from rapidfuzz.distance import DamerauLevenshtein as DL
GENR=re.compile(r'(?:licen[sc]es?|\blic\b|\bregistration|\bregist(?:ered|ry))[ \t]{0,3}(?:(?:no|num|number|nbr|id)\b\.?|#|:|\.)[^\d\n]{0,18}\d[\dA-Z\-./]{3,}|(?:licen[sc]es?|licen[sc]ed|\blic\b)[^\d\n]{0,12}\d{5,}|\b(?:RMP|MPL|ROC|CSLB|CCB|TECL|TACL[AB]?|HIC|ECL?|CGC|CAC|CFC|CCC|M)[\s#:.\-]{1,4}\d{4,}|\blic[a-z.]{0,6}\s?(?:no\.?|#|:)\s?[#A-Z]{0,9}[\-*]?[A-Z0-9]{0,4}\d{3,}',re.I)
def keyof(st,x):
    if st=='WA': return wz(x)
    if st=='FL': return flkey(x)
    if st=='IL': return re.sub(r'\D','',x)
    return x if st=='TX' else re.sub(r'\D','',x).lstrip('0')
def shown_numbers(st,text):
    """Every license-format number in the text, in the state's own format."""
    o=[]
    if st=='TX':
        o=[('TACL '+x.lstrip('0')) for x in TACL.findall(text)]+[('TECL '+x.lstrip('0')) for x in TECL.findall(text)]+[('TECL '+x.lstrip('0')) for x in TDLRN.findall(text)]
    elif st=='IL': o=[a+b for a,b in ILNO.findall(text)]
    elif st=='WA':
        B=book('WA')
        for x in other('WA',text):
            k=wz(x)
            if k in B: o.append(k); continue
            # not in the state's list: count it only when the page calls it a license, so street addresses and file names stay out
            i=text.find(x); near_=text[max(0,i-45):i+len(x)+25].lower()
            if re.search(r'[A-Z]',wn(x)[-2:]) and re.search(r'[A-Z]{4}',wn(x)) and re.search(r'lic|regist|contractor|ubi|#|l&i|bonded|insured',near_) and not re.search(r'\.(?:jpe?g|png|webp)',near_) and 'office' not in x.lower(): o.append(k)
    elif st=='CA':
        for m in GEN['CA'].finditer(text):
            a=text[max(0,m.start()-22):m.start()].lower(); lab=m.group(0).lower()
            if re.search(r'\b(nv|nevada|az|arizona|roc|or|oregon|ccb|wa|washington|hi|hawaii|ut|utah|co|dre|bre|real estate|nmls|insurance|tx|texas|fl|florida|pest|driver)\b[\s:.#-]*$',a) or 'dre' in lab: continue
            o.append(re.sub(r'\D','',m.group(1)).lstrip('0'))
    elif st=='OR':
        for m in GEN['OR'].finditer(text):
            a=text[max(0,m.start()-22):m.start()].lower()
            if re.search(r'\b(nv|nevada|az|arizona|roc|ca|california|cslb|wa|washington|id|idaho|ok|dea|real estate|nmls|insurance|pest|lcb)\b[\s:.#-]*$',a): continue
            x=m.group(1); lab=m.group(0).lower()
            # four digits after "licensed" are nearly always a year or a street number, so those need the board's own label
            if len(x)==4 and 'ccb' not in lab: continue
            if 'ok license' in (a+lab) or 'roc#' in (a+lab): continue
            o.append(x.lstrip('0'))
    else: o=[wn(x) for x in other(st,text)]
    return list(dict.fromkeys(x for x in o if x))
def near(st,a,b):
    """One slip away: a digit or letter wrong, missing, added, or two swapped."""
    if st=='FL':
        A,B_=flkey(a),flkey(b); return A!=B_ and (DL.distance(A[1],B_[1])<=1 and A[0]==B_[0] or A[1]==B_[1])
    a,b=(re.sub(r'^\D+ ?','',x) if st=='TX' else x for x in (a,b))
    return a!=b and len(b)>=5 and DL.distance(a,b)<=(2 if st=='WA' else 1)
def judge(st,f,shown):
    """own / typo / old / another / unlisted, for a site that doesn't show its matched number."""
    B=book(st); nos=nos_of(f); res=[]
    names=[f['name']]+[l['n'] for l in f['lic'].values()]
    for x in shown:
        k=keyof(st,x); rec=B.get(k)
        mine=rec and any(name_match([n for n in r[2] if n],f['name'],f['site']) or any(nname(n) and nname(n)==nname(m) for n in r[2] for m in names) for r in rec)
        if rec and any(r[0] for r in rec):
            if mine: res.append(('own2',x,rec[0])); continue
            nn=[n for n in nos if near(st,x if st in('FL','TX') else k,n if st in('FL','TX') else keyof(st,n))]
            res.append(('typo_other' if nn else 'another',x,rec[0])); continue
        nn=[n for n in nos if near(st,x if st in('FL','TX') else k,n if st in('FL','TX') else keyof(st,n))]
        if nn: res.append(('typo',x,(None,'near '+nn[0],[]))); continue
        if rec: res.append(('old',x,rec[0])); continue
        res.append(('unlisted',x,None))
    order=['own2','typo','typo_other','old','another','unlisted']
    res.sort(key=lambda r:order.index(r[0])); return res
def snippet(text,x,st):
    d=re.sub(r'\D','',x)[-4:]
    m=re.search(re.escape(d),text); 
    return re.sub(r'\s+',' ',text[max(0,m.start()-70):m.start()+25]) if m else ''
def record(r,f):
    st=r['st']; k=kind(r); o={'st':st,'site':r['site'],'trade':f['trade'],'kind':k}
    if k!='read': return o
    ps=[p for p in r['pages'] if not p.get('err') and p.get('s',200)<400]
    H=ps[0]['text']+' \n '+ps[0]['attr']; al=' \n '.join(p.get('text','')+' \n '+p.get('attr','') for p in ps)
    H=(ps[0].get('title') or '')+' \n '+H; al=(ps[0].get('title') or '')+' \n '+al
    nos=nos_of(f); o['pages']=len(ps); o['n_lic']=len(nos)
    o['own_home']=own(st,nos,H); o['own']=o['own_home'] or own(st,nos,al)
    if not o['own'] and in_code(st,nos,r.get('html')): o['own']=o['own_home']=True; o['code']=True
    sh=shown_numbers(st,al); o['shown']=sh[:8]
    j=judge(st,f,sh) if not o['own'] else []
    o['judge']=[(a,b,(c[1] if c else ''),(c[2][0] if c and c[2] else '')) for a,b,c in j][:4]
    o['status']='own' if o['own'] or (j and j[0][0]=='own2') else (j[0][0] if j else 'none')
    if o['status'] not in('own','none'): o['snip']=snippet(al,j[0][1],st)
    if o['status']=='none':
        m=GENR.search(al)
        if m: o['gen']=re.sub(r'\s+',' ',al[max(0,m.start()-50):m.end()+30])
    o['licensed']=bool(LICWORD.search(al)); o['bonded']=bool(BOND.search(al)); o['lbi']=bool(LBI.search(al))
    if o['bonded']:
        m=BOND.search(al); o['bsnip']=re.sub(r'\s+',' ',al[max(0,m.start()-60):m.start()+50])
    return o
if __name__=='__main__':
    F={(s['st'],s['site']):s for s in json.load(open(f'{W}/crawl/sample.json'))}
    out=open(f'{W}/crawl/rec.jsonl','w'); C=collections.defaultdict(collections.Counter); ex=collections.defaultdict(list)
    for r in load(f'{W}/crawl/main.jsonl.gz'):
        o=record(r,F[(r['st'],r['site'])]); out.write(json.dumps(o)+'\n')
        if o['kind']=='read':
            C[o['st']]['n']+=1; C[o['st']][o['status']]+=1
            if o['status'] not in('own','none'): ex[(o['st'],o['status'])].append((o['site'],nos_of(F[(r['st'],r['site'])])[:2],o['judge'][:1],o['snip']))
    for st in sorted(C): n=C[st]['n']; print(st,n,{k:f"{v} ({100*v/n:.1f}%)" for k,v in C[st].items() if k!='n'})
    if len(sys.argv)>1:
        for k in sorted(ex): print('##',k,len(ex[k])); [print('   ',x) for x in ex[k][:int(sys.argv[1])]]
