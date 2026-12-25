import json,sys,time,urllib.request,urllib.parse
O='https://maps.mail.ru/osm/tools/overpass/api/interpreter'
def q(s,tries=20):
    d=urllib.parse.urlencode({'data':s}).encode()
    for i in range(tries):
        try:
            r=urllib.request.urlopen(urllib.request.Request(O,data=d,headers={'User-Agent':'elimenti-research'}),timeout=120).read()
            return json.loads(r)['elements']
        except Exception as e: print('  retry',str(e)[:60],file=sys.stderr); time.sleep(4)
    return None
# boxes: Chicagoland, Milwaukee, Indianapolis, Columbus, Cincinnati, StLouis, KC, Minneapolis, Nashville, Charlotte, Atlanta, Dallas, Denver, Phoenix, Seattle, Portland, Philadelphia, Pittsburgh, Boston, Raleigh
B={'chi':(41.6,-88.4,42.3,-87.5),'mil':(42.9,-88.3,43.2,-87.8),'ind':(39.6,-86.4,40.0,-85.9),'col':(39.8,-83.2,40.2,-82.8),'cin':(39.0,-84.7,39.4,-84.2),'stl':(38.4,-90.7,38.8,-90.1),'kc':(38.8,-94.8,39.3,-94.3),'msp':(44.8,-93.6,45.2,-92.9),'nash':(35.9,-87.1,36.3,-86.5),'clt':(35.0,-81.1,35.5,-80.6),'atl':(33.6,-84.6,34.1,-84.1),'dal':(32.6,-97.5,33.2,-96.5),'den':(39.5,-105.3,40.1,-104.7),'phx':(33.2,-112.4,33.8,-111.6),'sea':(47.4,-122.5,47.8,-122.0),'pdx':(45.3,-122.9,45.7,-122.4),'phl':(39.8,-75.5,40.2,-74.9),'pit':(40.3,-80.2,40.6,-79.8),'bos':(42.2,-71.4,42.5,-70.9),'ral':(35.6,-79.1,36.1,-78.5)}
sel=json.loads(sys.argv[1]); out=sys.argv[2]
import os
res=json.load(open(out)) if os.path.exists(out) else []
ok=set(json.load(open(out+'.ok'))) if os.path.exists(out+'.ok') else set()
for k,b in B.items():
    for s in sel:
        if k+s in ok: continue
        e=q(f'[out:json][timeout:40];nwr{s}["website"]({",".join(map(str,b))});out tags;')
        n=0 if e is None else len(e); print(k,s,'FAIL' if e is None else n,flush=True)
        for x in e or []: res.append({'box':k,'sel':s,**x['tags']})
        if e is not None: ok.add(k+s)
        json.dump(res,open(out,'w')); json.dump(sorted(ok),open(out+'.ok','w'))
        time.sleep(1.5)
    json.dump(res,open(out,'w'))
