"""Read the text inside each screenshot, so numbers in logos, badges and photos are caught."""
import glob, os, sys, subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
D=os.path.join(os.environ.get('LICENSE_STUDY_DIR','license-study'),'second')
def one(f):
    o=f[:-4]+'.txt'
    if os.path.exists(o): return 0
    try:
        im=Image.open(f).convert('L'); im=im.resize((int(im.width*1.6),int(im.height*1.6)),Image.LANCZOS); p=f[:-4]+'.png'; im.save(p,compress_level=1)
        r=subprocess.run(['tesseract',p,'-','--psm','11'],capture_output=True,text=True,timeout=150,env={**os.environ,'OMP_THREAD_LIMIT':'1'}); os.remove(p)
        open(o,'w').write(r.stdout); return 1
    except Exception as e: print(f,repr(e)[:120]); return 0
fs=sorted(glob.glob(D+'/*.jpg')); 
with ThreadPoolExecutor(2) as ex: print(sum(ex.map(one,fs)),'read of',len(fs))
