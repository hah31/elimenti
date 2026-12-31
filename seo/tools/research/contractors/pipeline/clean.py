"""Drop theme sample projects: the same title with the same date on two or more different firms' websites."""
import collections,re,datetime,json,sys,random,statistics
from nat import load,jobs; from an2 import age,dist; from contractor import is_contractor
LAT=re.compile(r'\b(lorem|ipsum|dolor|amet|consectetur|adipiscing|vestibulum|curabitur|pellentesque|suspendisse|aliquam|vivamus|praesent|quisque|nullam|donec|sagittis|tincidunt|elementum|habitasse|platea|vitae|commodo|sidebar|nulla|mauris|integer|phasellus|maecenas)\b',re.I)
PH=re.compile(r'(?<!\d)\(?([2-9]\d{2})\)?[\s.\-]{1,3}(\d{3})[\s.\-]{1,2}(\d{4})(?!\d)')
def phones(r): return {''.join(m) for m in PH.findall((r.get('text') or '')+' '+(r.get('foot') or ''))}
def key(e): return (re.sub(r'\W+',' ',(e[3] or '').lower()).strip(),e[0])
def samples(R):
    D=collections.defaultdict(dict)
    for r in R:
        for e in jobs(r)[0]:
            k=key(e)
            if k[0]: D[k][r['d']]=r
    S=set(); twin={}
    for k,v in D.items():
        if len(v)<2: continue
        a=list(v.values()); same=all(phones(a[0])&phones(b) for b in a[1:]) 
        if same and len(a)<=3:
            for b in a[1:]: twin[b['d']]=a[0]['d']
        else: S.add(k)
    return S,twin
def clean(r,S):
    x,n=jobs(r); y=[e for e in x if key(e) not in S and not LAT.search(e[3] or '')]
    return y,n-(len(x)-len(y)),len(x)-len(y)
def days(a,b): return (datetime.date.fromisoformat(b)-datetime.date.fromisoformat(a)).days
def pick(R):
    C=[r for r in R if is_contractor(r) and r.get('plat')=='wordpress' and r.get('media') and r['media'][1]]
    S,tw=samples(R); J=[]; ex=0
    for r in C:
        if r['d'] in tw: continue
        y,n,k=clean(r,S)
        if len(y)>=3 and n>=3: J.append((r,y,n))
        elif k: ex+=1
    return C,J,S,tw,ex
if __name__=='__main__':
    R=load(sys.argv[1:]); C,J,S,tw,ex=pick(R)
    print('sample pairs',len(S),'twin sites',len(tw),'contractors on wordpress with dates',len(C)); print(random.Random(2).sample(sorted(S),14))
    print('sites with 3+ real dated jobs',len(J),'dropped as samples only',ex)
    print('newest job',dist([age(x[-1][0]) for r,x,n in J])); print('jobs on site median',sorted(n for r,x,n in J)[len(J)//2])
    st=[(r,x,n) for r,x,n in J if age(x[-1][0])>24]
    print('stale>24m',len(st),'newest photo also >12m',round(100*sum(age(r['media'][1])>12 for r,x,n in st)/len(st)),'photo within 6m',round(100*sum(age(r['media'][1])<=6 for r,x,n in st)/len(st)))
    def mm(x): return min([a for e in x for a in (age(e[0]),age(e[1]) if e[1] else None) if a is not None])
    print('newest job or edit to a job',dist([mm(x) for r,x,n in J]))
    F=[(r,x,n) for r,x,n in J if n<=100 and age(x[0][0])>12]; print('first job over a year ago',len(F)); one=[days(x[0][0],x[-1][0])<=60 for r,x,n in F]; print('all within 60 days',sum(one),round(100*sum(one)/len(F)))
    print('all within 30 days',round(100*sum(days(x[0][0],x[-1][0])<=30 for r,x,n in F)/len(F)),' within 1 yr',round(100*sum(days(x[0][0],x[-1][0])<=365 for r,x,n in F)/len(F)))
    sh=sorted(sum(days(x[0][0],e[0])<=60 for e in x)/len(x) for r,x,n in F); print('median share in first 60 days',round(sh[len(sh)//2],2))
    af=sorted(sum(days(x[0][0],e[0])>60 for e in x) for r,x,n in F); print('jobs added after first 60 days: median',af[len(af)//2])
    F3=[(r,x,n) for r,x,n in F if age(x[0][0])>36]; af=sorted(sum(days(x[0][0],e[0])>60 for e in x) for r,x,n in F3); print('first job 3+ yrs ago',len(F3),'median after',af[len(af)//2],'one delivery',round(100*sum(days(x[0][0],x[-1][0])<=60 for r,x,n in F3)/len(F3)))
    print('photo on these',dist([age(r['media'][1]) for r,x,n in J]))
    by=collections.defaultdict(list)
    for r,x,n in J: by[r['cat']].append(age(x[-1][0]))
    for k,v in sorted(by.items(),key=lambda a:-len(a[1]))[:14]: print(k,len(v),round(statistics.median(v),1),round(100*sum(a>24 for a in v)/len(v)))
