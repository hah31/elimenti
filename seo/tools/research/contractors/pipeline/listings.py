"""Step 1. Every US contractor listing with a website in Overture Maps (release 2026-12-16.0), into a local DuckDB file, ov.db."""
import duckdb,time,re,urllib.request
c=duckdb.connect('ov.db')
for e in ['httpfs','spatial']: c.execute(f'load {e}')
c.execute("set s3_region='us-west-2'; set threads=8; set http_retries=8; set memory_limit='4GB'")
t=time.time()
fs=['https://overturemaps-us-west-2.s3.amazonaws.com/'+k for k in re.findall('<Key>([^<]*parquet)',urllib.request.urlopen('https://overturemaps-us-west-2.s3.amazonaws.com/?list-type=2&prefix=release/2026-12-16.0/theme=places/type=place/').read().decode())]
C="'contractor','building_or_construction_service','hvac_service','roofing','plumbing','electrician','painting','carpenter','masonry_concrete','flooring_contractor','excavation_service','paving_contractor','bathroom_remodeling','kitchen_remodeling','insulation_installation','altering_and_remodeling_contractor','masonry_contractor','drywall_service','demolition_service','road_contractor','building_contractor','waterproofing','siding','construction_management','ceiling_and_roofing_repair_and_service','stone_and_masonry'"
c.execute(f"""create or replace table p as select id,names.primary as name,taxonomy.primary as cat,taxonomy.alternates as alt,websites,phones,addresses[1].locality as town,addresses[1].region as st,addresses[1].postcode as zip,brand.names.primary as brand,confidence,operating_status as os,bbox.xmin as x,bbox.ymin as y from read_parquet({fs!r}) where addresses[1].country='US' and taxonomy.primary in ({C}) and len(websites)>0""")
print(round(time.time()-t),'s',c.execute('select count(*) from p').fetchall())
print(c.execute('select cat,count(*) from p group by 1 order by 2 desc').fetchall())
