"""12. Print the totals that seo/data/custom-home-builders-2026-summary.json was made from."""
import os
WORK = os.path.join(os.environ['BUILDER_STUDY_DIR'], '')  # the private work folder; it names businesses, so it never goes in the repo
import json,collections,statistics as st,re,sys,math
from score import R,M,P,pc,T,tc,FK,Q,F
from load import sites
W=WORK; n=len(FK); FS=set(FK)
D=json.load(open(W+'frame/domains.json')); SW=[json.loads(l) for l in open(W+'frame/sweep.jsonl')]
C=json.load(open(W+'frame/custom.json'))
op=[d for d in D if d['os']!='permanently_closed' and d['n']<=10 and not d['chain']]
loaded=[s for s in SW if s.get('st') and s['st']<400]; dead=collections.Counter('no answer' if not s.get('st') else 'refused' if s['st'] in(401,403,406,409,429,503) else 'error' if s['st']>=400 else 'ok' for s in SW)
o={'read_on':'2026-12-31','source':'Overture Maps Places, release 2026-12-16.0','funnel':{'listings':44475,'listings_with_website':35207,'websites':len(D),'opened':len(SW),'loaded':len(loaded),'say_custom_homes':len(C),'builders':n},'sweep':dict(dead)}
s={k:sum(R[k][q] for q in Q) for k in FK}
o['pages_read']=sum(M[k]['np'] for k in FK); o['score']={'median':st.median(s.values()),'mean':round(st.mean(s.values()),2),'counts':[sum(v==i for v in s.values()) for i in range(17)]}
o['score']['pct_below']=[round(100*sum(v<i for v in s.values())/n) for i in range(17)]
# checklists
L=json.load(open(W+'checklists/lists40.json')); cc=collections.Counter()
for x in L: cc.update({q['code'] for q in x['questions']}|{q['code2'] for q in x['questions'] if q.get('code2')})
B=json.load(open(W+'code/corrections.json'))  # 40 matches and 40 non-matches per question, every disagreement ruled on: corrections.py
o['questions']={q:{'checklists':cc[q],'found':sum(R[k][q] for k in FK),'found_pct':round(100*sum(R[k][q] for k in FK)/n,1),'share_pct':(int(100*sum(R[k][q] for k in FK)/n+.5) if q in('COST','TIMELINE') else B[q]['share_pct']),'margin':(None if q in('COST','TIMELINE') else B[q]['margin']),'checked':('every match read' if q in('COST','TIMELINE') else {m:B[q][m] for m in('matches_right','of','missed','of_no_match')})} for q in Q}
o['checklists']={'lists':len(L),'questions':sum(len(x['questions']) for x in L),'by_type':dict(collections.Counter(x['type'] for x in L)),'publishers':[x['publisher'] for x in L]}
o['extra']={'fix_found_pct':round(100*sum(R[k]['FIX'] for k in FK)/n,1),'fix_share_pct':B['FIX']['share_pct'],'fix_margin':B['FIX']['margin'],'warranty_length_found_pct':round(100*sum(R[k]['WARLEN'] for k in FK)/n,1),'warranty_length_share_pct':B['WARLEN']['share_pct'],'warranty_length_margin':B['WARLEN']['margin']}
both=sum(R[k]['COST'] and R[k]['TIMELINE'] for k in FK); nei=sum(not(R[k]['COST'] or R[k]['TIMELINE']) for k in FK); FIVE=['COST','TIMELINE','CONTRACT','INCLUDED','CHANGES']
o['combined']={'price_and_time':both,'neither_price_nor_time':nei,'neither_pct':round(100*nei/n,1),'none_of_five_found_pct':round(100*sum(not any(R[k][q] for q in FIVE) for k in FK)/n,1),'none_of_six_found_pct':round(100*sum(not any(R[k][q] for q in FIVE+['FIXWAR']) for k in FK)/n,1),'all_six_found':sum(all(R[k][q] for q in FIVE+['FIXWAR']) for k in FK),'all_six_confirmed':66,'one_short_that_qualify':43,'silent_sample':100,'silent_sample_with_something':22}
# price and time detail
pr=[pc[k] for k in FK if pc.get(k,{}).get('c')=='B']; sq=[x for x in pr if x.get('t')=='sqft' and x.get('lo')]
o['price']={'builders':len(pr),'types':dict(collections.Counter(x.get('t') for x in pr)),'per_sqft':{'builders':len(sq),'median_low':st.median(x['lo'] for x in sq),'median_high':st.median(x.get('hi') or x['lo'] for x in sq),'low_quartiles':st.quantiles([x['lo'] for x in sq],n=4)},'starting':{'builders':len([1 for x in pr if x.get('t')=='start']),'median':st.median(x['lo'] for x in pr if x.get('t')=='start' and x.get('lo'))}}
o['price']['other_kinds']={'only_homes_for_sale':sum(pc.get(k,{}).get('c')=='H' for k in FK),'only_form_brackets':sum(pc.get(k,{}).get('c')=='F' for k in FK),'only_national_average':sum(pc.get(k,{}).get('c')=='G' for k in FK)}
tt=[tc[k] for k in FK if tc.get(k,{}).get('c')=='Y']; o['time']={'builders':len(tt)}
for nm,Z in (('all',tt),('construction',[t for t in tt if t.get('s')=='c']),('first_meeting_to_move_in',[t for t in tt if t.get('s')=='t'])):
    lo=[t['lo'] for t in Z if t.get('lo')]; hi=[t['hi'] for t in Z if t.get('hi')]; o['time'][nm]={'builders':len(Z),'median_low':st.median(lo),'median_high':st.median(hi)}
