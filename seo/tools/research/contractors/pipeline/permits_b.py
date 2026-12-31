"""Building permits, part two."""
import json,urllib.request,urllib.parse,csv,io,sys,collections,datetime,concurrent.futures as cf
from pull import q
def nyc():
    R=q('data.cityofnewyork.us','rbx6-tga4',"applicant_business_name as c, house_no || ' ' || street_name || ', ' || borough as a, issued_date as d, estimated_job_costs as v, work_type as t, filing_reason as k","issued_date>'2019-01-01T00:00:00' and applicant_business_name is not null and filing_reason='Initial Permit'")
    return 'New York',R
def dallas():
    R=q('www.dallasopendata.com','e7gq-4sah','contractor as c, street_address as a, issued_date as d, value as v, permit_type as t, land_use as k','contractor is not null')
    for r in R:
        try: r['d']=datetime.datetime.strptime(r['d'],'%m/%d/%y').date().isoformat()
        except Exception: r['d']=''
        r['c']=r['c'].split('/')[0].split('(')[0].strip()
    return 'Dallas',[r for r in R if r['d']>='2019']
def philly():
    R=[]
    for y in range(2019,2027):
        u='https://phl.carto.com/api/v2/sql?format=csv&q='+urllib.parse.quote(f"select contractorname as c, address as a, permitissuedate as d, permitdescription as t, commercialorresidential as k from permits where permitissuedate>='{y}-01-01' and permitissuedate<'{y+1}-01-01' and contractorname is not null")
        R+=list(csv.DictReader(io.StringIO(urllib.request.urlopen(u,timeout=240).read().decode())))
    return 'Philadelphia',R
def nola():
    return 'New Orleans',q('data.nola.gov','72f9-bi28','contractorcompanyname as c, originaladdress1 as a, issuedate as d, estprojectcost as v, permittypedesc as t, permitclassmapped as k',"issuedate>'2019-01-01T00:00:00' and contractorcompanyname is not null")
def sea():
    R=json.load(open('pp_Seattle.json'))
    for i in ('c87v-5hwh','c4tj-daue'): R+=q('data.seattle.gov',i,'contractorcompanyname as c, originaladdress1 as a, issueddate as d, estprojectcost as v, permittypemapped as t, permitclassmapped as k',"issueddate>'2019-01-01' and contractorcompanyname is not null")
    return 'Seattle',R
def hon():
    R=q('data.honolulu.gov','4vab-c87q','contractor as c, address as a, issuedate as d, acceptedvalue as v, commercialresidential as k',"issuedate>'2019-01-01T00:00:00' and contractor is not null and contractor!='NONE'")
    for r in R: r['c']=r['c'].split('\n')[0].strip()
    return 'Honolulu',R
def sf():
    C=q('data.sfgov.org','3pee-9qhc','permit_number as p, firm_name as c, role as r',"from_date>'2018-06-01T00:00:00' and role='contractor' and firm_name is not null")
    P=q('data.sfgov.org','i98e-djp9',"permit_number as p, street_number || ' ' || street_name || ' ' || street_suffix as a, issued_date as d, estimated_cost as v, permit_type_definition as t, proposed_use as k","issued_date>'2019-01-01T00:00:00'")
    X={x['p']:x for x in P}; return 'San Francisco',[dict(c=c['c'],a=X[c['p']]['a'],d=X[c['p']]['d'],v=X[c['p']]['v'],t=X[c['p']]['t'],k=X[c['p']]['k']) for c in C if c['p'] in X]
def go(f):
    try:
        n,R=f(); json.dump(R,open(f'pp_{n.replace(" ","_")}.json','w')); return n,len(R),R[:1]
    except Exception as e: return f.__name__,'ERR',str(e)[:200]
if __name__=='__main__':
    with cf.ThreadPoolExecutor(4) as ex:
        for r in ex.map(go,[nyc,dallas,philly,nola,sea,hon,sf]): print(r,flush=True)
