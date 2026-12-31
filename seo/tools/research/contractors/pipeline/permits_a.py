"""Every permit since 2019 as (city, contractor, address, date, value, type) from open data portals."""
import urllib.request,urllib.parse,json,csv,io,sys,time,concurrent.futures as cf,os
def q(d,i,sel,where,limit=50000,order=':id'):
    out=[];off=0
    while True:
        u=f'https://{d}/resource/{i}.csv?'+urllib.parse.urlencode({'$select':sel,'$where':where,'$limit':limit,'$offset':off,'$order':order})
        for a in range(4):
            try:
                b=urllib.request.urlopen(u,timeout=180).read().decode('utf-8','replace'); break
            except Exception as e:
                err=e; time.sleep(3+4*a)
        else: print('fail',d,i,off,err); break
        r=list(csv.DictReader(io.StringIO(b))); out+=r
        if len(r)<limit: break
        off+=limit
    return out
D="'2019-01-01T00:00:00'"
J={
 'Seattle':[('data.seattle.gov','76t5-zqzr','contractorcompanyname as c, originaladdress1 as a, issueddate as d, estprojectcost as v, permittypedesc as t, permitclassmapped as k',f'issueddate>{D} and contractorcompanyname is not null')],
 'Austin':[('data.austintexas.gov','3syk-w9eu','contractor_company_name as c, original_address1 as a, issue_date as d, total_job_valuation as v, permit_type_desc as t, permit_class_mapped as k',f'issue_date>{D} and contractor_company_name is not null')],
 'Orlando':[('data.cityoforlando.net','ryhf-m453','contractor_name as c, permit_address as a, issue_permit_date as d, estimated_cost as v, application_type as t, plan_review_type as k',f'issue_permit_date>{D} and contractor_name is not null')],
 'Cincinnati':[('data.cincinnati-oh.gov','uhjb-xac9','companyname as c, originaladdress1 as a, issueddate as d, estprojectcostdec as v, permittypemapped as t, permitclass as k',f'issueddate>{D} and companyname is not null')],
 'Baton Rouge':[('data.brla.gov','7fq7-8j7r','contractorname as c, streetaddress as a, issueddate as d, projectvalue as v, permittype as t, designation as k',f'issueddate>{D} and contractorname is not null')],
 'New Orleans':[('data.nola.gov','72f9-bi28','contractorcompanyname as c, originaladdress1 as a, issueddate as d, estprojectcost as v, permittypedesc as t, permitclassmapped as k',f'issueddate>{D} and contractorcompanyname is not null')],
 'Mesa':[('citydata.mesaaz.gov','dzpk-hxfb','contractor_name as c, property_address as a, issued_date as d, total_valuation as v, type_of_work as t, permit_type as k',f'issued_date>{D} and contractor_name is not null')],
 'San Diego County':[('internal-sandiegocounty.data.socrata.com','red2-qccu','contractor_name as c, street_address as a, issued_date as d, valuation as v, record_category as t, record_type as k',f'issued_date>{D} and contractor_name is not null')],
 'Kansas City':[('data.kcmo.org','ntw8-aacc','contractorcompanyname as c, originaladdress1 as a, issueddate as d, estprojectcost as v, permittypedesc as t, permitclass as k',f'issueddate>{D} and contractorcompanyname is not null')],
}
for n in range(1,6):
    J.setdefault('Chicago',[]).append(('data.cityofchicago.org','ydr8-5enu',f"contact_{n}_name as c, contact_{n}_type as r, street_number || ' ' || street_direction || ' ' || street_name as a, issue_date as d, reported_cost as v, permit_type as t, work_type as k",f"issue_date>{D} and contact_{n}_type like '%CONTRACTOR%'"))
def run(city):
    R=[]
    for x in J[city]: R+=q(*x)
    json.dump(R,open(f'pp_{city.replace(" ","_")}.json','w')); return city,len(R)
if __name__=='__main__':
    want=sys.argv[1:] or list(J)
    with cf.ThreadPoolExecutor(5) as ex:
        for r in ex.map(run,want): print(r,flush=True)
