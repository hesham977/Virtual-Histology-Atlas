"""Small shapes shared by the models of more.py and more2.py."""
from sdf import *
import sys
rs=np.random.RandomState
def ell(g,c,r): return (np.sqrt(((g.x-c[0])/r[0])**2+((g.y-c[1])/r[1])**2+((g.z-c[2])/r[2])**2)-1)*min(r)
def box(g,c,h,k=.2):
    q=[np.abs(a-b)-(e-k) for a,b,e in zip((g.x,g.y,g.z),c,h)]; return np.sqrt(sum(np.maximum(a,0)**2 for a in q))+np.minimum(np.maximum(np.maximum(q[0],q[1]),q[2]),0)-k
def sph(c,r,n=2,seed=None):
    m=trimesh.creation.icosphere(n); v=m.vertices.copy(); r=np.array(r if np.ndim(r) else (r,r,r),float)
    if seed is not None: q=rs(seed); a=q.normal(size=(3,3)); v*=1+.09*np.sin(v@a[0]*2+q.rand()*6)[:,None]+.07*np.sin(v@a[1]*3)[:,None]
    return trimesh.Trimesh(v*r+np.array(c),m.faces,process=False)
def turn(m,ax,deg,c=(0,0,0)): m=m.copy(); m.apply_transform(trimesh.transformations.rotation_matrix(np.radians(deg),ax,c)); return m
def cyl(a,b,r,n=14): return tube([a,b],r,n,1)
def brick(c,h):
    m=trimesh.creation.box(extents=np.array(h)*2.); m.apply_translation(c); return m
def ring(c,R,r,ax=(0,1,0),n=48,k=8,a0=0,a1=360):
    a=np.radians(np.linspace(a0,a1,n)); ax=np.array(ax,float); ax/=np.linalg.norm(ax); u=np.cross(ax,[0,0,1.] if abs(ax[2])<.9 else [1.,0,0]); u/=np.linalg.norm(u); v=np.cross(ax,u); return tube([np.array(c)+R*(np.cos(t)*u+np.sin(t)*v) for t in a],r,k,1)
def scatter(n,seed,lo,hi,ok=lambda p:True,gap=0,tries=40000):
    q=rs(seed); L=[]; lo=np.array(lo,float); hi=np.array(hi,float)
    for _ in range(tries):
        if len(L)>=n: break
        p=lo+(hi-lo)*q.rand(3)
        if ok(p) and all(np.sum((p-o)**2)>gap*gap for o in L): L.append(p)
    return L
def coil(a,b,R,turns,r,n=10,k=16,h0=0):
    a,b=np.array(a,float),np.array(b,float); d=b-a; L=np.linalg.norm(d); d/=L; u=np.cross(d,[0,0,1.] if abs(d[2])<.9 else [1.,0,0]); u/=np.linalg.norm(u); v=np.cross(d,u); t=np.linspace(0,1,int(turns*k)+1); return tube([a+d*L*s+R*(np.cos(h0+s*turns*2*np.pi)*u+np.sin(h0+s*turns*2*np.pi)*v) for s in t],r,n,1)
def save(name,parts,out='data-m3d'):
    P=[(i,m,at) for i,m,at in parts if m is not None and len(m.faces)]; miss=[i for i,m,_ in parts if m is None or not len(m.faces)]
    P=[(i,m,at if np.size(at) else tuple(m.vertices[np.argmax(m.vertices@np.array((.05,.3,1.)))])) for i,m,at in P]   # no point given: the foremost corner
    pack(name,P,out)
    if miss: print('   empty:',miss)
