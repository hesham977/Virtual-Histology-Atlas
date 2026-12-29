# assemble a level (or crop) of a slide, concurrently
import pickle,gt,io,numpy as np,os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
Z={n:(r,L) for n,r,L in pickle.load(open('/home/claude/wsi/slides.pkl','rb'))}
U='https://storage.googleapis.com/idc-open-data/'
def blob(l,a,b):  # frames a..b-1
    o=l['off']; e=int(o[b]) if b<len(o) else l['size']-l['s0']
    s=l['s0']+int(o[a]); 
    for t in range(4):
        try:
            x=gt.S.get(U+l['k'],headers={'Range':f"bytes={s}-{l['s0']+e-1}"},timeout=120); x.raise_for_status(); return x.content
        except Exception as ex: err=ex
    raise err
def crop(n,k,x,y,w,h):
    l=Z[n][1][k]; T=240; C=-(-l['w']//T); Rr=-(-l['h']//T)
    c0,c1=max(0,x//T),min(C-1,(x+w-1)//T); r0,r1=max(0,y//T),min(Rr-1,(y+h-1)//T)
    im=Image.new('RGB',(w,h),(243,243,243))
    def row(r):
        a=r*C+c0; b=r*C+c1+1; B=blob(l,a,b); o=l['off']; out=[]
        for i in range(a,b):
            s=int(o[i]-o[a]); L=int.from_bytes(B[s+4:s+8],'little'); out.append((i-r*C,Image.open(io.BytesIO(B[s+8:s+8+L])).convert('RGB')))
        return r,out
    with ThreadPoolExecutor(12) as ex:
        for r,o in ex.map(row,range(r0,r1+1)):
            for c,f in o: im.paste(f,(c*T-x,r*T-y))
    return im
