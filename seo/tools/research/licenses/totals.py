"""Totals for the page and the data files. Input: private per-site records. Output: totals only.
Usage: python3 totals.py OUT.json"""
import sys,json,collections,math,glob,os,re,statistics
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from detect import *
from classify import shown_numbers
from merge import F, years
STATES=['CA','FL','IL','OR','TX','WA']
steps=json.load(open(f'{W}/ov/steps.json'))
R=[json.loads(l) for l in open(f'{W}/crawl/final.jsonl')]; NAMED=json.load(open(f'{W}/crawl/namecheck.json'))
fix={tuple(x) for x in json.load(open(f'{W}/crawl/fix_own.json'))}; NONE={tuple(x) for x in json.load(open(f'{W}/crawl/none_final.json'))}
for r in R:
    k=(r['st'],r['site'])
    if r['kind']=='read':
        if k in fix: r['status']='own'; r['own_home']=True
        # the firm's own site: its phone number, or its town or ZIP code together with its name
        r['ok']=r['belongs']=='phone' or (r['belongs'] in('town','zip') and NAMED.get('|'.join(k))!='no')
        r['c']='own' if r['status']=='own' else ('none' if k in NONE else 'other')
        if r['ok'] and r['status']=='none' and k not in NONE: r['c']='other'
OK=[r for r in R if r.get('ok')]
def pc(a,b,d=1): return round(100*a/b,d) if b else None
def me(a,n): p=a/n; return round(196*math.sqrt(p*(1-p)/n),1)
# second look: a random set of the sites with no number in the text, opened in a real browser, with the text in the pictures read too
def second():
    C=collections.defaultdict(collections.Counter); hits=[]
    for p in sorted(glob.glob(f'{W}/second/*.json')):
        o=json.load(open(p)); st=o['st']; k=(st,o['site'])
        if k not in NONE or NAMED.get('|'.join(k))=='no': continue
        c=C[st]
        if not o.get('home_text') or (o.get('home_status') or 0)>=400 or WALL.search(o['home_text'][:600]): c['unread']+=1; continue
        base=p[:-5]; oc=' \n '.join(open(q).read() for q in (base+'.txt',base+'_c.txt') if os.path.exists(q))
        if not os.path.exists(base+'.txt'): c['no_ocr']+=1; continue
        c['looked']+=1; tx=o['home_text']+' \n '+(o.get('contact_text') or ''); nos=nos_of(F[k])
        oc2=re.sub(r'(?<=\d) (?=\d)','',oc)
        if own(st,nos,tx) or shown_numbers(st,tx): c['script']+=1; hits.append((k,'script'))
        elif own(st,nos,oc) or own(st,nos,oc2): c['picture']+=1; hits.append((k,'picture'))
        else:
            m=re.search(r'(?i)(licen[sc]e|\blic\b|cslb|\bccb\b|tacl|tecl|roof\w* lic)[^\n]{0,25}\d{3,}',oc) or (shown_numbers(st,oc) and re.search(r'.',oc))
            if m: c['check']+=1; hits.append((k,'check',m.group(0)[:70]))
    return C,hits
if __name__=='__main__':
    C2,hits=second()
    if len(sys.argv)>2:
        for h in hits: print(h)
    dec=json.load(open(f'{W}/crawl/second_by_eye.json')) if os.path.exists(f'{W}/crawl/second_by_eye.json') else {}
    T={'sampled':len(R),'read':sum(r['kind']=='read' for r in R),'not_confirmed':sum(r['kind']=='read' and not r['ok'] for r in R),'used':len(OK)}
    out={'totals':T,'states':{}}
    for st in STATES:
        x=[r for r in OK if r['st']==st]; n=len(x); c=collections.Counter(r['c'] for r in x)
        s=C2[st]; found=s['script']+s['picture']+sum(1 for h in hits if h[0][0]==st and h[1]=='check' and dec.get('|'.join(h[0]))=='yes'); look=s['looked']
        p=c['none']/n; m=found/look if look else 0; adj=p*(1-m); se=math.sqrt((1-m)**2*p*(1-p)/n+p*p*(m*(1-m)/look if look else 0))
        out['states'][st]={'n':n,'own':c['own'],'other':c['other'],'none':c['none'],'none_pct':pc(c['none'],n),'none_moe':me(c['none'],n),'browser_looked':look,'browser_found':found,'none_est':round(100*adj,1),'none_est_moe':round(196*se,1),
            'own_on_home':sum(r['c']=='own' and bool(r.get('own_home')) for r in x),'licensed_no_number':sum(r['c']=='none' and r['licensed'] for r in x),'bonded':sum(r['bonded'] for r in x),'bonded_no_number':sum(r['bonded'] and r['c']=='none' for r in x)}
        print(st,out['states'][st])
    n=len(OK); c=collections.Counter(r['c'] for r in OK); print('ALL',n,dict(c),pc(c['none'],n))
    json.dump(out,open(sys.argv[1],'w'),indent=1)