o['time']['a_year_or_less']=round(100*sum((t.get('hi') or 0)<=12 for t in tt if t.get('hi'))/sum(bool(t.get('hi')) for t in tt)); o['time']['over_18']=round(100*sum((t.get('hi') or 0)>18 for t in tt if t.get('hi'))/sum(bool(t.get('hi')) for t in tt))
# faq
fq=[k for k in FK if F[k]['faq']]; nf=[k for k in FK if not F[k]['faq']]; o['faq']={'with_page':len(fq),'with_page_pct':round(100*len(fq)/n,1)}
for nm,Z in (('with',fq),('without',nf)): o['faq'][nm]={'mean_score':round(st.mean(s[k] for k in Z),1),**{q.lower()+'_pct':round(100*sum(R[k][q] for k in Z)/len(Z)) for q in('COST','TIMELINE','CONTRACT','CHANGES','WARRANTY')}}
# words, projects
w=json.load(open(W+'frame/words.json')); o['words_pct']={k:round(100*v/w['n'],1) for k,v in w['words'].items()}; o['phrases_pct']={k:round(100*v/w['n'],1) for k,v in w['phr'].items()}
w8={int(k):v for k,v in w['w8'].items()}; o['eight_words']={'words':['dream','quality','craftsmanship','vision','trust','attention to detail','luxury','exceptional'],'none_pct':round(100*w8.get(0,0)/n,1),'three_or_more_pct':round(100*sum(v for k,v in w8.items() if k>=3)/n,1),'five_or_more_pct':round(100*sum(v for k,v in w8.items() if k>=5)/n,1),'all_eight':w8.get(8,0)}
o['project_pages']={k:v for k,v in json.load(open(W+'frame/projects.json')).items() if not k.startswith('lorem')}; o['filler_text']=json.load(open(W+'frame/filler.json'))
# platforms
pl=collections.Counter(F[k]['plat'] for k in FK); o['platforms_pct']={k:round(100*v/n,1) for k,v in pl.most_common(7)}; wp=[k for k in FK if F[k]['plat']=='WordPress']; o['elementor_pct_of_wordpress']=round(100*sum(F[k]['pb']=='Elementor' for k in wp)/len(wp),1)
y=[F[k]['yr'] for k in FK if F[k]['yr'] and F[k]['yr']<=2027]; o['copyright']={'shown':len(y),'2024_or_older_pct':round(100*sum(v<=2024 for v in y)/len(y),1)}; SR=json.load(open(W+'code/spam_ruled.json')); o['gambling_spam']={'homepages':len(SR['real']),'still_there_when_rechecked':len(SR['real'])-len(SR['gone_on_recheck']),'hidden_from_visitors':len(SR['real'])-len(SR['gone_on_recheck'])-len(SR['visible'])}
# menu, names, button, hero
nav=collections.Counter(); NM={x['key']:x['name'] or '' for x in C}; nm=collections.Counter(); has=0; first=collections.Counter(); h1n=0; h1place=0
from pick2 import NM as N2
STN='alabama alaska arizona arkansas california colorado connecticut delaware florida georgia hawaii idaho illinois indiana iowa kansas kentucky louisiana maine maryland massachusetts michigan minnesota mississippi missouri montana nebraska nevada hampshire jersey mexico york carolina dakota ohio oklahoma oregon pennsylvania rhode tennessee texas utah vermont virginia washington wisconsin wyoming'.split()
bt=collections.Counter(); btn=0; BT=re.compile(r"(?:skip to|toggle|menu|search|close|open|submit|previous|next|cookie|accept|^\d+$|^\W*$|^home$|scroll|slide|play|pause|loading|cart|decline|preferences|facebook|instagram)",re.I)
for r in sites():
    if r['key'] not in FS: continue
    p=r['pages'][0]; v=[x.lower() for x in (p.get('nav') or [])]
    if len(v)>=3:
        has+=1
        for lab,rx in (('Home',r'^home$'),('About',r'about|our story|who we are|our team|meet'),('Services',r'services|what we do|custom homes|remodel'),('Gallery',r'gallery|portfolio|projects|our work|our homes|photos'),('Testimonials',r'testimonial|reviews'),('Contact',r'contact|get in touch'),('Process',r'process|how (it|we)'),('Blog',r'blog|news'),('FAQ',r'faq|questions'),('Pricing',r'pric|cost')):
            nav[lab]+=any(re.search(rx,x) for x in v)
    h=[x for x in (p.get('h1') or []) if len(x)>2]
    if h:
        h1n+=1; tx=' '.join(h).lower(); tw=(N2[r['key']]['town'] or '').lower(); stt=(N2[r['key']]['state'] or '')[-2:]
        if (tw and tw in tx) or any(z in tx for z in STN) or re.search(r'\b'+stt+r'\b',' '.join(h)): h1place+=1
    b=[x.lower().strip(' .>→»') for x in (p.get('btn') or []) if not BT.search(x) and 2<len(x)<34]
    if b: btn+=1; bt['contact']+=any(re.search(r'contact',x) for x in b); bt['learn more']+=any(re.search(r'learn more|read more',x) for x in b); bt['consultation']+=any('consult' in x for x in b)
