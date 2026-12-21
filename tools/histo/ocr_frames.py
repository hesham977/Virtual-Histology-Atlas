"""OCR the text panel of every frame (auto page layout), for per-step label text."""
import json,sys,os,numpy as np,subprocess,concurrent.futures as cf,cv2
from PIL import Image
META,MED,OUT=sys.argv[1:4]
R=json.load(open(META))
def isblue(a): return (a[...,2]>100)&(a[...,0]<70)&(a[...,1]<70)
def panel(a):
    b=isblue(a).astype('uint8')*255
    b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(b); m=np.zeros(b.shape,bool)
    for i in range(1,n):
        if st[i,4]>0.03*b.size: m|=lab==i
    return m
def one(r):
    A=[np.array(Image.open(MED+x).convert('RGB')) for x in r['frames']]
    P=panel(A[-1])|panel(A[0])
    out=[]
    for k,a in enumerate(A):
        t=P&~isblue(a); im=Image.fromarray(np.where(t,0,255).astype('uint8'))
        im=im.resize((im.width*2,im.height*2),Image.LANCZOS); p=f"/tmp/f_{r['nid']}_{k}.png"; im.save(p)
        out.append(subprocess.run(['tesseract',p,'-','--psm','3'],capture_output=True,text=True,env={**os.environ,'OMP_THREAD_LIMIT':'1'}).stdout); os.remove(p)
    return r['nid'],out
with cf.ProcessPoolExecutor(2) as ex: res=dict(ex.map(one,R,chunksize=4))
json.dump(res,open(OUT,'w')); print(len(res))
