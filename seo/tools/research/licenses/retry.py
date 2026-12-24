"""Second try for every address that gave no page: look the name up in DNS, then https and http, with and without www.
Usage: python3 retry.py MAIN.jsonl.gz OUT.jsonl [concurrency]"""
import asyncio, json, sys, os, re, urllib.parse, gzip
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from detect import load
from crawl import parse, UA
async def sh(*a,tmo=60):
    p=await asyncio.create_subprocess_exec(*a,stdout=asyncio.subprocess.PIPE,stderr=asyncio.subprocess.PIPE)
    try: o,e=await asyncio.wait_for(p.communicate(),tmo)
    except asyncio.TimeoutError:
        p.kill(); await p.wait(); return 124,b'',b'timeout'
    return p.returncode,o,e
async def dns(h):
    out={}
    for t in ('A','AAAA'):
        rc,o,e=await sh('curl','-sS','--max-time','15',f'https://dns.google/resolve?name={h}&type={t}')
        try: j=json.loads(o); out[t]=[j.get('Status'),[a['data'] for a in j.get('Answer',[]) if a.get('type') in (1,28)][:3]]
        except Exception: out[t]=[None,[]]
    return out
async def get(u):
    a=['curl','-sS','-L','--max-redirs','8','--max-time','22','--connect-timeout','12','-A',UA,'-H','Accept: text/html,*/*;q=0.8','-H','Accept-Language: en-US,en;q=0.9','--compressed','-w','\n@@%{http_code} %{url_effective} %{ssl_verify_result}']
    if u.startswith('http://'): a.append('--proxytunnel')
    rc,o,e=await sh(*a,u,tmo=45)
    t=o.decode('utf-8','replace'); m=re.search(r'\n@@(\d{3}) (\S+) (\S+)\s*$',t)
    return {'rc':rc,'code':int(m.group(1)) if m else 0,'url':m.group(2) if m else '','body':t[:m.start()] if m else '','e':e.decode('utf-8','replace').strip().split('\n')[0][:200]}
async def one(r,F):
    s=F[(r['st'],r['site'])]; u=s['url']; u=u if '://' in u else 'http://'+u
    h=urllib.parse.urlparse(u).netloc.split('@')[-1].split(':')[0]; alt=h[4:] if h.startswith('www.') else 'www.'+h
    out={'st':r['st'],'site':r['site'],'was':r.get('err'),'dns':await dns(h),'dns_alt':await dns(alt),'tries':[]}
    def has(d): return bool(d['A'][1] or d['AAAA'][1])
    if not has(out['dns']) and not has(out['dns_alt']): out['res']='no_dns'; return out
    order=[x for x,d in ((h,out['dns']),(alt,out['dns_alt'])) if has(d)]
    for scheme in ('https','http'):
        for x in order:
            g=await get(f'{scheme}://{x}/'); body=g.pop('body'); out['tries'].append([scheme,x,g['rc'],g['code'],g['url'][:150],g['e'][:120]])
            if g['rc']==0 and g['code'] and g['code']<400:
                pg=parse(body); pg['u']=g['url']; pg['k']='home'; pg['s']=g['code']
                out['res']='ok_'+scheme; out['final']=g['url']; out['page']=pg; out['html']=body[:400000]; return out
    out['res']='fail'; return out
async def main(a):
    F={(s['st'],s['site']):s for s in json.load(open(os.path.join(os.environ.get('LICENSE_STUDY_DIR','license-study'),'crawl','sample.json')))}
    done=set()
    if os.path.exists(a[2]): done={(json.loads(l)['st'],json.loads(l)['site']) for l in open(a[2])}
    R=[r for r in load(a[1]) if (r.get('err') or r['pages'][0]['s'] in (500,502,503,508,520,521,522,523,524,525,526,530)) and (r['st'],r['site']) not in done]
    print('to retry',len(R),flush=True); sem=asyncio.Semaphore(int(a[3]) if len(a)>3 else 10); f=open(a[2],'a'); n=0
    async def w(r):
        nonlocal n
        async with sem:
            try: o=await one(r,F)
            except Exception as e: o={'st':r['st'],'site':r['site'],'res':'crash','msg':repr(e)[:200]}
            f.write(json.dumps(o)+'\n'); f.flush(); n+=1
            if n%100==0: print(n,flush=True)
    await asyncio.gather(*[w(r) for r in R]); print('done',n)
if __name__=='__main__': asyncio.run(main(sys.argv))
