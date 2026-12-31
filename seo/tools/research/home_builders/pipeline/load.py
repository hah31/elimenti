"""Read the saved page text back, one website at a time."""
import os
WORK = os.path.join(os.environ['BUILDER_STUDY_DIR'], '')  # the private work folder; it names businesses, so it never goes in the repo
import gzip,json,os
def sites(files=('full1.jsonl.gz','full2.jsonl.gz')):
    seen=set()
    for f in files:
        p=os.path.join(WORK, 'frame/')+f
        if not os.path.exists(p): continue
        try:
            for l in gzip.open(p,'rt'):
                r=json.loads(l)
                if r.get('defer') or r['key'] in seen: continue
                if r.get('st')==429 and f=='full1.jsonl.gz': continue
                seen.add(r['key']); yield r
        except EOFError: pass
