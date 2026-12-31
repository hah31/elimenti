"""8. Pages about one finished house: do they give a size, a year, an architect?"""
import os
WORK = os.path.join(os.environ['BUILDER_STUDY_DIR'], '')  # the private work folder; it names businesses, so it never goes in the repo
import json,random,sys,re,collections,statistics as st
from load import sites
FK=set(json.load(open(os.path.join(WORK, 'frame/final_keys.json'))))
SIZE=re.compile(r"\d[\d,]{2,6}\s*\+?\s*(?:total |heated |finished |living |conditioned |ac |a/c |h/c )?(?:sq|square|sf\b|s\.f|ft²|ft2|ft ?/ ?2)|(?:square (?:footage|feet|foot)|sq\.? ?f(?:t|eet)\.?|\bsize|living (?:area|space)|total area|heated|area|sf)\s*[:/\-–|]*\s*(?:approx\.? )?\d[\d,]{2,6}",re.I)
YEAR=re.compile(r"(?:complet(?:ed|ion)(?: date| year)?|built(?: in)?|finished(?: in)?|\byear(?: built| completed)?|constructed(?: in)?)\s*[:/\-–|in ]*\s*(?:[a-z]+\.? )?(?:19|20)\d\d\b",re.I)
ARCH=re.compile(r"\barchitects?\b|\bdesigned by\b|\bdesigner\s*[:/|]|\bdesign(?:ed)?(?: by)?\s*[:/|]\s*[A-Z]|interior design(?:er)?\s*[:/|]|home design by|plans? by",re.I)
NOTONE=re.compile(r"kitchen|bath|remodel|renovat|interior|exterior|living|bedroom|garage|before|commercial|outdoor|addition|basement|categor|/page|archive|floor-?plan|custom-home|builder|\badu\b|-adu|guest|pool|deck|porch|patio|barn|office|church|restaurant|retail|store|medical|school|hotel|apartment|townhome|clubhouse|gallery/?$|homes/?$|community|communities|fireplace|stair|laundry|closet|detail|award|video|_?ios|img_|dsc|\d{8}|plan|model|for-sale|available|lots?\b|faq|about|contact|process|new-homes?/?$|build",re.I)
LOR=re.compile(r"lorem ipsum|dolor sit amet|curabitur|vestibulum|this is placeholder text|consectetur adipi|double-click on the element",re.I)
N=[];lor=set();lorhome=set();nsite=0
for r in sites():
    if r['key'] not in FK: continue
    nsite+=1; lines=[set(l.strip().lower() for l in (p.get('text') or '').split('\n') if l.strip()) for p in r['pages']]; cnt=collections.Counter(x for s in lines for x in s); np=len(lines)
    for j,p in enumerate(r['pages']):
        t=p.get('text') or ''
        if LOR.search(t): lor.add(r['key']); 
        if j==0 and LOR.search(t): lorhome.add(r['key'])
        if p.get('k')!='project': continue
        path=re.sub(r'https?://[^/]+','',p['u']).rstrip('/'); tail=path.rsplit('/',1)[-1]
        if NOTONE.search(tail) or re.search(r'commercial|remodel|renovation|floor-?plan|plans|blog|services',path,re.I): continue
        body=' / '.join(l.strip() for l in t.split('\n') if l.strip() and cnt[l.strip().lower()]<max(3,np*0.6))
        w=len(re.findall(r"[A-Za-z][A-Za-z']+",body)); N.append((r['key'],path,bool(SIZE.search(body)),bool(YEAR.search(body)),bool(ARCH.search(body)),w,p.get('img') or 0,p.get('alt') or 0,body[:170]))
n=len(N); s=len({x[0] for x in N}); print('single-home pages',n,'from',s,'builders of',nsite)
P=lambda f:round(100*sum(f(x) for x in N)/n,1)
print('size',P(lambda x:x[2]),'year',P(lambda x:x[3]),'arch',P(lambda x:x[4]),'none',P(lambda x:not(x[2] or x[3] or x[4])),'all three',P(lambda x:x[2] and x[3] and x[4]))
print('words median',st.median(x[5] for x in N),'<10',P(lambda x:x[5]<10),'<25',P(lambda x:x[5]<25),'<50',P(lambda x:x[5]<50),'>=150',P(lambda x:x[5]>=150),'images median',st.median(x[6] for x in N))
# per builder (one page each) to avoid big portfolios weighing more
random.seed(8); by=collections.defaultdict(list); [by[x[0]].append(x) for x in N]; O=[random.choice(v) for v in by.values()]; m=len(O); print('one page per builder: none',round(100*sum(not(x[2] or x[3] or x[4]) for x in O)/m,1),'size',round(100*sum(x[2] for x in O)/m,1),'<25 words',round(100*sum(x[5]<25 for x in O)/m,1))
print('lorem ipsum anywhere',len(lor),round(100*len(lor)/nsite,1),'on homepage',len(lorhome))
json.dump({'pages':n,'builders':s,'size':P(lambda x:x[2]),'year':P(lambda x:x[3]),'arch':P(lambda x:x[4]),'none':P(lambda x:not(x[2] or x[3] or x[4])),'lt25':P(lambda x:x[5]<25),'lorem':len(lor),'lorem_home':len(lorhome)},open(os.path.join(WORK, 'frame/projects.json'),'w'))
random.seed(23)
for x in random.sample(N,40): print(('S' if x[2] else '-')+('Y' if x[3] else '-')+('A' if x[4] else '-'),x[5],'img',x[6],x[1][:44],'|',x[8][:140])
