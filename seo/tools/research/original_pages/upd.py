import json,re,time,urllib.request,urllib.error,collections,statistics as s
W=json.load(open('wp.json')); T={k:v for k,v in W['tags'].items() if not isinstance(v,str)}; D=json.load(open('dup_wp.json'))
C=collections.Counter(p for r in D for p in r['plugins']); need=[p for p,n in C.most_common(130) if p not in T and n>=2]
def tags(slug):
    for i in range(6):
        try: t=urllib.request.urlopen(urllib.request.Request(f'https://plugins.svn.wordpress.org/{slug}/tags/',method='PROPFIND',headers={'Depth':'1','User-Agent':'svn'}),timeout=120).read().decode('utf8','replace'); break
        except urllib.error.HTTPError as e:
            if e.code==404: return None
            time.sleep(12)
        except Exception: time.sleep(5)
    else: return 'err'
    return [(re.search(r'<D:href>([^<]*)',b)[1].rstrip('/').split('/')[-1],re.search(r'creationdate>([^<]*)',b)[1][:10]) for b in re.findall(r'<D:response.*?</D:response>',t,re.S) if 'creationdate' in b and '/tags/</D:href>' not in b]
for p in need:
    T[p]=tags(p); time.sleep(1.2)
json.dump(T,open('tags.json','w'))
num=lambda v:tuple(int(x) for x in v.split('.')) if re.fullmatch(r'\d+(\.\d+)*',v) else None
def year(tg):
    if not tg or tg=='err': return None
    st=[(num(v),d,v) for v,d in tg if num(v)]
    old=max([n for n,d,_ in st if d<'2026'],default=(0,))
    # stable versions first released in 2026: higher than anything before, dates in order (so patches to old branches don't count)
    out=[];hi=old
    for n,d,v in sorted([x for x in st if x[1]>='2026'],key=lambda x:(x[1],x[0])):
        if n>hi: out.append((v,d));hi=n
    return out
Y={p:year(t) for p,t in T.items()}
json.dump(Y,open('year.json','w'))
print('no wp.org listing (paid or custom):',[p for p in need if T[p] is None][:40]); print('err',[p for p in T if T[p]=='err'])
for p in ['elementor','contact-form-7','wordpress-seo','woocommerce','google-site-kit','wpforms-lite','wordfence','updraftplus','seo-by-rank-math','elementskit-lite','essential-addons-for-elementor-lite','jetpack','akismet','litespeed-cache','really-simple-ssl','cookie-law-info','header-footer-elementor','instagram-feed','duplicate-post']:
    y=Y.get(p); print(p,C[p],None if y is None else len(y),(y or [])[:2],(y or [])[-2:])
per=[];known=0;tot=0
for r in D:
    k=[len(Y[p]) for p in r['plugins'] if Y.get(p) is not None]; tot+=len(r['plugins']);known+=len(k)
    if r['plugins']: per.append(sum(k))
print('visible',tot,'counted',known,'sites',len(per),'quart',s.quantiles(per,n=4),'max',max(per))
el=[sum(len(Y[p]) for p in r['plugins'] if Y.get(p) is not None) for r in D if 'elementor' in r['plugins']]; print('elementor sites',len(el),s.quantiles(el,n=4))
