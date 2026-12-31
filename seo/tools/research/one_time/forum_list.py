# Lists topics from WordPress.org's public "Fixing WordPress" forum (listing pages only), one request every 1.5 seconds.
import re, html, json, time, urllib.request, sys
UA='ElimentiResearch/1.0 (+https://elimenti.com/; hello@elimenti.com)'
base='https://wordpress.org/support/forum/how-to-and-troubleshooting/'
out={}
def get(u):
    for k in range(4):
        try:
            r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=40)
            return r.read().decode('utf-8','replace')
        except Exception as e:
            err=e; time.sleep(8*(k+1))
    print('fail',u,err,file=sys.stderr); return ''
pages=int(sys.argv[1]) if len(sys.argv)>1 else 49
for p in range(1,pages+1):
    u=base if p==1 else f'{base}page/{p}/'
    t=get(u)
    items=re.split(r'<ul id="bbp-topic-(\d+)" class="([^"]+)">',t)[1:]
    n=0
    for i in range(0,len(items)-2,3):
        tid,cls,body=items[i],items[i+1],items[i+2]
        m=re.search(r'class="bbp-topic-permalink" href="([^"]+)">(.*?)</a>',body,re.S)
        if not m: continue
        rep=re.search(r'bbp-topic-reply-count">(\d[\d,]*)',body)
        fr=re.search(r'title="([A-Z][a-z]+ \d+, \d{4} at [^"]+)"',body)
        out[tid]=dict(id=tid,url=m.group(1),title=html.unescape(re.sub('<[^>]+>','',m.group(2))).strip(),
                      sticky='sticky' in cls,resolved='status-closed' in cls or 'resolved' in body.lower(),
                      tags=[c[10:] for c in cls.split() if c.startswith('topic-tag-')],
                      replies=int(rep.group(1).replace(',','')) if rep else None,last=fr.group(1) if fr else None,page=p)
        n+=1
    print(p,n,len(out),flush=True)
    json.dump(list(out.values()),open('forum_topics.json','w'),indent=0)
    time.sleep(1.5)
