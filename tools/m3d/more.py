"""Models added in version ui55, first half. python3 more.py [names]; run in the main folder of the site."""
from kit import *
A=np.array; pi=np.pi

def cell():
    g=Grid((-12,-9.6,-9),(12,9.6,3.2),.14); x,y,z=g.x,g.y,g.z; B=ell(g,(0,0,0),(11.4,9,8.6))+.22*noise(g,.5,3); front=I(z-.02*x-.2,-(z-9)); cut=z-.2
    mem=I(B,-(B+.26),cut); cy=I(B+.26,z+.9); N=(-2.6,.9,-.6); n=ell(g,N,(3.5,3.3,3.2)); nenv=I(n,-(n+.2),z-.9); hole=-(n)
    q=rs(1); P=[A(N)+A((3.5,3.3,3.2))*(d/np.linalg.norm(d)) for d in q.normal(size=(150,3))]; P=[p for p in P if p[2]<.6]; pores=U(*[ball(g,p,.24) for p in P]); nenv=I(nenv,-pores)
    chrom=I(n+.35,z-.5,.35*noise(g,2.2,4)-.02); cy=I(cy,hole)
    rer=I(np.abs(((n+.18*np.sin(y*1.3+x))%1.05)-.52)-.12,n-3.2,-(n-.5),z-.15,-(x+2.2+.3*y),B+.8); ri=[A(p) for p in scatter(420,3,(-10,-6,-1.2),(-3,7,.25))]
    fr=lambda p:(np.sqrt((((p-A(N))/A((3.5,3.3,3.2)))**2).sum())-1)*3.2+.18*np.sin(p[1]*1.3+p[0]); ri=[p for p in ri if .5<fr(p)<3.3 and p[0]<-2.2-.3*p[1] and abs((fr(p)%1.05)-.52)<.24 and (p/A((11.4,9,8.6))@(p/A((11.4,9,8.6))))<.8]
    ser=I(np.abs(gyroid(g,1.9))-.28,ell(g,(4.8,-4.6,-.6),(3.2,2.1,1.1)),z-.2,B+.7)
    gol=[]; 
    for k in range(6): a=np.linspace(-1,1,20)*(1.05-.06*k); R=3.2+.55*k; c=A((1.7,1.6+0,-.1)); gol.append(tube([c+A((R*np.cos(t*.62+.35),R*np.sin(t*.62+.35),-.25)) for t in a],.17,8,2)); gol+= [sph(c+A((R*np.cos(s*.62*(1.05-.06*k)+.35),R*np.sin(s*.62*(1.05-.06*k)+.35),-.25)),.3,1) for s in (-1,1)]
    gol=join([trimesh.Trimesh(m.vertices*[1,1,1]+[0,0,0],m.faces) for m in gol]); gv=[sph((6.4+a,3.6+b,c),.28,2) for a,b,c in ((.9,.4,0),(1.5,-.4,-.2),(1.9,.6,.1),(1.2,1.2,0),(2.3,-.1,0))]
    M=[((-1,-5.6,-.2),(2.2,-6.1,-.2)),((4.7,-1.6,-.2),(6.8,-2.6,-.3)),((-7.6,-4.6,-.2),(-5.2,-5.6,-.2)),((7.6,.9,-.2),(9.4,1.6,-.3)),((-1.8,6.3,-.2),(1.4,6.9,-.2))]
    mo=U(*[capsule(g,a,b,.82) for a,b in M]); mi=I(mo,-(mo+.15),z-.1); cris=[]
    for a,b in M:
        a,b=A(a),A(b); d=b-a; L=np.linalg.norm(d); d/=L; e=np.cross((0,0,1),d); s=[]
        for k in range(int(L/.38)+2): c=a+d*(k*.38-.2); sg=1 if k%2 else -1; s.append(tube([c+e*sg*.62-A((0,0,.1)),c-e*sg*.28-A((0,0,.1))],.09,6,2))
        cris+=s
    cy=I(cy,-(mo+.02)) 
    lys=[sph(c,r,2) for c,r in (((3.4,-3.0,-.2),.62),((8.2,-1.0,-.3),.55),((-4.9,-7,-.3),.5))]; per=[sph(c,.45,2) for c in ((-.2,-4.1,-.2),(5.7,5.7,-.3),(-8.7,-2.6,-.3))]
    cen=[]; 
    for c,ax in (((2.4,4.6,.0),(1,0,0)),((3.3,5.6,.0),(0,1,0))):
        c,ax=A(c),A(ax,float); u=np.cross(ax,(0,0,1.)); v=np.cross(ax,u)
        for k in range(9): t=k*2*pi/9; cen.append(cyl(c+.42*(np.cos(t)*u+np.sin(t)*v)-ax*.6,c+.42*(np.cos(t)*u+np.sin(t)*v)+ax*.6,.11,6))
    q=rs(5); mt=[]
    for t in np.linspace(0,2*pi,15)[:-1]:
        e=A((np.cos(t)*9.3,np.sin(t)*7.2,-.5)); s=A((2.9,5.1,-.45));
        if min(np.hypot((s+(e-s)*w)[0]+2.6,(s+(e-s)*w)[1]-.9) for w in np.linspace(0,1,40))<4.0: continue
        m=(s+e)/2+A((0,0,-.3)); mt.append(tube([s,m+q.normal(size=3)*.25*A((1,1,.2)),e],.055,5,5))
    act=[tube([A((np.cos(t)*10.75,np.sin(t)*8.4,-.35-.2*(k%3))) for t in np.linspace(a,a+.8,8)],.06,5,2) for k,a in enumerate(np.linspace(0,2*pi,22)[:-1])]
    fil=[tube([A((r*np.cos(t)*1.12-2.4,r*np.sin(t)+.8,-.3)) for t in np.linspace(a,a+1.6,9)],.07,5,2) for r,a in ((4.4,-1.3),(4.7,-1.1),(5.0,-1.4),(4.5,1.4),(4.8,1.5))]
    lip=[sph(c,r,2) for c,r in (((-5.4,6.0,-.4),.75),((-6.6,5.0,-.4),.5),((-4.3,6.9,-.4),.45))]; gly=[sph(A((8.1,3.9,-.5))+p,.16,1) for p in q.normal(size=(34,3))*A((.55,.7,.2))]
    fre=[sph(p,.09,0) for p in scatter(170,8,(-8,-7,-.95),(9,7,-.7),lambda p:(p/A((10.4,8,8.6))@(p/A((10.4,8,8.6))))<.9 and fr(p)>.4)]
    save('cell',[('mem',g.mesh(mem,30000),(-9.4,-5.0,.2)),('cyto',g.mesh(cy,14000),(6.5,-5.9,-.9)),('nenv',g.mesh(nenv,30000),(-3.2,4.1,.6)),('chrom',g.mesh(chrom,16000),(-4.3,1.8,-.4)),('nol',sph((-1.8,-.1,-.1),.95,3,2),(-1.8,-.1,.85)),('rer',g.mesh(rer,30000),(-7.4,.4,-.1)),('rib',join([sph(p,.095,0) for p in ri]+fre),(3.7,-6.6,-.7)),('ser',g.mesh(ser,26000),(5.2,-4.6,.1)),('gol',gol,(5.6,2.4,-.1)),('ves',join(gv),(8.6,3.4,0)),('mito',join([g.mesh(mi,16000)]+cris),(.6,-5.8,.3)),('lys',join(lys),(3.4,-3.0,.4)),('per',join(per),(5.7,5.7,.2)),('cen',join(cen),(2.4,4.6,.5)),('mt',join(mt),(7.1,5.7,-.5)),('act',join(act),(10.5,-1.6,-.3)),('fil',join(fil),(1.4,-2.0,-.3)),('lip',join(lip),(-5.4,6.0,.3)),('gly',join(gly),(8.1,3.9,-.2))])

