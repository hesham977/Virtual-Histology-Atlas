import json,struct,requests,io,os,urllib.parse as up,sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
B='https://histologyslides.med.umich.edu'; S=requests.Session(); S.mount('https://',requests.adapters.HTTPAdapter(pool_maxsize=8,max_retries=3))
C={r['img'].lower():r for r in json.load(open('chk.json'))}; P=[x[0] for x in json.load(open('p1.json'))]
SZ={1:1,2:1,3:2,4:4,5:8,16:8,13:4}; F={1:'B',2:'B',3:'H',4:'I',16:'Q',13:'I'}
class R:
    def __init__(s,u): s.u=u; s.c={}
    def get(s,a,n):
        for (x,b) in s.c.items():
            if x<=a and a+n<=x+len(b): return b[a-x:a-x+n]
        m=max(n,32768); b=S.get(s.u,headers={'Range':f'bytes={a}-{a+m-1}'},timeout=90).content; s.c[a]=b; return b[:n]
def ifds(r):
    off,=struct.unpack('<Q',r.get(8,8)); out=[]
    while off and len(out)<20:
        n,=struct.unpack('<Q',r.get(off,8)); b=r.get(off+8,n*20+8); t={}
        for i in range(n):
            tg,ty,c=struct.unpack('<HHQ',b[i*20:i*20+12]); raw=b[i*20+12:i*20+20]; sz=SZ.get(ty,1)*c
            if ty in F: t[tg]=(ty,c,raw if sz<=8 else struct.unpack('<Q',raw)[0])
        out.append(t); off,=struct.unpack('<Q',b[n*20:n*20+8])
    return out
def val(r,t,k):
    ty,c,v=t[k]; n=SZ[ty]*c; b=v[:n] if isinstance(v,bytes) else r.get(v,n); return struct.unpack(f'<{c}{F[ty]}',b)
def one(k):
    f='th/'+str(P.index(k))+'.jpg'
    if os.path.exists(f): return k,None
    try:
        r=R(B+up.quote(C['/images/'+k]['img'])); L=ifds(r); w=[(val(r,t,256)[0],val(r,t,257)[0]) for t in L]
        j=min((i for i in range(len(L)) if max(w[i])>=500),key=lambda i:w[i][0],default=0); t=L[j]; W,H=w[j]; tw,th=val(r,t,322)[0],val(r,t,323)[0]; o=val(r,t,324); n=val(r,t,325); im=Image.new('RGB',(W,H),'white'); c=-(-W//tw)
        for i in range(len(o)):
            b=S.get(r.u,headers={'Range':f'bytes={o[i]}-{o[i]+n[i]-1}'},timeout=60).content; im.paste(Image.open(io.BytesIO(b)).convert('RGB'),((i%c)*tw,(i//c)*th))
        im.thumbnail((600,600)); im.save(f,quality=88); return k,(w[0],len(L))
    except Exception as e: return k,'ERR '+repr(e)[:150]
if __name__=='__main__':
    X=list(ThreadPoolExecutor(6).map(one,P)); print(sum(1 for x in X if isinstance(x[1],str)),[x for x in X if isinstance(x[1],str)][:6]); print(X[:3])
