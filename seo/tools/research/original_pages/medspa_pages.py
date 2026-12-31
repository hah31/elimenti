import json,re,statistics as s,collections,sys
R=[json.loads(l) for l in open('medspa.jsonl')]
MED=re.compile(r'botox|dysport|injectab|filler|med ?spa|medical spa|medi-?spa|aesthetic|laser|coolsculpt',re.I)
SKIPSM=re.compile(r'post(s|-sitemap)?[-_]?|tag|categor|author|product|blog|portfolio|elementor|event|team-?cat|testimonial|news|attachment|popup|template',re.I)
SKIP=re.compile(r'/(blog|blogs|post|posts|news|tag|category|author|product|products|shop|store|collections|cart|checkout|my-account|event|events|testimonials?/.|elementor|wp-content|feed|book-online/.|service-page/.|\d{4}/\d{2})(/|$)|\.(jpe?g|png|pdf|webp|xml)$|privacy|terms|thank|accessib|sitemap|agents\.md|/m/|/(es|fr|ru|zh|pt|vi|ko|ar)(/|$)|/p/.|/(gallery|before-and-after|before-after|before-and-after-gallery|photo-gallery|patient-gallery|gallery-item|case-studies|cases?|results|patients?)/.|copy-of|/blank|/ols/|cookie|disclaimer|hipaa',re.I)
T=re.compile(r'botox|dysport|xeomin|daxx|jeuveau|toxin|inject|filler|juv[eé]derm|restylane|sculptra|radiesse|kybella|laser|ipl|bbl|photofacial|microneedl|morpheus|rf-|radiofreq|facial|hydraf|diamond-?glow|peel|dermaplan|microderm|coolsculpt|emsculpt|body|contour|sculpt|hair-(rem|rest|loss)|tattoo|prp|prf|exosome|iv-|iv$|drip|weight|semaglut|tirzep|glp|hormon|bhrt|testost|thread|lift|tight|skin|vein|cellulite|lash|brow|wax|massage|lip|acne|melasma|rosacea|scar|vitamin|peptide|wellness|pellet|ultherapy|sofwave|thermage|vaginal|sexual|treatment|service',re.I)
out=[]
for r in R:
    if r.get('err') or r.get('status')!=200: continue
    t=r['title']+' '+r['text']
    if re.search(r'one moment, please|just a moment|suspended|parked|for sale|slot|judi|casino|hiburan|under construction|coming soon',t[:600],re.I) and len(r['links'])<8: r['x']='blocked';continue
    if re.search(r'hiburan|slot gacor|judi',t,re.I): r['x']='spam';continue
    if len(t)<200 or not MED.search(t): r['x']='not a med spa page';continue
    if len(re.findall(r'med ?spa|medical spa|medi-?spa|botox|filler|injectab|dysport',t,re.I))<1: r['x']='no med spa words';continue
    sm=r.get('sitemap') or []
    pages=sorted({u.split('?')[0].rstrip('/') for u,src in sm if not SKIPSM.search(src.rsplit('/',1)[-1]) and not SKIP.search(re.sub(r'https?://[^/]+','',u)) and len(re.split('[-_]',u.split('?')[0].rstrip('/').rsplit('/',1)[-1]))<8})
    r['pages']=pages; r['treat']=[u for u in pages if T.search(u.split('//',1)[-1].split('/',1)[1] if '/' in u.split('//',1)[-1] else '')]
    out.append(r)
print(collections.Counter(r.get('x','used' if 'pages' in r else r.get('err','?')) for r in R)); W=[r for r in out if len(r['pages'])>=1]; print('usable',len(out),'with pages',len(W))
q=lambda v:(s.quantiles(v,n=4),s.mean(v),max(v))
print('pages',q([len(r['pages']) for r in W])); print('treat',q([len(r['treat']) for r in W]))
if len(sys.argv)>1:
    import random; random.seed(4)
    for r in random.sample(W,14): print('\n##',r['d'],r['title'][:60],len(r['pages']),len(r['treat'])); print('  NOT treat:',[re.sub(r'https?://[^/]+','',u) for u in r['pages'] if u not in r['treat']][:24]); print('  treat:',[re.sub(r'https?://[^/]+','',u) for u in r['treat']][:16])

BK=['joinblvd.com','blvd.co','boulevard.io','vagaro.com','zenoti.com','mindbodyonline.com','mindbody.io','healcode.com','squareup.com','square.site','book.squareup.com','glossgenius.com','aestheticrecord.com','mangomint.com','janeapp.com','acuityscheduling.com','as.me','booksy.com','fresha.com','calendly.com','patientnow.com','joinmoxie.com','withmoxie.com','repeatmd.com','phorest.com','meevo.com','symplast.com','nextech.com','schedulicity.com','myaestheticspro.com','aestheticspro.com','setmore.com','simplybook.me','zocdoc.com','noona.app','tebra.com','leadconnectorhq.com']
from urllib.parse import urlparse
BK=[x for x in BK if x not in('repeatmd.com','leadconnectorhq.com')]
c=collections.Counter();n=0
for r in W:
    hs={urlparse(l).netloc.lower() for l in r['links']}; h=[k for k in BK if any(x==k or x.endswith('.'+k) for x in hs)]
    n+=bool(h); c.update(h)
print('booking tool link on homepage',n,len(W),c.most_common(12))
print('10 or fewer',sum(len(r['pages'])<=10 for r in W),'11-25',sum(11<=len(r['pages'])<=25 for r in W),'26-50',sum(26<=len(r['pages'])<=50 for r in W),'51+',sum(len(r['pages'])>50 for r in W))
json.dump([{k:r[k] for k in('d','pages','treat')} for r in W],open('spa_used.json','w'))