def mito():
    g=Grid((-11,-5.6,-5.4),(11,5.6,.3),.105); x,y,z=g.x,g.y,g.z; cut=z; bend=y-.035*(x*x-40)*.35; E=np.sqrt((np.maximum(np.abs(x)-5.6,0))**2+bend**2+z**2)-4.6
    pl=[]
    for i,c in enumerate(np.arange(-8.2,8.6,1.42)): s=1 if i%2 else -1; pl.append(I(np.abs(x-c-.18*np.sin(bend*1.2+i))-.33,-(s*bend+2.0+.5*np.sin(i*2.1))))
    pl=U(*pl); Mx=I(E+.95,-pl); inn=I(Mx-.17,-Mx,cut); om=I(E,-(E+.2),cut); ims=I(E+.2,-(Mx-.17),cut+.12); mat=I(Mx,cut+.1)
    q=rs(2); at=[]
    def f(p): return p
    pts=[]
    for i,c in enumerate(np.arange(-8.2,8.6,1.42)):
        s=1 if i%2 else -1
        for yy in np.arange(-2.6,2.9,.62):
            for e in (-1,1): 
                xx=c+.18*np.sin(yy*1.2+i)+e*.33; b=s*yy
                if b>-1.5+.5*0 and abs(yy)<3.2*np.sqrt(max(0,1-(max(abs(xx)-5.6,0)/3.65)**2)): pts.append((xx,yy+.035*(xx*xx-40)*.35,e))
    for a,b,e in pts: at+= [cyl((a,b,-.04),(a+e*.22,b,-.04),.035,5),sph((a+e*.3,b,-.04),.11,1)]
    dna=[tube([A((cx+.55*np.cos(t)+.16*np.cos(5*t),cy+.42*np.sin(t)+.14*np.sin(4*t),.02)) for t in np.linspace(0,2*pi,40)],.045,5,2) for cx,cy in ((-6.75,-.9),(1.72,.55),(7.45,.6))]
    ok=lambda p:True; rb=[sph(p,.095,1) for p in ((-3.9,.4,0),(-3.95,-.3,0),(-1.05,1.3,0),(-1.1,-.6,0),(4.6,-1.5,0),(4.55,.2,0),(4.6,1.2,0),(-6.8,.9,0),(7.4,-.9,0))]; gr=[sph(p,.17,2) for p in ((-3.95,1.4,0),(1.75,-1.4,0),(4.5,2.2,0),(-1.1,.4,0))]
    por=[ring((a,.035*(a*a-40)*.35+s*4.52,-.7),.2,.09,(0,1,0),16,6) for a in (-4.6,-1.4,2.2,5.0) for s in (1,-1)]
    save('mito',[('om',g.mesh(om,40000),(-2.6,4.0,.05)),('ims',g.mesh(ims,60000),(3.3,-4.65,0)),('im',g.mesh(inn,90000),(0,-3.95,.05)),('cri',None,(0,0,0)),('mat',g.mesh(mat,70000),(8.6,.3,0)),('atp',join(at),(2.4,2.2,.05)),('dna',join(dna),(1.72,.9,.05)),('rib',join(rb),(4.6,-1.5,.1)),('gran',join(gr),(-3.95,1.4,.15)),('por',join(por),(5.0,3.7,-.4))])

