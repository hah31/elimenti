# Reads the opening post of each topic collected by forum_list.py. One request about every 1.1 seconds.
import re, html, json, time, urllib.request, os, sys
UA='ElimentiResearch/1.0 (+https://elimenti.com/; hello@elimenti.com)'
T=json.load(open('forum_topics.json')); done={}
if os.path.exists('forum_posts.jsonl'):
    for l in open('forum_posts.jsonl'):
        r=json.loads(l); done[r['id']]=1
f=open('forum_posts.jsonl','a')
def get(u):
    err=None
    for k in range(4):
        try:
            return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=40).read().decode('utf-8','replace')
        except Exception as e: err=e; time.sleep(6*(k+1))
    print('fail',u,err,flush=True); return ''
n=0
for x in T:
    if x['sticky'] or x['id'] in done: continue
    t=get(x['url']); 
    m=re.search(r'<div class="bbp-topic-content">(.*?)</div><!-- .bbp-topic-content -->',t,re.S) or re.search(r'class="bbp-topic-content">(.*?)<div class="bbp-meta',t,re.S) or re.search(r'class="bbp-topic-content">(.*?)</ul>',t,re.S)
    body=m.group(1) if m else ''
    body=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'</p>|<br ?/?>','\n',body))); body=re.sub(r'[ \t]+',' ',body).strip()
    d=re.search(r'bbp-topic-post-date[^>]*>.*?title="([^"]+)"',t,re.S) or re.search(r'class="bbp-topic-permalink"[^>]*title="([^"]+)"',t)
    f.write(json.dumps(dict(id=x['id'],url=x['url'],title=x['title'],date=d.group(1) if d else None,body=body[:2500],resolved='topic-resolved' in t or '[Resolved]' in t or 'class="resolved"' in t))+'\n'); f.flush(); n+=1
    if n%50==0: print(n,flush=True)
    time.sleep(1.1)
print('done',n,flush=True)
