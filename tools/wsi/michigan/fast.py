"""Fast first view of the Michigan slides: one picture of about 3200 pixels for each slide, read from the matching level of the slide file.
Slides of other universities in the same collection (UCSF, Duke, Drexel, Western) are skipped: they are only shown live. Usage: fast.py OUT_FOLDER"""
import json,struct,io,sys,os,re,time,urllib.parse,urllib.request,concurrent.futures as cf
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
OUT=sys.argv[1]; M=json.load(open('data-wsi/michigan.json')); B=M['base'].rstrip('/'); W=3200
def get(u,a=None,b=None):
    q=urllib.request.Request(u,headers={'User-Agent':'Virtual Histology Atlas (free teaching site; hesham9770@gmail.com)',**({'Range':f'bytes={a}-{b}'} if a is not None else {})})
    for k in range(4):
        try:
            with urllib.request.urlopen(q,timeout=90) as r: return r.read()
        except Exception as e: err=e; time.sleep(3*(k+1))
    raise err
def one(x):
    f=f'{OUT}/{x["id"]}.webp'
    if os.path.exists(f): return x['id'],os.path.getsize(f),None
    try:
        h=get(B+urllib.parse.quote("/"+x["u"].lstrip("/"))).decode('utf-8','replace'); u=B+urllib.parse.quote(re.search(r'showImage\(\s*"[^"]+"\s*,\s*"([^"]+)"',h)[1]); H=get(u,0,262143)
        rd=lambda a,n:H[a:a+n] if a+n<=len(H) else get(u,a,a+n-1)
        off=struct.unpack('<Q',H[8:16])[0]; L=[]; SZ={3:(2,'H'),4:(4,'I'),13:(4,'I'),16:(8,'Q')}
        while off:
            n=struct.unpack('<Q',rd(off,8))[0]; b=rd(off+8,n*20+8); D={}
            for i in range(n): t,ty,c=struct.unpack('<HHQ',b[i*20:i*20+12]); D[t]=(ty,c,b[i*20+12:i*20+20])
            L.append(D); off=struct.unpack('<Q',b[n*20:n*20+8])[0]
        def val(D,t):
            ty,c,v=D[t]; z,q=SZ[ty]; d=v[:c*z] if c*z<=8 else rd(struct.unpack('<Q',v)[0],c*z); return struct.unpack(f'<{c}{q}',d)
        P=[(val(D,256)[0],val(D,257)[0],D) for D in L]; P=[p for p in P if max(p[:2])>=W] or P[:1]; w,hh,D=min(P,key=lambda p:p[0])
        tw,th=val(D,322)[0],val(D,323)[0]; O,N=val(D,324),val(D,325); im=Image.new('RGB',(w,hh),(255,255,255)); nx=-(-w//tw)
        order=sorted((k for k in range(len(O)) if N[k]),key=lambda k:O[k]); runs=[]
        for k in order:
            if runs and O[k]-runs[-1][2]<65536 and O[k]+N[k]-runs[-1][1]<8e6: runs[-1][0].append(k); runs[-1][2]=max(runs[-1][2],O[k]+N[k])
            else: runs.append([[k],O[k],O[k]+N[k]])
        for ks,a,e in runs:
            d=get(u,a,e-1)
            for k in ks: im.paste(Image.open(io.BytesIO(d[O[k]-a:O[k]-a+N[k]])).convert('RGB'),(k%nx*tw,k//nx*th))
        im.thumbnail((W,W),Image.LANCZOS); im.save(f+'.part','WEBP',quality=56,method=5); os.replace(f+'.part',f); return x['id'],os.path.getsize(f),None
    except Exception as e: return x['id'],0,f'{type(e).__name__}: {e}'[:150]
S=[x for x in M['slides'] if not re.match(r"/?(UCSF|Duke|Drexel|Western)",x["u"],re.I)]
with cf.ThreadPoolExecutor(4) as p: R=list(p.map(one,S))
print(len(S),'slides', sum(r[1] for r in R)/1e6,'MB; failed',[r for r in R if r[2]])