def cilium():
    H=13; P=[]; Aa=[];Bb=[];dy=[];nx=[];sp=[]
    for k in range(9):
        t=k*2*pi/9+pi/2; r=4.; c=A((np.cos(t),0,np.sin(t))); T=A((-np.sin(t),0,np.cos(t))); a=c*r-T*.42; b=c*(r+.18)+T*.42; top=H+.9
        Aa.append(cyl(a,a+A((0,top,0)),.5,12)); Bb.append(cyl(b,b+A((0,top-.5,0)),.42,12))
        t2=(k-1)*2*pi/9+pi/2; n=A((np.cos(t2),0,np.sin(t2)))*4.05+A((-np.sin(t2),0,np.cos(t2)))*.8
        for yy in np.arange(.6,H+.6,.95):
            u=A((0,yy,0)); dy+=[tube([a+u-T*.4+c*.25,a+u-T*.95+c*.5,a+u-T*1.15+c*.2],.11,6,3),tube([a+u-T*.4-c*.2,a+u-T*.95-c*.05,a+u-T*1.1-c*.4],.11,6,3)]; sp+= [cyl(a+u-c*.45,c*1.75+u,.08,5),sph(c*1.7+u,.18,1)]
            if yy%1.9<.95: nx.append(tube([a+u+A((0,.45,0)),(a+n)/2+u+A((0,.45,0))-c*.0,n+u+A((0,.45,0))],.055,5,3))
    cp=[cyl((s*.62,.3,0),(s*.62,H+1.3,0),.5,12) for s in (-1,1)]; sh=[ring((0,yy,0),1.32,.07,(0,1,0),32,5) for yy in np.arange(.5,H+1,.65)]
    g=Grid((-9,-.5,-9),(9,12.4,9),.16); x,y,z=g.x,g.y,g.z; r=np.sqrt(x*x+z*z); w=I(np.abs(r-5.55)-.13,y-(9.6-.0*x),-(y+.1),-(I(z-1.2*0-.8,-(y-2.4)))); fl=sU(I(np.abs(y+.05)-.13,5.7-r,r-8.8),I(np.abs(r-5.55)-.13,y-.8,-(y+.1)),.35); fl=I(fl,-(I(z-.8,x-20))) if 0 else fl; mem=U(w,fl)
    tr=[]
    for k in range(9):
        t=k*2*pi/9+pi/2; c=A((np.cos(t),0,np.sin(t))); T=A((-np.sin(t),0,np.cos(t)))
        for d,rr in ((-.72,3.65),(0,3.95),(.72,4.25)): b=c*rr+T*d*.95; tr.append(cyl(b+A((0,-7.6,0)),b+A((0,-.25,0)),.4,10))
    pl=brick((0,0,0),(1.6,.12,1.6)); pl=trimesh.creation.cylinder(2.6,.25,sections=32); pl.apply_transform(trimesh.geometry.align_vectors([0,0,1],[0,1,0])); pl.apply_translation((0,-.1,0))
    root=[tube([A((.7*np.cos(t),-7.6,.7*np.sin(t))),A((.5*np.cos(t),-10.5,.5*np.sin(t)))],.38,8,2) for t in np.linspace(0,2*pi,7)[:-1]]; band=[ring((0,yy,0),1.05,.1,(0,1,0),28,5) for yy in np.arange(-10.2,-7.6,.5)]
    foot=tube([(4.6,-3.8,0),(6,-3.7,0),(7.4,-3.4,0)],[.55,.4,.2],10,5)
    for L in (dy,nx,sp): pass
    save('cilium',[('a',join(Aa),(-.42*0+.4,13.9,3.95)),('b',join(Bb),(3.2,13.4,2.7)),('cp',join(cp),(.62,14.3,.3)),('sh',join(sh),(-1.2,13.5,.5)),('dyn',join(dy),(-3.6,12.6,2.9)),('nex',join(nx),(4.2,11.2,.9)),('sp',join(sp),(2.5,13.1,-1)),('mem',g.mesh(mem,30000),(-5.2,6.2,2.2)),('pl',pl,(1.9,-.1,1.8)),('bb',join(tr),(-1.3,-4.6,4.2)),('root',join(root+band),(0,-9.3,1.05)),('foot',foot,(6.4,-3.6,.4))])

