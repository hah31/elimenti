"""Does the website itself point back to the firm on the listing? Phone, town, ZIP or state seen anywhere on the pages read."""
import os
import sys,json,re,csv,collections,duckdb
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from detect import *
from norm import *
SN={'CA':'california','FL':'florida','IL':'illinois','OR':'oregon','TX':'texas','WA':'washington'}
ZR={'CA':r'9[0-6]\d{3}','FL':r'3[2-4]\d{3}','IL':r'6[0-2]\d{3}','OR':r'97\d{3}','TX':r'(?:7[5-9]\d{3}|885\d\d)','WA':r'9(?:8[0-9]|9[0-4])\d{2}'}
def d10(p):
    x=re.sub(r'\D','',p or ''); return x[-10:] if len(x)>=10 else ''
def info(S):
    I={(s['st'],s['site']):{'ph':set(),'city':{(s.get('city') or '').lower()},'zip':{(s.get('zip') or '')[:5]}} for s in S}
    c=duckdb.connect()
    for st in SN:
        f='pnw' if st in('OR','WA') else st
        for w,p,ci,z,reg in c.execute(f"select websites,phones,city,zip,region from '{W}/ov/{f}.parquet' where len(websites)>0").fetchall():
            if (reg or '')[-2:]!=st: continue
            for u in w:
                h=host(u); h=h[4:] if h.startswith('www.') else h
                k=(st,h)
                if k in I:
                    I[k]['ph']|={d10(x) for x in (p or [])}; I[k]['city'].add((ci or '').lower()); I[k]['zip'].add((z or '')[:5])
    L={}
    for r in csv.DictReader(open(f'{W}/lic/ca_all.csv',encoding='utf-8',errors='replace')): L[('CA',r['LicenseNo'])]=(d10(r['BusinessPhone']),(r['City'] or '').lower(),(r['ZIPCode'] or '')[:5])
    for r in csv.DictReader(open(f'{W}/lic/or.csv')): L[('OR',r['license_number'])]=(d10(r['phone_number']),r['city'].lower(),r['zip_code'][:5])
    for r in csv.DictReader(open(f'{W}/lic/wa.csv')): L[('WA',r['contractorlicensenumber'])]=(d10(r['phonenumber']),r['city'].lower(),r['zip'][:5])
    for r in csv.DictReader(open(f'{W}/lic/il.csv')): L[('IL',r['license_number'])]=('',r['city'].lower(),r['zip'][:5])
    for s in S:
        for n in s['lic']:
            v=L.get((s['st'],n))
            if v: I[(s['st'],s['site'])]['ph'].add(v[0]); I[(s['st'],s['site'])]['city'].add(v[1]); I[(s['st'],s['site'])]['zip'].add(v[2])
    for v in I.values():
        for k in v: v[k].discard('')
        v['city']={x for x in v['city'] if len(x)>=4}; v['zip']={x for x in v['zip'] if len(x)==5}
    return I
def belongs(st,i,text,html=''):
    dg=re.sub(r'\D','',text)
    if any(p in dg for p in i['ph']) : return 'phone'
    hd=re.sub(r'[\s().+\-]','',html or '')
    if any(p in hd for p in i['ph']): return 'phone'
    low=text.lower()
    if any(re.search(r'\b(?:'+re.escape(c.title())+'|'+re.escape(c.upper())+r')\b',text) for c in i['city']): return 'town'
    if any(re.search(r'\b'+z+r'\b',text) for z in i['zip']): return 'zip'
    if SN[st] in low or re.search(r'\b'+st+r'\.?,?\s+'+ZR[st]+r'\b',text): return 'state'
    return 'no'
if __name__=='__main__':
    S=json.load(open(f'{W}/crawl/sample.json')); I=info(S)
    print('with phone',sum(bool(v['ph']) for v in I.values()),len(I))
    rec={}
    for l in open(f'{W}/crawl/rec.jsonl'):
        o=json.loads(l); rec[(o['st'],o['site'])]=o
    C=collections.Counter(); out={}
    for r in load(f'{W}/crawl/main.jsonl.gz'):
        k=(r['st'],r['site']); o=rec.get(k)
        if not o or o['kind']!='read': continue
        ps=[p for p in r['pages'] if not p.get('err') and p.get('s',200)<400]
        al=' \n '.join((p.get('title') or '')+' \n '+(p.get('text') or '')+' \n '+(p.get('attr') or '') for p in ps)
        b=belongs(k[0],I[k],al,r.get('html')); out['|'.join(k)]=b; C[(k[0],b,o['status']=='none')]+=1
    json.dump(out,open(f'{W}/crawl/belongs.json','w'))
    for st in SN: print(st,{b:(C[(st,b,False)],C[(st,b,True)]) for b in('phone','town','zip','state','no')})
