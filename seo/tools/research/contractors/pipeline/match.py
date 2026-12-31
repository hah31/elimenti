"""Step 5. Matches contractors on permits to websites by exact company name, once suffixes and spelling are evened out."""
import json,re,collections,glob,math,duckdb
ST={'Seattle':('WA',47.6,-122.33),'Austin':('TX',30.27,-97.74),'Orlando':('FL',28.54,-81.38),'Cincinnati':(('OH','KY','IN'),39.1,-84.51),'Baton Rouge':('LA',30.45,-91.15),'New Orleans':('LA',29.95,-90.07),'Mesa':('AZ',33.42,-111.83),'San Diego County':('CA',32.85,-117.0),'Kansas City':(('MO','KS'),39.1,-94.58),'Chicago':(('IL','IN','WI'),41.88,-87.63),'New York':(('NY','NJ','CT'),40.72,-73.95),'Dallas':('TX',32.78,-96.8),'Philadelphia':(('PA','NJ','DE'),39.98,-75.16),'Honolulu':('HI',21.35,-157.9),'Miami-Dade':('FL',25.78,-80.3),'Minneapolis':(('MN','WI'),44.98,-93.27),'Raleigh':('NC',35.78,-78.64),'Nashville':(('TN','KY'),36.16,-86.78),'Denver':('CO',39.74,-104.98),'Detroit':('MI',42.35,-83.1),'San Francisco':('CA',37.76,-122.4)}
SUF=re.compile(r"\b(llc|l l c|inc|incorporated|corp|corporation|co|company|ltd|limited|lp|llp|pllc|pc|the|dba|of)\b")
def norm(s):
    s=(s or '').lower().replace('&',' and ').replace("'",'').replace('’','')
    s=re.sub(r'[^a-z0-9 ]+',' ',s); s=SUF.sub(' ',s); s=re.sub(r'\b(construction|const|constr)\b','construction',s); s=re.sub(r'\b(svcs|svc|srvs)\b','services',s)
    return re.sub(r'\s+',' ',s).strip()
def km(a,b,c,d): 
    p=math.pi/180; x=(d-b)*p*math.cos((a+c)/2*p); y=(c-a)*p; return 6371*math.hypot(x,y)
if __name__=='__main__':
    c=duckdb.connect('../study/ov.db',read_only=True)
    import sys; sys.path.insert(0,'../study'); from crawl1 import dom
    F=json.load(open('../study/frame.json'))
    rows=c.execute("select name,websites[1],replace(st,'US-','') as st,x,y,cat,phones,town from p").fetchall()
    IDX=collections.defaultdict(list)
    for n,w,st,x,y,cat,ph,town in rows:
        d=dom(w)
        if d in F: IDX[norm(n)].append((d,st,x,y,cat,n,town))
    M={}
    for city,(st,la,lo) in ST.items():
        try: P=json.load(open(f'pp_{city.replace(" ","_")}.json'))
        except Exception: continue
        st=(st,) if isinstance(st,str) else st
        by=collections.defaultdict(set); nm={}
        for r in P:
            k=norm(r['c']); 
            if len(k)<4 or not r['a'] or not r['d']: continue
            by[k].add((re.sub(r'\s+',' ',r['a'].upper()).strip(),r['d'][:10])); nm.setdefault(k,r['c'])
        act={k:v for k,v in by.items() if len(set(a for a,_ in v))>=3}
        hit=0
        for k,v in act.items():
            L=[x for x in IDX.get(k,[]) if x[1] in st and km(la,lo,x[3],x[2])<120]
            ds=set(x[0] for x in L)
            if len(ds)==1:
                hit+=1; M.setdefault(L[0][0],{})[city]=dict(name=nm[k],k=k,ov=L[0][5],cat=L[0][4],town=L[0][6],permits=sorted(v,key=lambda z:z[1]))
        print(city,'permits',len(P),'contractors',len(by),'with 3+ addresses',len(act),'matched to one website',hit)
    json.dump(M,open('matched.json','w')); print('websites',len(M))