def junction():
    g=Grid((-9.5,-10,-5),(9.5,6.6,.25),.12); x,y,z=g.x,g.y,g.z; wv=.35*np.sin(y*1.1)*np.clip(-(y-1.2)/3,0,1)*np.clip((y+9)/2,0,1)
    pin=np.exp(-((y-2.95)/.55)**2)*.30; gp=np.exp(-((y+5.0)/.7)**2)*.22; gap=.36-pin-gp; X=x-wv
    top=y-4; body=I(top,-(y+8.6),z)
    cl=I(body,X+gap,-(x+9)); cr=I(body,-X+gap,x-9)
    m=lambda c:I(c,-(c+.16),z-.02)
    ml=I(I(X+gap,-(X+gap+.17)),top,-(y+8.6),z,-(x+9)); mr=I(I(-X+gap,-(-X+gap+.17)),top,-(y+8.6),z,x-9); mt=I(np.abs(y-3.92)-.09,np.abs(x)-9,gap-np.abs(X),z); mb=I(np.abs(y+8.52)-.09,np.abs(x)-9,gap-np.abs(X),z); mem=U(ml,mr,mt,mb)
    cy=U(I(cl+.17,-(y+8.43),y-3.8),I(cr+.17,-(y+8.43),y-3.8)); cy=I(cy,z+.12)
    P=[(a,c) for i,a in enumerate(np.arange(-8.4,8.5,.84)) for c in np.arange(-.32-(i%2)*.36,-4.8,-.76) if abs(a)>.5]; mv=[]; co=[]
    for a,c in P: 
        cutf=c>-.75; h=6.1+.12*np.sin(a*3+c); mv.append(tube([(a,3.9,c),(a,h,c),(a,h+.22,c)],[.27,.27,.1],9,2))
    for a,c in P[::1]:
        if c>-.75: co+= [cyl((a+d,2.75,c+.30),(a+d,5.95,c+.30),.035,4) for d in (-.1,0,.1)]
    q=rs(3); gly=[tube([(a,6.2,c),(a+q.normal()*.2,6.6,c+q.normal()*.1),(a+q.normal()*.35,7.0+q.rand()*.3,c)],.03,4,3) for a,c in P if c>-2.2 for _ in range(3)]
    tw=[tube([(s*(1+.0*k)*b,2.7+.05*k,-.02),(s*b+s*3.4,2.75+.1*np.sin(k),-.02),(s*8.8,2.6+.08*k,-.02)],.05,5,4) for s in (-1,1) for k,b in enumerate((.6,.7,.8,.9))]
    zo=[tube([(.0+dx,yy+.06*np.sin(c*4+i),c) for c in np.linspace(.02,-4.9,18)],.09,6,1) for i,yy in enumerate((2.55,2.78,3.0,3.22,3.42)) for dx in (0,)]
    zo+= [tube([(0,2.5+.9*((k%2)),-.35*k),(0,3.4-.9*((k%2)),-.35*k-.33)],.07,5,1) for k in range(14)]
    zay=.9; wz=float(.35*np.sin(zay*1.1)*np.clip(-(zay-1.2)/3,0,1)); cad=[cyl((wz-.36,zay+dy,c),(wz+.36,zay+dy,c),.045,5) for dy in (-.4,-.2,0,.2,.4) for c in np.arange(0,-4.9,-.3)]
    belt=[tube([(wz+s*(.75+.1*i),zay-.35+.17*i,c) for c in (0.02,-2.4,-4.9)],.075,6,4) for s in (-1,1) for i in range(5)]
    dcy=-2.3; wd=float(.35*np.sin(dcy*1.1)); dp=[]; 
    for s in (-1,1): m_=trimesh.creation.cylinder(1.05,.2,sections=28); m_.apply_transform(trimesh.geometry.align_vectors([0,0,1],[1,0,0])); m_.apply_translation((wd+s*.62,dcy,-1.0)); dp.append(m_)
    dcad=[cyl((wd-.4,dcy+a,-1+b),(wd+.4,dcy+a,-1+b),.045,5) for a in np.arange(-.75,.8,.25) for b in np.arange(-.5,1.05,.25)]
    ker=[tube([(wd+s*4.6,dcy+1.6-.32*i+.3*np.sin(i),-.3),(wd+s*1.6,dcy+.7-.14*i,-.35),(wd+s*.8,dcy+.35-.07*i,-.4),(wd+s*1.5,dcy-.3-.1*i,-.35),(wd+s*4.4,dcy-1.2-.25*i,-.3)],.055,5,6) for s in (-1,1) for i in range(6)]
    gy=-5.0; wg=float(.35*np.sin(gy*1.1)); con=[]
    for a in np.arange(-.75,.8,.25):
        for b in np.arange(0,-2.2,-.27): con.append(cyl((wg-.38,gy+a,b),(wg+.38,gy+a,b),.085,7))
    bl=I(np.abs(y+9.15+.04*np.sin(x*2))-.13,np.abs(x)-9,z); hd=[brick((a,-8.32,-.9),(.62,.12,.6)) for a in (-7,-4.3,-1.7,1.8,4.4,7.1)]; an=[cyl((a+d,-8.6,-.35),(a+d*1.1,-9.1,-.35),.04,5) for a in (-7,-4.3,-1.7,1.8,4.4,7.1) for d in np.linspace(-.5,.5,6)]
    hk=[tube([(a+d,-8.2,-.3),(a+d*2,-7.3,-.3),(a+d*3.2,-6.3,-.3)],.045,5,4) for a in (-7,-4.3,-1.7,1.8,4.4,7.1) for d in (-.35,-.1,.15,.35)]
    save('junction',[('mv',join(mv),(-5.9,5.3,.1)),('act',join(co),(5.0,4.6,.0)),('gly',join(gly),(3.3,6.9,-.3)),('tw',join(tw),(5.6,2.75,.05)),('mem',g.mesh(mem,50000),(-.75,-6.8,.05)),('cy',g.mesh(cy,9000),(-6.4,-.4,-.1)),('zo',join(zo),(0,3.05,.1)),('za',join(cad+belt),(wz+.95,zay,.08)),('des',join(dp+dcad),(wd+.65,dcy,-.1)),('ker',join(ker+hk),(wd-3.2,dcy+1.1,-.2)),('gj',join(con),(wg,gy,.1)),('hd',join(hd+an),(4.4,-8.35,-.2)),('bl',g.mesh(bl,5000),(-6,-9.15,.05))])

