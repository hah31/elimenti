"""Match active state licenses to map listings by phone number, one row per website."""
import os
import csv, json, sys, re, collections, datetime as dt
import duckdb
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from norm import *
W=os.environ.get('LICENSE_STUDY_DIR','license-study'); today=dt.date(2026,12,24)
def d(x,f='%m/%d/%Y'):
    try: return dt.datetime.strptime(x.strip()[:10],f).date()
    except Exception: return None
def lic_rows(st):
    if st=='WA':
        for r in csv.DictReader(open(f'{W}/lic/wa.csv')):
            if r['contractorlicensestatus']=='ACTIVE' and (d(r['licenseexpirationdate'],'%Y-%m-%d') or today)>=today:
                yield {'no':r['contractorlicensenumber'],'names':[r['businessname']],'ph':ph10(r['phonenumber']),'cls':r['contractorlicensetypecodedesc']+'|'+r['specialtycode1desc'].strip()+'|'+r['specialtycode2desc'].strip(),'city':r['city'],'zip':r['zip'][:5]}
    if st=='OR':
        g={}
        for r in csv.DictReader(open(f'{W}/lic/or.csv')):
            if (d(r['lic_exp_date']) or today)<today: continue
            x=g.setdefault(r['license_number'],{'no':r['license_number'],'names':[r['full_name']],'ph':ph10(r['phone_number']),'cls':set(),'city':r['city'],'zip':r['zip_code'][:5]})
            x['cls'].add(r['endorsement_text'])
        for x in g.values(): x['cls']='|'.join(sorted(x['cls'])); yield x
    if st=='TX':
        for r in csv.DictReader(open(f'{W}/lic/tx.csv')):
            if r['license_type']!='Electrical Contractor' or (d(r['license_expiration_date_mmddccyy']) or dt.date(2000,1,1))<today: continue
            yield {'no':r['license_number'],'names':[r['business_name'],r['owner_name']],'ph':ph10(r['business_telephone'] or r['owner_telephone']),'cls':'ELECTRICAL CONTRACTOR','city':r['business_city_state_zip'],'zip':(re.findall(r'(\d{5})',r['business_city_state_zip']) or [''])[-1]}
    if st=='CA':
        for r in csv.DictReader(open(f'{W}/lic/ca_all.csv',encoding='utf-8',errors='replace')):
            if (r['PrimaryStatus'] or '').strip().upper()!='CLEAR' or (d(r['ExpirationDate'] or '') or dt.date(2000,1,1))<today: continue
            yield {'no':r['LicenseNo'],'names':[r['BusinessName'],r['BUS-NAME-2'],r['FullBusinessName']],'ph':ph10(r['BusinessPhone']),'cls':r['Classifications(s)'],'city':r['City'],'zip':(r['ZIPCode'] or '')[:5]}
PARQ={'WA':'pnw','OR':'pnw','CA':'CA','TX':'TX'}
def build(st):
    L=list(lic_rows(st)); byph=collections.defaultdict(list)
    for x in L:
        if x['ph']: byph[x['ph']].append(x)
    c=duckdb.connect()
    P=c.execute(f"""SELECT id,name,websites,phones,cat,hier,city,zip,brand_wd,confidence,operating_status FROM '{W}/ov/{PARQ[st]}.parquet' WHERE region IN ('{st}','US-{st}') AND len(websites)>0 AND len(phones)>0""").fetchall()
    # how many different places use each site: many = chain or franchise
    use=collections.Counter(); 
    for r in P:
        for k in {site_key(u) for u in r[2] if u}: use[k]+=1
    S={}; why=collections.Counter()
    for (pid,name,webs,phs,cat,hier,city,zp,bw,conf,op) in P:
        ls=[x for p in {ph10(p) for p in phs if p} if p for x in byph.get(p,())]
        if not ls: continue
        why['listing with a matching licensed phone']+=1
        if op=='permanently_closed': why['marked closed']+=1; continue
        if bw: why['chain or franchise (brand tag)']+=1; continue
        url=next((u for u in webs if u and site_key(u)),None)
        if not url: why['no website of its own']+=1; continue
        k=site_key(url)
        if use[k]>4: why['same website on five or more listings']+=1; continue
        m=[x for x in ls if name_match(x['names'],name,k)]
        if not m: why['names do not match']+=1; continue
        s=S.setdefault(k,{'st':st,'site':k,'url':url,'name':name,'lic':{},'cat':cat,'hier':hier,'city':city,'zip':zp,'conf':conf})
        for x in m: s['lic'][x['no']]={'n':x['names'][0],'cls':x['cls']}
        for x in ls: s.setdefault('alllic',{})[x['no']]=1
    print(st,'active licenses',len(L),'with phone',sum(1 for x in L if x['ph']),'| listings with site+phone',len(P),'|',dict(why),'| websites',len(S))
    json.dump(list(S.values()),open(f'{W}/ov/frame_{st}.json','w'))
    return S
if __name__=='__main__':
    for st in sys.argv[1:]: build(st)
