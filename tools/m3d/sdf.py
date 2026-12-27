"""Enlarged models are drawn as distance fields and turned into meshes here (python3 build.py <model>)."""
import numpy as np,trimesh,fast_simplification as fs,gzip,json,os
from skimage.measure import marching_cubes
class Grid:
    def __init__(s,lo,hi,h): s.lo=np.array(lo,float); s.h=h; n=np.ceil((np.array(hi)-s.lo)/h).astype(int)+1; s.n=n; s.x,s.y,s.z=[a.astype(np.float32) for a in np.meshgrid(*[s.lo[i]+np.arange(n[i])*h for i in range(3)],indexing='ij',sparse=True)]
    def mesh(s,f,tris=20000,smooth=.6):
        f=np.broadcast_to(f,s.n).astype(np.float32); f=np.pad(f,1,constant_values=9.)
        if f.min()>=0: return None
        v,t,_,_=marching_cubes(f,0.); v=v*s.h+s.lo-s.h; t=t[:,::-1]
        if len(t)>tris: v,t=fs.simplify(v.astype(np.float32),t.astype(np.int64),1-tris/len(t),agg=4)
        m=trimesh.Trimesh(v,t,process=True)
        if m.volume<0: m.invert()
        return m
U=lambda *a: np.minimum.reduce(np.broadcast_arrays(*a)); I=lambda *a: np.maximum.reduce(np.broadcast_arrays(*a))
def sU(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def sI(a,b,k): return -sU(-a,-b,k)
def capsule(g,a,b,r0,r1=None):
    a,b=np.array(a,float),np.array(b,float); r1=r0 if r1 is None else r1; d=b-a; L=(d@d) or 1e-9; t=np.clip(((g.x-a[0])*d[0]+(g.y-a[1])*d[1]+(g.z-a[2])*d[2])/L,0,1); return np.sqrt((g.x-a[0]-t*d[0])**2+(g.y-a[1]-t*d[1])**2+(g.z-a[2]-t*d[2])**2)-(r0+(r1-r0)*t)
def ball(g,c,r): return np.sqrt((g.x-c[0])**2+(g.y-c[1])**2+(g.z-c[2])**2)-r
def noise(g,k,seed=0,oct=3):
    r=np.random.RandomState(seed); o=0
    for i in range(oct*2): a=r.normal(size=3); a/=np.linalg.norm(a); f=k*(1.6**(i//2)); o=o+np.sin((g.x*a[0]+g.y*a[1]+g.z*a[2])*f+r.uniform(0,6))/(1.6**(i//2))
    return o/3
def gyroid(g,k): return np.sin(g.x*k)*np.cos(g.y*k)+np.sin(g.y*k)*np.cos(g.z*k)+np.sin(g.z*k)*np.cos(g.x*k)
def tube(pts,r,n=10,k=8):   # smooth tube through points; r one number or one per point
    from scipy.interpolate import CubicSpline
    p=np.array(pts,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; u=np.linspace(0,s[-1],max(2,int(k*(len(p)-1))+1)); q=CubicSpline(s,p)(u) if len(p)>2 else np.stack([np.interp(u,s,p[:,i]) for i in range(3)],1); R=np.interp(u,s,np.broadcast_to(r,(len(p),)))
    T=np.gradient(q,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; N=np.cross(T[0],[0,0,1.] if abs(T[0][2])<.9 else [0,1.,0]); N/=np.linalg.norm(N); V=[]
    for i in range(len(q)): N=N-T[i]*(N@T[i]); N/=np.linalg.norm(N); B=np.cross(T[i],N); a=np.linspace(0,2*np.pi,n,endpoint=False); V.append(q[i]+R[i]*(np.cos(a)[:,None]*N+np.sin(a)[:,None]*B))
    V=np.vstack(V); F=[]; m=len(q)
    for i in range(m-1):
        for j in range(n): a,b=i*n+j,i*n+(j+1)%n; F+=[(a,b,a+n),(b,b+n,a+n)]
    c0,c1=len(V),len(V)+1; V=np.vstack([V,q[0],q[-1]])
    for j in range(n): F+=[(c0,(j+1)%n,j),(c1,(m-1)*n+j,(m-1)*n+(j+1)%n)]
    t=trimesh.Trimesh(V,np.array(F),process=False); 
    if t.volume<0: t.invert()
    return t
join=lambda L: trimesh.util.concatenate([m for m in L if m is not None])
def shade(m,angle=38):   # corner normals: sharp edges stay sharp
    m=trimesh.Trimesh(m.vertices,m.faces,process=True); s=trimesh.graph.smooth_shade(m,angle=np.radians(angle)); return np.array(s.vertices),np.array(s.faces),np.array(s.vertex_normals)
def pack(name,parts,out='/home/claude/w/Anatomy-Atlas/data-les'):
    """parts: [(id, mesh, anchors)]. Same streams as the skin maps: header, positions, normals, triangles."""
    S=[(i,)+shade(m) for i,m,_ in parts]; lo=np.min([v.min(0) for _,v,_,_ in S],0); hi=np.max([v.max(0) for _,v,_,_ in S],0); pos=[];nor=[];ib=bytearray();G=[]
    for i,V,F,N in S:
        Q=np.round((V-lo)/(hi-lo)*16383).astype(np.int32); Nq=np.round(np.nan_to_num(N)*127).astype(np.int32); c=V[F].mean(1); o=np.lexsort((c[:,0],np.round(c[:,2]/(hi-lo).max()*24),np.round(c[:,1]/(hi-lo).max()*24))); mp={}; nx=0
        # walk over neighbouring triangles so that most corners repeat a recent one
        adj=[[] for _ in F]; 
        for a,b in trimesh.Trimesh(V,F,process=False).face_adjacency: adj[a].append(b); adj[b].append(a)
        seen=np.zeros(len(F),bool); order=[]
        for s in o:
            if seen[s]: continue
            st=[s]; seen[s]=True
            while st:
                f=st.pop(); order.append(f)
                for q in adj[f]:
                    if not seen[q]: seen[q]=True; st.append(q)
        for t in F[order].tolist():
            for v in t:
                j=mp.get(v)
                if j is None: mp[v]=nx; pos.append(Q[v]); nor.append(Nq[v]); nx+=1; c_=0
                else: c_=nx-j
                while c_>127: ib.append((c_&127)|128); c_>>=7
                ib.append(c_)
        G.append([i,0,0,nx,len(F)])
    P=np.array(pos);Nn=np.array(nor); z=lambda A:(lambda D:((D<<1)^(D>>31)))(np.diff(A,axis=0,prepend=0).astype(np.int32)); a,b=z(P),z(Nn); H=json.dumps({'lo':lo.round(5).tolist(),'hi':hi.round(5).tolist(),'nv':len(P),'nt':int(sum(g[4] for g in G)),'g':G,'at':{i:np.round(np.array(q,float).reshape(-1,len(np.ravel(q)) if np.ndim(q)==1 else len(q[0])),3).tolist() for i,_,q in parts}},separators=(',',':')).encode(); H+=b' '*(-len(H)%4)
    R=len(H).to_bytes(4,'little')+H+b''.join((q&255).astype(np.uint8).T.tobytes()+(q>>8).astype(np.uint8).T.tobytes() for q in (a,b))+bytes(ib); f=f'{out}/model-{name}.bin.gz'; open(f,'wb').write(gzip.compress(R,9,mtime=0)); print(name,len(P),sum(g[4] for g in G),os.path.getsize(f))
