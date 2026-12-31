"""1. Pull every US listing that looks like a home builder from Overture Maps places into a local database."""
import os
WORK = os.path.join(os.environ['BUILDER_STUDY_DIR'], '')  # the private work folder; it names businesses, so it never goes in the repo
import duckdb,time,re,urllib.request
c=duckdb.connect(os.path.join(WORK, 'frame/ov.db'))
for e in ['httpfs','spatial']:
    try: c.execute(f'install {e}; load {e}')
    except Exception as x: print(e,str(x)[:200])
c.execute("set s3_region='us-west-2'; set threads=8; set http_retries=8; set memory_limit='5GB'")
t=time.time()
base='https://overturemaps-us-west-2.s3.amazonaws.com/release/2026-12-16.0/theme=places/type=place/'
fs=[base+k.split('/')[-1] for k in re.findall('<Key>([^<]*parquet)',urllib.request.urlopen('https://overturemaps-us-west-2.s3.amazonaws.com/?list-type=2&prefix=release/2026-12-16.0/theme=places/type=place/').read().decode())]
print(len(fs),flush=True)
c.execute(f"""create or replace table b as select id,names.primary as name,taxonomy.primary as cat,taxonomy.alternates as alt,basic_category as bc,websites,socials,phones,addresses[1].locality as town,addresses[1].region as st,brand.names.primary as brand,confidence,operating_status as os,bbox.xmin as x,bbox.ymin as y from read_parquet({fs!r})
where addresses[1].country='US' and (taxonomy.primary ilike '%home_build%' or taxonomy.primary ilike '%home_develop%' or taxonomy.primary ilike '%builder%' or taxonomy.primary ilike '%building_contractor%' or basic_category ilike '%home_build%' or names.primary ilike '%custom home%' or names.primary ilike '%custom build%' or names.primary ilike '%home builder%' or names.primary ilike '%homebuilder%' or names.primary ilike '%fine homes%' or names.primary ilike '%luxury homes%')""")
print(round(time.time()-t),'s',c.execute("select count(*),count(websites) from b").fetchall())
print(c.execute("select cat,bc,count(*),count(websites) from b group by 1,2 order by 3 desc limit 30").fetchall())
