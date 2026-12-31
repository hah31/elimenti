"""The phone and ZIP on each contractor's permits, for the four places that print them. Used to check the matches."""
import json,csv,io,re,collections,urllib.request,urllib.parse
from pull import q
from match import norm
D="'2019-01-01T00:00:00'"
O=collections.defaultdict(lambda: collections.defaultdict(lambda:[collections.Counter(),collections.Counter()]))
def add(city,R):
    for r in R:
        p=re.sub(r'\D','',r.get('p') or '')[-10:]; z=(re.findall(r'\b(\d{5})(?:-\d{4})?\b',r.get('z') or '') or [''])[-1]
        k=norm(r['c']); 
        if len(p)==10: O[city][k][0][p]+=int(r.get('n') or 1)
        if z: O[city][k][1][z]+=int(r.get('n') or 1)
def sq(d,i,c,p,z,date): return q(d,i,f'{c} as c, {p} as p, {z} as z, count(*) as n',f'{date}>{D} and {c} is not null group by {c}, {p}, {z}',order='c')
def gq(d,i,c,p,z,date):
    out=[];off=0
    while True:
        u=f'https://{d}/resource/{i}.csv?'+urllib.parse.urlencode({'$select':f'{c} as c, {p} as p, {z} as z, count(*) as n','$where':f'{date}>{D} and {c} is not null','$group':f'{c}, {p}, {z}','$order':c,'$limit':50000,'$offset':off})
        r=list(csv.DictReader(io.StringIO(urllib.request.urlopen(u,timeout=200).read().decode('utf-8','replace')))); out+=r; off+=50000
        if len(r)<50000: return out
add('Austin',gq('data.austintexas.gov','3syk-w9eu','contractor_company_name','contractor_phone','contractor_zip','issue_date'))
add('Orlando',gq('data.cityoforlando.net','ryhf-m453','contractor_name','contractor_phone_number','contractor_address','issue_permit_date'))
add('San Diego County',gq('internal-sandiegocounty.data.socrata.com','red2-qccu','contractor_name','contractor_phone','contractor_address','issued_date'))
add('Mesa',gq('citydata.mesaaz.gov','dzpk-hxfb','contractor_name','contractor_phone','contractor_zip','issued_date'))
json.dump({c:{k:[dict(v[0]),dict(v[1])] for k,v in x.items()} for c,x in O.items()},open('phones.json','w')); print({c:len(x) for c,x in O.items()})
