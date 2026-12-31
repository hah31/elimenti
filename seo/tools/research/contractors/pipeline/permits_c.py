"""Building permits, part three."""
import json,urllib.request,urllib.parse,concurrent.futures as cf,datetime,time
def g(u):
    for a in range(5):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=90))
        except Exception as e: time.sleep(2+3*a); err=e
    return {'err':str(err)}
A={'Miami-Dade':('services.arcgis.com/8Pc9XBTAsYuxx9Ny/arcgis/rest/services/miamidade_permit_data/FeatureServer/0','ContractorName','PropertyAddress','PermitIssuedDate','ObjectId',"PermitIssuedDate>='2019-01-01'"),
'Minneapolis':('services.arcgis.com/afSMGVsC7QlRK1kZ/arcgis/rest/services/CCS_Permits/FeatureServer/0','applicantName','Display','issueDate','OBJECTID',"issueDate>=DATE '2019-01-01'"),
'Raleigh':('services.arcgis.com/v400IkDOw1ad7Yad/arcgis/rest/services/Building_Permits/FeatureServer/0','contractorcompanyname','originaladdress1','issueddate','OBJECTID',"issueddate>=DATE '2019-01-01'"),
'Nashville':('services2.arcgis.com/HdTo6HJqh92wn4D8/arcgis/rest/services/Building_Permits_Issued_2/FeatureServer/0','Contact','Address','Date_Issued','ObjectId',"1=1"),
'Denver com':('services1.arcgis.com/zdB7qR0BtYrg0Xpl/arcgis/rest/services/ODC_DEV_COMMERCIALCONSTPERMIT_P/FeatureServer/317','CONTRACTOR_NAME','ADDRESS','DATE_ISSUED','OBJECTID',"DATE_ISSUED>=DATE '2019-01-01'"),
'Denver res':('services1.arcgis.com/zdB7qR0BtYrg0Xpl/arcgis/rest/services/ODC_DEV_RESIDENTIALCONSTPERMIT_P/FeatureServer/316','CONTRACTOR_NAME','ADDRESS','DATE_ISSUED','OBJECTID',"DATE_ISSUED>=DATE '2019-01-01'"),
'Detroit':('services2.arcgis.com/qvkbeam7Wirps6zC/arcgis/rest/services/bseed_trades_permits/FeatureServer/0','contact_business_name','address','issued_date','ObjectId',"1=1")}
def iso(x):
    if isinstance(x,(int,float)): return datetime.datetime.fromtimestamp(x/1000,datetime.timezone.utc).date().isoformat()
    return str(x or '')[:10]
def run(k):
    L,n,a,d,o,w=A[k]; b='https://'+L+'/query?'; c=g(b+urllib.parse.urlencode(dict(where=w,returnCountOnly='true',f='json'))).get('count',0); R=[]
    def page(off): return g(b+urllib.parse.urlencode(dict(where=w,outFields=f'{n},{a},{d}',orderByFields=o,resultOffset=off,resultRecordCount=2000,returnGeometry='false',f='json'))).get('features',[])
    with cf.ThreadPoolExecutor(6) as ex:
        for F in ex.map(page,range(0,c+2000,2000)): R+=[dict(c=f['attributes'][n],a=f['attributes'][a],d=iso(f['attributes'][d])) for f in F if f['attributes'][n] and f['attributes'][a]]
    return k,c,R
O={}
for k in A:
    k,c,R=run(k); nm=k.split(' ')[0] if k.startswith('Denver') else k; O.setdefault(nm,[]).extend(R); print(k,c,len(R),R[:1],flush=True)
for k,R in O.items(): json.dump(R,open(f'pp_{k}.json','w'))
