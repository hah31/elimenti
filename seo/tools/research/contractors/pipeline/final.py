"""All published totals. Writes totals only (no names, no addresses)."""
import json,collections,statistics,re,gzip,sys,random
from nat import load,jobs; from clean import pick,days,clean; from an2 import age,dist; from contractor import is_contractor,YES
import gap3
N=['n0.jsonl.gz','n1.jsonl.gz','n2.jsonl.gz','n3.jsonl.gz']; R=load(N); C=[r for r in R if is_contractor(r)]; W=[r for r in C if r.get('plat')=='wordpress']; C2,J,S,tw,ex=pick(R)
def pc(x,n): return round(100*x/n)
def ages(a):
    a=sorted(x for x in a if x is not None); n=len(a); q=lambda p:round(a[min(n-1,int(p*n))],1)
    return dict(sites=n,median_months=q(.5),p25=q(.25),p75=q(.75),over_6_months=pc(sum(x>6 for x in a),n),over_1_year=pc(sum(x>12 for x in a),n),over_2_years=pc(sum(x>24 for x in a),n),over_3_years=pc(sum(x>36 for x in a),n),over_5_years=pc(sum(x>60 for x in a),n))
O={}
O['sample']=dict(addresses=len(R),loaded=sum(r['st']==200 for r in R),contractors=len(C),wordpress=len(W),wordpress_share=pc(len(W),len(C)),photo_dated=len(C2),job_lists=len(J))
O['newest_photo']=ages([age(r['media'][1]) for r in C2]); O['newest_job']=ages([age(x[-1][0]) for r,x,n in J]); O['newest_job']['median_jobs']=sorted(n for r,x,n in J)[len(J)//2]
st=[t for t in J if age(t[1][-1][0])>24]; O['stale_lists']=dict(sites=len(st),photo_in_last_6_months=pc(sum(age(r['media'][1])<=6 for r,x,n in st),len(st)))
F=[(r,x,n) for r,x,n in J if n<=100 and age(x[0][0])>12]
sh=sorted(sum(days(x[0][0],e[0])<=60 for e in x)/len(x) for r,x,n in F)
O['one_delivery']=dict(sites=len(F),all_within_60_days=pc(sum(days(x[0][0],x[-1][0])<=60 for r,x,n in F),len(F)),median_share_first_60_days=round(100*sh[len(sh)//2]),added_in_n_months=None)
mo=[len({e[0][:7] for e in x}) for r,x,n in F]; O['one_delivery']['added_in_1_or_2_months']=pc(sum(m<=2 for m in mo),len(mo)); del O['one_delivery']['added_in_n_months']
# age histogram of newest job in years, for the chart
h=collections.Counter(min(10,int(age(x[-1][0])//12)) for r,x,n in J); O['newest_job_years']={str(k):pc(h[k],len(J)) for k in range(11)}
TR=[('General contractors and builders',('contractor','building_or_construction_service','building_contractor','construction_management','commercial_contractor')),('Roofers',('roofing',)),('Electricians',('electrician',)),('Heating and cooling',('hvac_service',)),('Plumbers',('plumbing',)),('Painters',('painting',)),('Concrete and masonry',('masonry_concrete','masonry_contractor','concrete_contractor')),('Remodelers',('altering_and_remodeling_contractor','kitchen_remodeling','bathroom_remodeling','home_improvement')),('Flooring',('flooring_contractor','flooring','tile_contractor')),('Excavation and paving',('excavation_service','paving_contractor','demolition_service'))]
O['by_trade']=[dict(trade=t,photo=ages([age(r['media'][1]) for r in C2 if r['cat'] in k]),jobs=(lambda a: ages(a) if len(a)>=30 else dict(sites=len(a)))([age(x[-1][0]) for r,x,n in J if r['cat'] in k])) for t,k in TR]
# permits
Z=load(['mp.jsonl.gz','g0.jsonl.gz','g1.jsonl.gz']+N); _,JJ,_,_,_=pick(Z); M=gap3.M; A=[t for t in JJ if t[0]['d'] in M and gap3.last(t[0]['d'])>='2026-01-01']; G=[(gap3.since(r['d'],x[-1][0]),age(x[-1][0]),n) for r,x,n in A]
def g(v): v=sorted(v); n=len(v); return dict(contractors=n,median_addresses_since=v[n//2],none=pc(sum(a==0 for a in v),n),five_or_more=pc(sum(a>=5 for a in v),n),ten_or_more=pc(sum(a>=10 for a in v),n),twenty_or_more=pc(sum(a>=20 for a in v),n))
O['permits']=dict(places=len({c for t in A for c in M[t[0]['d']]}),all=g([a for a,b,n in G]),newest_job=ages([b for a,b,n in G]),over_2_years=g([a for a,b,n in G if b>24]),under_2_years=g([a for a,b,n in G if b<=24]))
json.dump(O,open('final.json','w'),indent=1); print(json.dumps(O,indent=1))
print(collections.Counter(r['cat'] for r in C2).most_common(40))
ti=[e[3] for r,x,n in J for e in x]; b=[t for t in ti if re.match(r'^\s*(?:project|job|commercial|residential|portfolio|our work|work|gallery|kitchen|kitchens|bath|bathroom|roof|roofing|happy customer|deck|photo|image|item|image gallery|single project|portfolio item|recent project)\s*#?\s*(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten)\s*$',t or '',re.I)]; print('titles',len(ti),'numbered',len(b),random.Random(1).sample(b,min(25,len(b))))
