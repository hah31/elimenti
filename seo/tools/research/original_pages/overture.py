import duckdb,time,sys
c=duckdb.connect('ov.db')
for e in ['httpfs','spatial']:
    try: c.execute(f'install {e}; load {e}')
    except Exception as x: print(e,x)
c.execute("set s3_region='us-west-2'; set threads=8; set http_retries=8; set memory_limit='5GB'")
import json
t=time.time()
base='https://overturemaps-us-west-2.s3.amazonaws.com/release/2026-12-16.0/theme=places/type=place/'
import urllib.request,re
fs=[base+k.split('/')[-1] for k in re.findall('<Key>([^<]*parquet)',urllib.request.urlopen('https://overturemaps-us-west-2.s3.amazonaws.com/?list-type=2&prefix=release/2026-12-16.0/theme=places/type=place/').read().decode())]
print(len(fs),c.execute(f"describe select * from read_parquet('{fs[0]}')").fetchall())
c.execute(f"""create or replace table p as select id,names.primary as name,taxonomy.primary as cat, basic_category as bc,websites,phones,addresses[1].locality as town,addresses[1].region as st,brand.names.primary as brand,confidence,bbox.xmin as x,bbox.ymin as y from read_parquet({fs!r})
where addresses[1].country='US' and websites is not null and ((taxonomy.primary ilike '%medical_spa%' or taxonomy.primary ilike '%med_spa%' or taxonomy.primary ilike '%medspa%' or taxonomy.primary ilike '%interior_design%') or (bbox.xmin between -88.27 and -87.91 and bbox.ymin between 41.68 and 41.99))""")
print(time.time()-t); print(c.execute("select cat,count(*) from p group by 1 order by 2 desc limit 15").fetchall())
