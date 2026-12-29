import json,re,urllib.parse as up,requests,struct,io
from concurrent.futures import ThreadPoolExecutor
B='https://histologyslides.med.umich.edu'; S=requests.Session(); S.mount('https://',requests.adapters.HTTPAdapter(pool_maxsize=8,max_retries=2))
U=sorted({up.unquote(u) for _,u,_ in json.load(open('links.json')) if 'histologyslides' in u and '.htm' in u.lower()})
def f(u):
    o=dict(u=u[len(B):])
    try:
        r=S.get(up.quote(u,safe=':/'),timeout=40); o['s']=r.status_code; m=re.search(r'showImage\("[^"]+",\s*"([^"]+)"',r.text); o['img']=m and m[1]; o['xf']=r.headers.get('X-Frame-Options')
        if m:
            q=S.get(B+up.quote(m[1]),headers={'Range':'bytes=0-65535'},timeout=60); b=q.content; o['z']=q.status_code; o['size']=q.headers.get('content-range','').split('/')[-1]
            if b[:4]==b'II+\0':
                off,=struct.unpack('<Q',b[8:16]); 
                if off<65000:
                    n,=struct.unpack('<Q',b[off:off+8])
                    for i in range(n):
                        t,ty,c,v=struct.unpack('<HHQQ',b[off+8+i*20:off+28+i*20])
                        if t in(256,257,322,324): o[{256:'w',257:'h',322:'tw',324:'to'}[t]]=v
    except Exception as e: o['e']=str(e)[:80]
    return o
R=list(ThreadPoolExecutor(5).map(f,U)); json.dump(R,open('chk.json','w'))
import collections; print(len(R),collections.Counter((r.get('s'),r.get('z'),bool(r.get('img')),r.get('xf')) for r in R)); print([r for r in R if r.get('z')!=206][:12]); print(R[5])