def epith():
    g=None; O={k:[] for k in ('sq','cu','co','ps','st','tr','gob','cil','nuc','bm','ct')}; q=rs(4)
    def slab(cx,cz): O['bm'].append(brick((cx,-.06,cz),(3.5,.07,2.6))); O['ct'].append(brick((cx,-.85,cz),(3.5,.7,2.6)))
    def cel(L,cx,cz,h,w=.98,d=.98,y0=.04,r=.12):
        m=trimesh.creation.box(extents=(w,h,d)); m=m.subdivide().subdivide(); v=m.vertices; e=A((w,h,d))/2; c=np.sign(v)*np.maximum(np.abs(v)-(e-r),0); L.append(trimesh.Trimesh(np.where(np.linalg.norm(c,axis=1)[:,None]>r,np.sign(v)*np.minimum(np.abs(v),e-r)+c/np.maximum(np.linalg.norm(c,axis=1),1e-9)[:,None]*r,v)+A((cx,y0+h/2,cz)),m.faces,process=False))
    C=dict(sq=(-8.4,0),cu=(0,0),co=(8.4,0),ps=(-8.4,-8.2),st=(0,-8.2),tr=(8.4,-8.2)); X=np.arange(-3,3.1,1.); Z=np.arange(-2.05,2.1,1.02)
    for k,(cx,cz) in C.items(): slab(cx,cz)
    cx,cz=C['sq']
    for a in np.arange(-2.6,2.7,1.74):
        for b in np.arange(-1.72,1.8,1.72): O['sq'].append(sph((cx+a,.13,cz+b),(.86,.14,.86),3)); O['nuc'].append(sph((cx+a,.27,cz+b),(.3,.12,.24),2))
    cx,cz=C['cu']
    for a in X:
        for b in Z: cel(O['cu'],cx+a,cz+b,1.05); 
        O['nuc'].append(sph((cx+a,.55,cz+2.52),(.27,.27,.12),2))
    cx,cz=C['co']
    for i,a in enumerate(np.arange(-3.1,3.2,.78)):
        for j,b in enumerate(np.arange(-2.2,2.3,.78)): cel(O['gob'] if (i,j) in ((2,5),(6,5),(4,2),(1,1),(7,3)) else O['co'],cx+a,cz+b,2.7,.76,.76)
        O['nuc'].append(sph((cx+a,.8,cz+2.5),(.19,.42,.1),2))
    cx,cz=C['ps']
    for i,a in enumerate(np.arange(-3.1,3.2,.62)):
        for j,b in enumerate(np.arange(-2.25,2.3,.64)):
            tall=(i*2+j)%3!=0; h=2.9 if tall else 1.25; gb=(i,j) in ((3,7),(8,7),(5,3),(1,4))
            cel(O['gob'] if gb else O['ps'],cx+a,cz+b,h,.6,.62)
            if tall and not gb: O['cil']+= [tube([(cx+a+d,2.9,cz+b+e),(cx+a+d+.05,3.3,cz+b+e),(cx+a+d+.18,3.62,cz+b+e)],.028,4,2) for d in (-.18,0,.18) for e in (-.18,0,.18)]
        O['nuc'].append(sph((cx+a,(1.75,.55,1.15)[i%3],cz+2.56),(.16,.27,.09),2))
    cx,cz=C['st']; y0=.04
    for r,(h,w) in enumerate(((.75,.62),(.7,.82),(.58,.95),(.42,1.2),(.26,1.5),(.16,1.9),(.13,2.1))):
        n=int(6.9/w); 
        for a in (np.arange(n)-(n-1)/2)*6.9/n:
            m_=int(5.1/w)
            for b in (np.arange(m_)-(m_-1)/2)*5.1/m_: cel(O['st'],cx+a,cz+b,h,6.9/n-.03,5.1/m_-.03,y0,min(.12,h*.4))
            O['nuc'].append(sph((cx+a,y0+h/2,cz+2.56),(min(.3,.2+.04*r),max(.05,h*.3),.09),2))
        y0+=h+.02
    cx,cz=C['tr']; y0=.04
    for r,(h,w) in enumerate(((.62,.62),(.72,.72),(.78,.86),(1.05,1.36))):
        n=int(6.9/w); m_=int(5.1/w)
        for a in (np.arange(n)-(n-1)/2)*6.9/n:
            for b in (np.arange(m_)-(m_-1)/2)*5.1/m_:
                cel(O['tr'],cx+a,cz+b,h,6.9/n-.03,5.1/m_-.03,y0,.14 if r<3 else .3)
            O['nuc'].append(sph((cx+a,y0+h*.5,cz+2.56),(.22,.2,.09),2))
            if r==3: O['nuc'].append(sph((cx+a+.35,y0+h*.5,cz+2.56),(.2,.18,.09),2))
        y0+=h+.02
    AT=dict(sq=(-8.4,.27,1.7),cu=(1,1.05,1.5),co=(9.2,2.7,1.2),ps=(-9.4,2.9,-6.0),st=(-1,3.1,-6.4),tr=(8.4,3.2,-6.6),gob=(5.1+1.56,1.9,2.6),cil=(-7,3.5,-6.2),nuc=(-2,.55,2.65),bm=(2.5,-.06,2.6),ct=(-7.5,-.9,2.6))
    AT['gob']=(8.4-3.1+2*.78,1.9,2.65)
    save('epith',[(k,join(v),AT[k]) for k,v in O.items()])

