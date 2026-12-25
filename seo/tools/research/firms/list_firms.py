import re,json,html,subprocess,time
C="""new-york/new-york-city california/los-angeles illinois/chicago texas/houston arizona/phoenix pennsylvania/philadelphia texas/san-antonio california/san-diego texas/dallas florida/jacksonville texas/austin california/san-jose texas/fort-worth ohio/columbus north-carolina/charlotte indiana/indianapolis california/san-francisco washington/seattle colorado/denver oklahoma/oklahoma-city tennessee/nashville district-of-columbia/washington texas/el-paso nevada/las-vegas massachusetts/boston michigan/detroit oregon/portland kentucky/louisville tennessee/memphis maryland/baltimore wisconsin/milwaukee new-mexico/albuquerque arizona/tucson california/sacramento missouri/kansas-city georgia/atlanta north-carolina/raleigh colorado/colorado-springs nebraska/omaha florida/miami virginia/virginia-beach minnesota/minneapolis oklahoma/tulsa florida/tampa louisiana/new-orleans ohio/cleveland ohio/cincinnati missouri/st-louis pennsylvania/pittsburgh utah/salt-lake-city florida/orlando""".split()
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36'
bad=re.compile(r'expertise|google|facebook|twitter|linkedin|yelp|instagram|youtube|trustedform|mktplatforms|amazonaws|cloudfront|pinterest|gstatic|schema\.org|bbb\.org|clutch\.co|goo\.gl|bing|apple|mapquest|tiktok|x\.com|w3\.org|quinstreet')
out={}
for c in C:
    s=subprocess.run(['curl','-sL','--compressed','-m','40','-A',UA,'-w','~~%{http_code}','https://www.expertise.com/business/web-design/'+c],capture_output=True).stdout.decode('utf8','ignore')
    u={html.unescape(x).split('?')[0].rstrip('/') for x in re.findall(r'href="(https?://[^"]+)"',s)}
    u={x for x in u if not bad.search(x.split('/')[2])}
    out[c]=sorted(u); print(c,s[-3:],len(u),flush=True); time.sleep(2)
json.dump(out,open('exp.json','w'),indent=0)
doms={re.sub(r'^www\.','',x.split('/')[2]) for v in out.values() for x in v}; print('unique',len(doms))
