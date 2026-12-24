"""Name-based frames for the lists that carry no phone number: Florida, Illinois roofers, Texas A/C."""
import csv, json, sys, re, collections, datetime as dt, duckdb, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from norm import *; from trades import trade
W=os.environ.get('LICENSE_STUDY_DIR','license-study'); today=dt.date(2026,12,24)
def d(x):
    try: return dt.datetime.strptime(x.strip()[:10],'%m/%d/%Y').date()
    except Exception: return None
def fl():
    for f in ('fl_CONSTRUCTIONLICENSE_1.csv','fl_el.csv'):
        if not os.path.exists(f'{W}/lic/{f}'): continue
        for r in csv.reader(open(f'{W}/lic/{f}',encoding='latin-1')):
            if len(r)<21 or r[1] in ('QB','FRO'): continue
            if r[13]!='C' or r[14]!='A' or (d(r[17]) or dt.date(2000,1,1))<today: continue
            yield {'no':r[20] or r[1]+r[12],'names':[r[3]],'cls':r[1],'city':r[8].upper().strip(),'zip':r[10][:5]}
def il():
    for r in csv.DictReader(open(f'{W}/lic/il.csv')):
        if r['license_status']=='ACTIVE' and r['description']=='LICENSED ROOFING CONTRACTOR' and (d(r['expiration_date']) or today)>=today:
            yield {'no':r['license_number'],'names':[r['business_name'],r['businessdba']],'cls':'ROOFING','city':r['city'].upper().strip(),'zip':r['zip'][:5]}
def txac():
    for r in csv.DictReader(open(f'{W}/lic/tx.csv')):
        if r['license_type']=='A/C Contractor' and (d(r['license_expiration_date_mmddccyy']) or dt.date(2000,1,1))>=today and r['business_name']:
            yield {'no':r['license_number'],'names':[r['business_name']],'cls':'A/C '+r['license_subtype'],'county':r['business_county'].upper().strip()}
def zip2county():
    z=collections.defaultdict(collections.Counter)
    for r in csv.DictReader(open(f'{W}/lic/tx.csv')):
        m=re.findall(r'(\d{5})(?:-\d{4})?\s*$',r['business_city_state_zip'])
        if m and r['business_county']: z[m[0]][r['business_county'].upper().strip()]+=1
    return {k:v.most_common(1)[0][0] for k,v in z.items()}
def build(key,st,rows,parq):
    L=list(rows); by=collections.defaultdict(list)
    for x in L:
        for n in x['names']:
            k=nname(n)
            if len(k)>=4: by[k].append(x)
    # names must be specific: drop names carried by several unrelated licenses in different places
    c=duckdb.connect()
    P=c.execute(f"SELECT id,name,websites,phones,cat,hier,city,zip,brand_wd,confidence,operating_status FROM '{W}/ov/{parq}.parquet' WHERE region IN ('{st}','US-{st}') AND len(websites)>0").fetchall()
    use=collections.Counter()
    for r in P:
        for k in {site_key(u) for u in r[2] if u}: use[k]+=1
    Z=zip2county() if key=='TXAC' else None
    S={}; why=collections.Counter()
    for (pid,name,webs,phs,cat,hier,city,zp,bw,conf,op) in P:
        ls=by.get(nname(name))
        if not ls: continue
        why['same name']+=1
        if key=='TXAC': ls=[x for x in ls if Z.get((zp or '')[:5])==x['county']]
        else: ls=[x for x in ls if x['zip']==(zp or '')[:5] or x['city']==(city or '').upper().strip()]
        if not ls: why['different place']+=1; continue
        if op=='permanently_closed': why['closed']+=1; continue
        if bw: why['brand']+=1; continue
        url=next((u for u in webs if u and site_key(u)),None)
        if not url: why['no site of its own']+=1; continue
        k=site_key(url)
        if use[k]>4: why['site on 5+ listings']+=1; continue
        s=S.setdefault(k,{'st':key,'site':k,'url':url,'name':name,'lic':{},'cat':cat,'hier':hier,'city':city,'zip':zp,'conf':conf})
        for x in ls: s['lic'][x['no']]={'n':x['names'][0],'cls':x['cls']}
    U={h:(n,nr) for h,n,nr in c.execute(f"select h,n,nr from '{W}/ov/us_hosts.parquet' where n>=4").fetchall()}
    T=collections.Counter()
    for s in S.values(): T[trade(s['cat'],s['name'],[l['cls'] for l in s['lic'].values()],st)]+=1
    print(key,'active licenses',len(L),dict(why),'websites',len(S),dict(T.most_common()))
    json.dump(list(S.values()),open(f'{W}/ov/frame_{key}.json','w'))
build('FL','FL',fl(),'FL'); build('IL','IL',il(),'IL'); build('TXAC','TX',txac(),'TX')
