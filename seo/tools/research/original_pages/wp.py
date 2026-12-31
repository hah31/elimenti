import urllib.request,json,re,time,concurrent.futures as cf,xml.etree.ElementTree as ET
def get(u,h={}):
    for i in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0',**h}),timeout=60).read().decode('utf8','replace')
        except Exception as e: err=e; time.sleep(3)
    print('ERR',u,err); return ''
d=json.loads(get('https://api.wordpress.org/plugins/info/1.2/?action=query_plugins&request[browse]=popular&request[per_page]=60&request[fields][active_installs]=1&request[fields][versions]=0'))
P=[(p['slug'],p['active_installs'],re.sub(r'&#?\w+;','-',p['name'])) for p in d['plugins']]
def tags(slug):
    # PROPFIND depth 1 gives each tag's last-modified date
    r=urllib.request.Request(f'https://plugins.svn.wordpress.org/{slug}/tags/',method='PROPFIND',headers={'Depth':'1','User-Agent':'svn'})
    for i in range(4):
        try: x=urllib.request.urlopen(r,timeout=120).read(); break
        except Exception as e: err=e; time.sleep(4)
    else: return slug,str(err)
    t=x.decode('utf8','replace'); out=[]
    for b in re.findall(r'<D:response.*?</D:response>',t,re.S):
        h=re.search(r'<D:href>([^<]*)',b).group(1).rstrip('/').split('/')[-1]; dd=re.search(r'creationdate>([^<]*)',b)
        if h!='tags' and dd: out.append((h,dd.group(1)[:10]))
    return slug,out
R={}
with cf.ThreadPoolExecutor(4) as ex:
    for s,o in ex.map(tags,[p[0] for p in P]): R[s]=o
json.dump({'plugins':P,'tags':R},open('wp.json','w'))
for s,n,name in P:
    o=R[s]
    if isinstance(o,str): print(s,o[:80]);continue
    y=[a for a in o if a[1].startswith('2026')]
    print(n,s,len(o),len(y),y[-3:])
