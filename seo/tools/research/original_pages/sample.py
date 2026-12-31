import duckdb,re,json,random,collections
from urllib.parse import urlparse
c=duckdb.connect('ov.db',read_only=True)
SOC=re.compile(r'(facebook|instagram|yelp|linktr|google|vagaro|booksy|square\.site|squareup|glossgenius|fresha|styleseat|linkedin|twitter|x\.com|tiktok|youtube|wixsite|weebly|business\.site|mapquest|houzz|zocdoc|healthgrades|webmd|schedulicity|mindbody|bit\.ly|godaddysites|amazon|apple\.com|\.gov|\.edu|\.mil|k12|\.org)',re.I)
def dom(u):
    try: h=urlparse(u if '//' in u else 'http://'+u).netloc.lower().split(':')[0]
    except: return ''
    return h[4:] if h.startswith('www.') else h
def frame(rows,maxshare):
    cnt=collections.Counter(); first={}; excl=collections.Counter()
    for (i,n,w,b,cf,town,st,cat) in rows:
        d=dom(w[0]) if w else ''
        if not d: excl['no address']+=1; continue
        if SOC.search(d): excl['social, booking or public site']+=1; continue
        cnt[d]+=1
        if b: excl['brand']+=1; cnt[d]+=99; continue
        first.setdefault(d,(i,n,w[0],town,st,cat))
    out={d:v for d,v in first.items() if cnt[d]<=maxshare}
    excl['shared by more than %d listings'%maxshare]=sum(cnt[d]>maxshare for d in first)
    return out,excl
sel="select id,name,websites,brand,confidence,town,st,cat from p where confidence>=0.7 and "
random.seed(20261230)
for k,q,n,ms in [('medspa',"cat='medical_spa'",420,3),('designer',"cat='interior_design'",170,2),('dupage',"st in ('IL','US-IL') and x between -88.263 and -87.914 and y between 41.685 and 41.994 and coalesce(cat,'') not in ('medical_spa')",1500,1)]:
    f,e=frame(c.execute(sel+q+' order by id').fetchall(),ms)
    ks=sorted(f); s=random.sample(ks,min(n,len(ks)))
    json.dump([dict(d=d,name=f[d][1],url=f[d][2],town=f[d][3],st=f[d][4],cat=f[d][5]) for d in s],open(k+'.sample.json','w'))
    json.dump(dict(frame=len(f),drawn=len(s),excluded=dict(e)),open(k+'.frame.json','w')); print(k,len(f),len(s),dict(e))
