"""Step 2. One row per web address: chains, directories, closed firms and addresses shared by more than three listings come out. Writes frame.json. 80,000 were then drawn at random."""
import duckdb,re,random,json,collections,urllib.parse
from crawl1 import dom
c=duckdb.connect('ov.db',read_only=True)
BAD=re.compile(r'facebook|instagram|yelp|google|linktr|angi\.|houzz|homeadvisor|thumbtack|bbb\.org|yellowpages|linkedin|twitter|youtube|wixsite|square\.site|godaddysites|weebly|business\.site|nextdoor|porch\.com|manta\.|tiktok|^x\.com$|sites\.google|mapquest|buildzoom|networx|craigslist|amazon|ebay|homedepot|lowes|wordpress\.com|blogspot|\.gov$|\.edu$|\.mil$')
D=collections.defaultdict(list)
for r in c.execute("select id,name,cat,websites[1],phones,town,st,zip,brand,os from p").fetchall():
    d=dom(r[3])
    if d and not BAD.search(d): D[d].append(r)
F={d:v for d,v in D.items() if len(v)<=3 and not any(x[8] for x in v) and not all(x[9]=='permanently_closed' for x in v)}
json.dump({d:[[x[1],x[2],x[5],x[6],(x[4] or [None])[0]] for x in v] for d,v in F.items()},open('frame.json','w'))
print(len(F)); print(collections.Counter(v[0][2] for v in F.values()).most_common(30))
