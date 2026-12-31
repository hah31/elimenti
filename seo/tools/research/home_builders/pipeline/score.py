"""9. Put the checked prices and build times together with the rules, and score each site out of 16."""
import os
WORK = os.path.join(os.environ['BUILDER_STUDY_DIR'], '')  # the private work folder; it names businesses, so it never goes in the repo
import json,collections,os,statistics as st
W=WORK
FK=json.load(open(W+'frame/final_keys.json')); M={o['key']:o for o in json.load(open(W+'frame/measured.json'))}; F={o['key']:o for o in json.load(open(W+'frame/facts.json'))}
P={x['i']:x for x in json.load(open(W+'code/price.json'))}; pc={}
for x in json.load(open(W+'code/price_a.json'))+json.load(open(W+'code/price_b.json')): pc[P[x['i']]['key']]=x
T={x['i']:x for x in json.load(open(W+'code/time.json'))}; tc={T[x['i']]['key']:x for x in json.load(open(W+'code/time_all.json'))}
if os.path.exists(W+'code/second_pass.json'):  # sites the first reading missed, found by reading every uncounted site again
    Z2=json.load(open(W+'code/second_pass.json')); pc.update(Z2['price']); tc.update(Z2['time'])
Q=['REFERENCES','WARRANTY','TIMELINE','EXPERIENCE','LICENSE','PASTWORK','COST','INCLUDED','DESIGN','CHANGES','PROCESS','CONTRACT','ENERGY','SUPERVISION','COMMUNICATION','VISITS']
SIX=['COST','TIMELINE','CONTRACT','INCLUDED','CHANGES','FIXWAR']
def flags(k):
    o=M[k]; a=o['a']; f={q:(q in a) for q in Q}
    f['PROCESS']=o['procpage'] or bool(o['prochead']); f['PASTWORK']=o['past']
    f['COST']=pc.get(k,{}).get('c')=='B'; f['TIMELINE']=tc.get(k,{}).get('c')=='Y'
    f['FIXWAR']=('FIX' in a) or ('WARLEN' in a); f['FIX']='FIX' in a; f['WARLEN']='WARLEN' in a; f['PAYMENT']='PAYMENT' in a
    return f
R={k:flags(k) for k in FK}
if __name__=='__main__':
    n=len(FK); s={k:sum(R[k][q] for q in Q) for k in FK}; print('n',n,'median',st.median(s.values()),'mean',round(st.mean(s.values()),1))
    d=collections.Counter(s.values()); print([(i,d[i],round(100*sum(v for j,v in d.items() if j<i)/n)) for i in range(17)])
    for q in Q+['FIX','WARLEN','FIXWAR','PAYMENT']: print(q,sum(R[k][q] for k in FK),round(100*sum(R[k][q] for k in FK)/n,1))
    x=collections.Counter(sum(R[k][q] for q in SIX) for k in FK); print('six quiet',[(i,x[i],round(100*x[i]/n,1)) for i in range(7)])
    top=sorted(FK,key=lambda k:(-s[k],k)); print('>=14',sum(v>=14 for v in s.values()),'>=13',sum(v>=13 for v in s.values()),'all six',x[6])
    json.dump({'score':s,'flags':{k:{q:bool(v) for q,v in R[k].items()} for k in FK}},open(W+'frame/scores.json','w'))
    # faq effect
    fq=[s[k] for k in FK if F[k]['faq']]; nf=[s[k] for k in FK if not F[k]['faq']]; print('with FAQ page',len(fq),st.mean(fq),st.median(fq),'without',st.mean(nf),st.median(nf))
    for pl in ('WordPress','Wix','Squarespace','Duda','GoDaddy builder','Webflow'):
        z=[s[k] for k in FK if F[k]['plat']==pl]; print(pl,len(z),round(100*len(z)/n,1),round(st.mean(z),1))
    a6=[k for k in FK if sum(R[k][q] for q in SIX)==6]; print(len(a6)); print([ (k,s[k]) for k in sorted(a6,key=lambda k:-s[k])][:90])