def glands():
    O={k:[] for k in ('surf','duct','stu','sco','sbt','sac','sba','ctu','cac','cta')}; Y=5.6
    g=Grid((-17,Y-.1,-2.6),(17,Y+.9,2.6),.12); X=[-15,-11,-7,-3.2,.8,5.2,9.6,14]; op=U(*[np.sqrt((g.x-a)**2+g.z**2)-.38 for a in X]); O['surf']=[g.mesh(I(box(g,(0,Y+.35,0),(16.8,.36,2.4),.1),-op),16000)]
    ac=lambda c,r=.62:sph(c,(r,r*1.08,r),3); T=lambda P,r=.42:tube(P,r,14,8)
    x=X[0]; O['stu']=[T([(x,Y,0),(x+.05,3,0),(x,-.2,0),(x+.02,-.55,0)],[.42,.42,.46,.2])]
    x=X[1]; O['duct'].append(T([(x,Y,0),(x+.1,3.4,0),(x,1.6,0)],.34)); q=rs(6); P=[(x,1.6,0)]; 
    for t in np.linspace(0,4.4*2*pi,60): P.append((x+1.15*np.cos(t+pi/2)*(1-.0*t),.9-t*.12+.35*np.sin(t*.5),.75*np.sin(t+pi/2)*np.cos(t*.23)-.2))
    O['sco']=[tube(P[1:],.36,12,2)]; O['duct'].append(T([(x,1.6,0),P[1]],.34))
    x=X[2]; O['duct'].append(T([(x,Y,0),(x,3.6,0)],.42)); O['sbt']=[T([(x,3.7,0),(x+a*.5,2.4,b*.4),(x+a,.4,b),(x+a*1.05,-.4,b)],[.42,.42,.44,.22]) for a,b in ((-1.15,.2),(0,.9),(1.15,.1),(0,-.9))]
    x=X[3]; O['duct'].append(T([(x,Y,0),(x,3.4,0)],.3)); O['sac']=[ac((x,2.6,0),1.05)]
    x=X[4]; O['duct'].append(T([(x,Y,0),(x,3.2,0)],.42)); O['sba']=[ac((x+a,b,c),.85) for a,b,c in ((-1.05,2.7,0),(1.05,2.7,0),(0,2.0,.8),(0,2.0,-.8),(-.7,1.3,0),(.7,1.3,0))]
    def tree(x,ends):
        O['duct'].append(T([(x,Y,0),(x,3.6,0)],.45)); R=[]
        for s in (-1,1):
            O['duct'].append(T([(x,3.7,0),(x+s*.8,2.9,0),(x+s*1.15,2.0,0)],.34))
            for e,c in ((-.62,.35),(.62,-.35)): p=(x+s*1.15+e*.8,1.0,c); O['duct'].append(T([(x+s*1.15,2.0,0),(x+s*1.15+e*.5,1.5,c*.6),p],.25)); R.append((p,e,c))
        return R
    for p,e,c in tree(X[5],0): O['ctu']+=[T([p,(p[0]+d*.25,p[1]-1.2,p[2]+f*.3),(p[0]+d*.4,p[1]-2.9,p[2]+f*.7),(p[0]+d*.4,p[1]-3.2,p[2]+f*.7)],[.25,.3,.32,.15]) for d,f in ((-.8,.6),(.8,-.6))]
    for p,e,c in tree(X[6],0): O['cac']+=[ac((p[0]+a,p[1]+b,p[2]+d),.46) for a,b,d in ((-.42,-.3,0),(.42,-.3,0),(0,-.55,.42),(0,-.55,-.42),(0,-1.0,0))]
    for p,e,c in tree(X[7],0):
        O['cta']+=[T([p,(p[0]+d*.3,p[1]-.8,p[2]+f*.3),(p[0]+d*.38,p[1]-1.7,p[2]+f*.45)],.24) for d,f in ((-.8,.6),(.8,-.6))]; O['cta']+=[ac((p[0]+d*.38+a,p[1]-1.95+b,p[2]+f*.45),.42) for d,f in ((-.8,.6),(.8,-.6)) for a,b in ((-.28,0),(.28,0),(0,-.45))]
    AT=dict(surf=(-13,6.3,.8),duct=(5.2,4.6,.45),stu=(-15,1.5,.45),sco=(-11,0,1),sbt=(-7,1.5,1.2),sac=(-3.2,2.6,1.05),sba=(.8,2,1.6),ctu=(4.1,-1.5,1),cac=(9.6-1.15,.1,1),cta=(14.9,-1,1))
    save('glands',[(k,join(v),AT[k]) for k,v in O.items()])

if __name__=='__main__':
    for n in sys.argv[1:] or ['cell','mito','cilium','junction','epith','glands']: globals()[n]()
