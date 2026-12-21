"""Analyse SecondLook notes: panel mask, chroma of the micrograph, OCR of question/answers per step."""
import sqlite3,re,sys,json,os,numpy as np,subprocess,concurrent.futures as cf,cv2
from PIL import Image
DB,MED,OUT=sys.argv[1:4]
c=sqlite3.connect(DB)
decks={r[0]:r[1].split('\x1f')[-1] for r in c.execute('select id,name from decks')}
rows=c.execute('select n.id,n.flds,c.did,c.due from notes n join cards c on c.nid=n.id order by c.did,c.due').fetchall()
def isblue(a): return (a[...,2]>100)&(a[...,0]<70)&(a[...,1]<70)
def panel(a):
    b=isblue(a).astype('uint8')*255
    b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(b)
    m=np.zeros(b.shape,bool)
    for i in range(1,n):
        if st[i,4]>0.03*b.size: m|=lab==i
    return m
def ocr(a,mask,tag):
    t=mask&~isblue(a)
    ys,xs=np.where(mask)
    if not len(ys): return ''
    y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    sub=np.where(t[y0:y1,x0:x1],0,255).astype('uint8')
    im=Image.fromarray(sub).resize(((x1-x0)*2,(y1-y0)*2),Image.LANCZOS)
    p=f'/tmp/ocr_{tag}.png'; im.save(p)
    out=subprocess.run(['tesseract',p,'-','--psm','6'],capture_output=True,text=True).stdout
    os.remove(p); return out
def one(r):
    nid,f,did,due=r
    fr=re.findall(r'src="([^"]+)"',f.split('\x1f')[0])
    A=[np.array(Image.open(MED+x).convert('RGB')) for x in fr]
    if len({a.shape for a in A})>1: return None
    P=panel(A[-1])|panel(A[0])
    mic=~P
    g=A[0].astype(int); br=g.mean(2); sel=mic&(br<225)&(br>20)
    ch=(g.max(2)-g.min(2))[sel]; chroma=float(ch.mean()) if ch.size>500 else 0.0
    steps=[]
    for k in range(1,len(A)):
        d=(np.abs(A[k].astype(int)-A[k-1].astype(int)).sum(2)>60)&P
        dd=cv2.dilate(d.astype('uint8'),np.ones((9,41),np.uint8))>0
        steps.append(ocr(A[k],dd&P,f'{nid}_{k}') if d.sum()>30 else '')
    q=ocr(A[0],P,f'{nid}_q'); full=ocr(A[-1],P,f'{nid}_f')
    terms=re.search(r'search terms:(.*?)</p>',f)
    ys,xs=np.where(mic)
    box=[int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1] if len(xs) else [0,0,A[0].shape[1],A[0].shape[0]]
    return dict(nid=nid,deck=decks[did],due=due,frames=fr,w=A[0].shape[1],h=A[0].shape[0],chroma=chroma,panel=float(P.mean()),mic=box,q=q,steps=steps,full=full,terms=terms.group(1).strip() if terms else '')
if __name__=='__main__':
    with cf.ProcessPoolExecutor(2) as ex: res=[x for x in ex.map(one,rows,chunksize=4) if x]
    json.dump(res,open(OUT,'w')); print(len(res))
