"""The state lists as lookups: number -> (active?, status, holder's name)."""
import os
import csv, re, collections, datetime as dt, functools, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from detect import W, wn, wz
today=dt.date(2026,12,24)
def d(x,f='%m/%d/%Y'):
    try: return dt.datetime.strptime((x or '').strip()[:10],f).date()
    except Exception: return None
def flkey(x):
    x=wn(x); m=re.match(r'([A-Z]+?)(?:[CA](?=0|\d))?0*(\d+)$',x)
    return (m.group(1)[:3],m.group(2)) if m else (x,'')
@functools.lru_cache(None)
def book(st):
    B=collections.defaultdict(list)
    if st=='WA':
        for r in csv.DictReader(open(f'{W}/lic/wa.csv')): B[wz(r['contractorlicensenumber'])].append((r['contractorlicensestatus']=='ACTIVE',r['contractorlicensestatus'],[r['businessname'],r['primaryprincipalname']]))
    if st=='OR':
        for r in csv.DictReader(open(f'{W}/lic/or.csv')): B[r['license_number'].lstrip('0')].append((True,'ACTIVE',[r['full_name'],r['rmi_name']]))
    if st=='CA':
        for r in csv.DictReader(open(f'{W}/lic/ca_all.csv',encoding='utf-8',errors='replace')):
            e=d(r['ExpirationDate']); s=(r['PrimaryStatus'] or '').strip()
            live=e and e>=today
            B[r['LicenseNo'].lstrip('0')].append((bool(live and s.upper()=='CLEAR'),s if live else 'EXPIRED '+(r['ExpirationDate'] or ''),[r['BusinessName'],r['BUS-NAME-2'],r['FullBusinessName']]))
    if st=='FL':
        for f in ('fl_CONSTRUCTIONLICENSE_1.csv','fl_el.csv'):
            for r in csv.reader(open(f'{W}/lic/{f}',encoding='latin-1')):
                if len(r)<21 or r[1] in('QB','FRO') or not r[20]: continue
                e=d(r[17]); B[flkey(r[20])].append((r[13]=='C' and r[14]=='A' and bool(e and e>=today),r[13]+r[14],[r[3],r[2]]))
    if st=='IL':
        for r in csv.DictReader(open(f'{W}/lic/il.csv')):
            n=re.sub(r'\D','',r['license_number'])
            if n: B[n].append((r['license_status']=='ACTIVE',r['license_status'],[r['business_name'],r['businessdba'],(r['first_name']+' '+r['last_name']).strip()]))
    if st=='TX':
        for r in csv.DictReader(open(f'{W}/lic/tx.csv')):
            k=('TACL ' if r['license_type']=='A/C Contractor' else 'TECL ')+r['license_number'].lstrip('0'); e=d(r['license_expiration_date_mmddccyy'])
            B[k].append((bool(e and e>=today),'ACTIVE' if e and e>=today else 'EXPIRED '+r['license_expiration_date_mmddccyy'],[r['business_name'],r['owner_name']]))
    return dict(B)
if __name__=='__main__':
    for s in ('WA','OR','CA','FL','IL','TX'):
        b=book(s); print(s,len(b),sum(1 for v in b.values() if any(x[0] for x in v)))
