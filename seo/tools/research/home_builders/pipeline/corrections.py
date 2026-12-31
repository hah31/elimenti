"""10. Rulings on every case where the blind reader and the rule disagreed, and the shares that follow from them.
A case counts as an answer only if it meets the definition printed on the study page. Recorded December 31, 2026."""
import json,collections,math
import os
W=os.path.join(os.environ['BUILDER_STUDY_DIR'],'')  # the private work folder; it names businesses, so it never goes in the repo
K=json.load(open(W+'code/cal2_key.json')); A={x['i']:x['a'] for x in json.load(open(W+'code/cal2_answers.json'))}
n=4880; S=json.load(open(W+'frame/scores.json'))['flags']
# rule found something and the reader disagreed: these I rule are answers after all (the rest stay wrong)
RIGHT={335:'Recent Projects in the menu, past the 16 items the reader saw',344:'Portfolio and Case Studies in the menu',368:'gallery page with 77 pictures',
 599:'client describes the change order process',604:'client describes a change order',605:'client on how change orders were handled',617:'client made changes after the build began',1115:'names mandatory and independent inspections'}
# rule found nothing and the reader saw an answer: these I rule are not answers (the rest stand)
NOT={77:'advice about asking for references, none of its own',
 174:'"many years", no number',202:'"years of experience", no number',203:'multi-generational, no number',231:'a client has known him 16 years',232:'"for years"',
 293:'what insurance adds to the cost',346:'homes for sale only',359:'plans and homes for sale only',367:'plans and move-in ready homes only',
 404:'says options exist, not what is standard',444:'describes one house',479:'describes one house',
 498:'the word design only',518:'the word design only',526:'additions only',528:'the word design only',535:'staff biography',538:'describes one remodel',541:'adjectives only',550:'the word design only',
 625:'"helps you understand changes"',841:'"sustainable practices" only',
 897:'lists supervision as a service, not who',933:'lists supervision as a service, not who',953:'a client contact, not who runs the job',957:'says it oversees, not who',
 1016:'"inform and educate" only',1062:'walk-through of a home for sale',1095:'the builder visiting the land',
 1126:'a list of fixtures',1147:'property management after the sale',1192:'a warranty, no word on what happens'}
c=collections.defaultdict(lambda:[0,0,0,0])
for r in K:
    a=A[r['i']]
    if r['rule']: ok=a==1 or r['i'] in RIGHT; c[r['q']][0]+=ok; c[r['q']][1]+=1
    else: ok=a==1 and r['i'] not in NOT; c[r['q']][2]+=ok; c[r['q']][3]+=1
for i in RIGHT: assert {r['i']:r for r in K}[i]['rule']==1 and A[i]==0,i
for i in NOT: assert {r['i']:r for r in K}[i]['rule']==0 and A[i]==1,i
out={}
for q,(a,b,m,z) in c.items():
    f=sum(S[k][q] for k in S)/n; p,s=a/b,m/z; sh=f*p+(1-f)*s; mg=1.96*math.sqrt(f*f*p*(1-p)/b+(1-f)**2*s*(1-s)/z)
    out[q]={'found_pct':round(100*f,1),'matches_right':a,'of':b,'missed':m,'of_no_match':z,'share':round(100*sh,1),'share_pct':int(100*sh+.5),'margin':max(1,round(100*mg))}
if __name__=='__main__':
    json.dump(out,open(W+'code/corrections.json','w'),indent=1)
    for q,v in sorted(out.items(),key=lambda x:-x[1]['share']): print(f"{q:14}{v['found_pct']:6} right {v['matches_right']}/40 missed {v['missed']}/40 -> {v['share']:5} ± {v['margin']}")
    core=[q for q in out if q not in('FIX','WARLEN')]; print('sum of 14',round(sum(out[q]['share'] for q in core),1),'+20.5+12.8 =',round(sum(out[q]['share'] for q in core)+20.5+12.8,1),'raw',round(sum(out[q]['found_pct'] for q in core)+20.5+12.8,1))
