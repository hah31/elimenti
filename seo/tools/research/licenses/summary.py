"""Write the public summary: totals only, no names, no addresses, no numbers that belong to one firm.
Usage: python3 summary.py OUT.json"""
import sys,json,collections,math,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import totals as T
from totals import *
Y=2026
def pc(a,b): return round(100*a/b,3) if b else None   # three decimals, so the page rounds once, from here
C2,hits=second()
dec=json.load(open(f'{W}/crawl/second_by_eye.json')) if os.path.exists(f'{W}/crawl/second_by_eye.json') else {}
S={'published':'2026-12-24','license_records':{'CA':'2026-12-23','FL':'2026-12-24','IL':'2026-12-23','OR':'2026-12-23','TX':'2026-12-23','WA':'2026-12-24'},'websites_read':'2026-12-24','listings':'Overture Maps places, release 2026-12-16.0','states':{}}
mr={}
for st in STATES:
    x=[r for r in OK if r['st']==st]; n=len(x); c=collections.Counter(r['c'] for r in x); s=C2[st]
    yes=sum(1 for h in hits if h[0][0]==st and h[1]=='check' and dec.get('|'.join(h[0]))=='yes')
    look=s['looked']; found=s['script']+s['picture']+yes; m=found/look; mr[st]=m; p=c['none']/n
    q=(found+1)/(look+2)   # a check that found nothing still isn't certain, so its own margin uses the plus-one-over-plus-two rate
    se=math.sqrt((1-m)**2*p*(1-p)/n+p*p*q*(1-q)/(look+2))
    allx=[r for r in R if r['st']==st]
    S['states'][st]={'frame':{k:steps[st][k] for k in('matched_websites','chains_dropped','other_line_of_business','in_scope','sampled')},
      'websites_used':n,'own_number':c['own'],'other_number':c['other'],'no_number_in_text':c['none'],'no_number_in_text_pct':pc(c['none'],n),
      'browser_check':{'opened':look,'number_found':found},'no_number_estimate_pct':round(100*p*(1-m),3),'margin':round(196*se,3),
      'own_on_homepage':sum(r['c']=='own' and bool(r.get('own_home')) for r in x),
      'says_licensed_no_number_pct':round(100*(1-m)*sum(r['c']=='none' and r['licensed'] for r in x)/n,3),
      'says_bonded':sum(r['bonded'] for r in x),'says_bonded_pct':pc(sum(r['bonded'] for r in x),n)}
def est(rows):
    """Share with no number, each state's rows adjusted by that state's browser check."""
    n=len(rows); return round(100*sum((r['c']=='none')*(1-mr[r['st']]) for r in rows)/n,3) if n else None
ws=sum(ST_['no_number_estimate_pct']*ST_['frame']['in_scope'] for ST_ in S['states'].values())/sum(ST_['frame']['in_scope'] for ST_ in S['states'].values())
S['all']={'no_number_estimate_weighted_pct':round(ws,3),'websites_used':len(OK),'own_number':sum(r['c']=='own' for r in OK),'other_number':sum(r['c']=='other' for r in OK),'no_number_in_text':sum(r['c']=='none' for r in OK),'no_number_estimate_pct':est(OK),
  'says_licensed_no_number_pct':round(100*sum((r['c']=='none' and r['licensed'])*(1-mr[r['st']]) for r in OK)/len(OK),3),
  'own_on_homepage':sum(r['c']=='own' and bool(r.get('own_home')) for r in OK),'browser_opened':sum(C2[s]['looked'] for s in STATES)}
# trades: a cell is published only with 50 or more websites
TR={'HVAC':'Heating and cooling','General contracting and remodeling':'General contracting and remodeling','Landscaping and tree care':'Landscaping and tree care','Concrete, masonry and excavation':'Concrete, masonry and excavation','Flooring, tile and countertops':'Flooring, tile and countertops','Other trades':'Other trades'}
S['trades']={}
for t in [a for a,_ in collections.Counter(r['trade'] for r in OK).most_common()]:
    rows=[r for r in OK if r['trade']==t]; d={'websites':len(rows),'no_number_estimate_pct':est(rows),'states':{}}
    for st in STATES:
        q=[r for r in rows if r['st']==st]
        if len(q)>=50: d['states'][st]={'websites':len(q),'no_number_estimate_pct':est(q)}
    S['trades'][TR.get(t,t)]=d
# years since the license was first issued, in the three states that print a date for every license
B=[(0,4,'Under 5 years'),(5,9,'5 to 9 years'),(10,19,'10 to 19 years'),(20,29,'20 to 29 years'),(30,200,'30 years or more')]
S['license_age']={}
for st in('CA','OR','WA'):
    S['license_age'][st]={}
    for a,b,l in B:
        q=[r for r in OK if r['st']==st and r.get('since') and a<=Y-r['since']<=b]
        S['license_age'][st][l]={'websites':len(q),'no_number_estimate_pct':est(q)}
# what's at the listed address, all sampled websites
O=collections.Counter(r['outcome'] for r in R); n=len(R)
S['addresses']={'sampled':n,'outcomes':{k:{'n':v,'pct':pc(v,n)} for k,v in O.most_common()},'dead':{'n':O['gone']+O['parked'],'pct':pc(O['gone']+O['parked'],n)},
  'dead_by_state':{st:pc(sum(r['st']==st and r['outcome'] in('gone','parked') for r in R),sum(r['st']==st for r in R)) for st in STATES},'read':sum(r['kind']=='read' for r in R),'not_confirmed_as_the_firms':sum(r['kind']=='read' and not r['ok'] for r in R)}
n=len(OK); P=collections.Counter(r['platform'] for r in OK)
S['platforms']={('No builder detected' if k=='none found' else k):{'n':v,'pct':pc(v,n)} for k,v in P.most_common()}
ph=[r for r in OK if r['phone']]; yr=[r for r in OK if r['year']]
S['basics']={'phone_on_homepage':{'n':len(ph),'pct':pc(len(ph),n)},'phone_not_tappable_of_shown':{'n':sum(not r['tel'] for r in ph),'pct':pc(sum(not r['tel'] for r in ph),len(ph))},
 'free_email_address':{'n':sum(r['free'] for r in OK),'pct':pc(sum(r['free'] for r in OK),n)},'no_meta_description':{'n':sum(r['no_desc'] for r in OK),'pct':pc(sum(r['no_desc'] for r in OK),n)},
 'title_starts_with_home':{'n':sum(r['title_home'] for r in OK),'pct':pc(sum(r['title_home'] for r in OK),n)},'copyright_year_shown':{'n':len(yr),'pct':pc(len(yr),n)},
 'copyright_2024_or_older_of_shown':{'n':sum(r['year']<=2024 for r in yr),'pct':pc(sum(r['year']<=2024 for r in yr),len(yr))},'no_local_business_data':{'n':sum(not r['ld_local'] for r in OK),'pct':pc(sum(not r['ld_local'] for r in OK),n)}}
json.dump(S,open(sys.argv[1],'w'),indent=1); print(json.dumps(S,indent=0)[:200])
if len(sys.argv)>2: print(json.dumps({k:S[k] for k in('states','all','trades','license_age','addresses','platforms','basics')},indent=1))