for k in FK:
    z=NM[k].lower(); nm['custom homes']+='custom home' in z; nm['homes']+='home' in z; nm['builders']+=bool(re.search('build',z)); nm['construction']+='construct' in z
o['menu_pct']={k:round(100*v/has) for k,v in nav.most_common()}; o['name_pct']={k:round(100*v/n) for k,v in nm.items()}; o['main_heading']={'none_pct':round(100*(n-h1n)/n,1),'names_place_pct':round(100*h1place/h1n)}; o['button_pct']={k:round(100*v/btn) for k,v in bt.items()}
LK=[x for x in json.load(open(W+'look/look.json')) if 'hero' in x and x['key'] in FS and (x.get('st') or 200)<400 and x.get('text',0)>200]; o['first_screen']={'homepages':len(LK),**{k+'_pct':round(100*v/len(LK)) for k,v in collections.Counter(x['hero'] for x in LK).items()}}
# states
S=collections.defaultdict(list)
for k in FK: S[(F[k]['st'] or '').replace('US-','') or '??'].append(k)
o['states']={}
for a,v in sorted(S.items(),key=lambda z:-len(z[1])):
    if len(v)<60 or a=='??': continue
    f=lambda q:round(100*sum(R[k][q] for k in v)/len(v),1); nn=round(100*sum(not(R[k]['COST'] or R[k]['TIMELINE']) for k in v)/len(v),1)
    o['states'][a]={'builders':len(v),'median_score':st.median(s[k] for k in v),'price_pct':f('COST'),'time_pct':f('TIMELINE'),'neither_pct':nn,'margin':round(196*math.sqrt(nn/100*(1-nn/100)/len(v)),1),'warranty_pct':f('WARRANTY'),'contract_pct':f('CONTRACT'),'process_pct':f('PROCESS'),'faq_page_pct':round(100*sum(F[k]['faq'] for k in v)/len(v),1)}
o['states_counted']=len([a for a in S if a!='??'])
o['forum']={'threads':1665,'years':'2024 to 2026','about_builder':113,'topics':{'work':57,'choosing':17,'cost':16,'contract':7,'roles':5,'included':5,'warranty':3,'communication':1,'time':1,'changes':1}}
json.dump(o,open(W+'summary.json','w'),indent=1); print(json.dumps({k:v for k,v in o.items() if k not in('states','questions','checklists')},indent=0)[:5200])
