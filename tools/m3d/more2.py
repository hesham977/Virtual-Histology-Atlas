"""Models added in version ui55, second part (bone, muscle, nerve, vessels). python3 more2.py [names]"""
from kit import *
A=np.array; pi=np.pi
def disk(c,r,h,ax=(1,0,0),n=28): m=trimesh.creation.cylinder(r,h,sections=n); m.apply_transform(trimesh.geometry.align_vectors([0,0,1],ax)); m.apply_translation(c); return m

def osteon():
    g=Grid((-12,-8,-8),(12,9.2,.3),.13); x,y,z=g.x,g.y,g.z; OS=[(-6.1,-2.1,2.9,6.0),(.2,-2.6,3.0,9.0),(6.2,-2.2,2.85,6.0),(-3,-6.6,2.6,6.0),(3.4,-6.7,2.6,6.0)]; cut=z
    blk=I(np.abs(x)-10.4,y-6,-(y+7.8),cut,-(z+7.9)); out=9.3; peri=None
    D=[np.sqrt((x-a)**2+(z-b)**2) for a,b,_,_ in OS]; osu=U(*[d-r for d,(a,b,r,t) in zip(D,OS)])
    marrow=I(x+10.4-20.8*0,9)*0+9.
    L1=[];L2=[];cem=[];
    for d,(a,b,r,t) in zip(D,OS):
        s=I(d-r,-(d-.62),y-t,-(y+7.8),cut); w=(d-.62)%.76; L1.append(I(s,w-.42)); L2.append(I(s,-(w-.38))); cem.append(I(np.abs(d-r)-.07,y-t-.02,-(y+7.8),cut))
    inter=I(blk,-(osu-.05)); sect=I(inter,-(x-7.9)-0*y) ; ocl=I(blk,-(x-8.6)); inter=I(inter,x-8.6); ocl1=I(ocl,-(osu-.05),((x-8.6)%.6)-.34); ocl2=I(ocl,-(osu-.05),-(((x-8.6)%.6)-.30))
    per=I(np.abs(x-10.95)-.42,y-7.6,-(y+7.8),cut,-(z+7.9)); perc=I(np.abs(x-10.48)-.12,y-6.8,-(y+7.8),cut,-(z+7.9))
    q=rs(1); lac=[];can=[]
    for a,b,r,t in OS:
        for rr in np.arange(1.0,r-.2,.76):
            n=int(5+rr*3.2)
            for k in range(n):
                th=k*2*pi/n+q.rand()*.4; c=A((a+rr*np.cos(th),t+.02,b+rr*np.sin(th)))
                if c[2]>-.15: continue
                m=sph((0,0,0),(.2,.09,.1),1); m=turn(m,(0,1,0),90-np.degrees(th)); m.apply_translation(c); lac.append(m)
                for s in (-.36,.36):
                    for w in (-.13,0,.13): can.append(cyl(c,(a+(rr+s)*np.cos(th+w/rr),t+.03,b+(rr+s)*np.sin(th+w/rr)),.018,4))
            if b+rr>0 or 1:
                h=np.sqrt(max(rr*rr-b*b,0))
                if h>0:
                    for sx in (-1,1):
                        for yy in np.arange(-7.2,t-.4,1.15): c=A((a+sx*h,yy+q.rand()*.5,.03)); lac.append(sph(c,(.09,.2,.07),1)); can+=[cyl(c,c+A((e,w,0)),.018,4) for e in (-.36,.36) for w in (-.12,0,.12)]
    V=[];Vv=[];N=[]
    for a,b,r,t in OS: V.append(cyl((a-.18,-7.8,b),(a-.18,t+1.0,b),.17,10)); Vv.append(cyl((a+.2,-7.8,b+.1),(a+.2,t+1.0,b+.1),.21,10)); N.append(cyl((a,-7.8,b+.3),(a,t+.8,b+.3),.09,8))
    vol=[tube([(-6.1,-1.2,-2.0),(-3,-1.0,-1.6),(.2,-1.4,-2.4)],.2,10,6),tube([(.2,1.6,-2.4),(3.2,1.4,-1.8),(6.2,1.7,-2.2),(8.6,1.9,-2.1),(11.6,2.0,-1.9)],.2,10,6)]
    can0=U(capsule(g,(-6.1,-1.2,-2.05),(.2,-1.4,-2.5),.42),capsule(g,(.2,1.6,-2.5),(11.8,2,-2),.42)); L1=[I(f,-can0) for f in L1]; L2=[I(f,-can0) for f in L2]; inter=I(inter,-can0)
    sh=[cyl((10.9,yy,zz),(9.0,yy-.5,zz+.1),.05,5) for yy in np.arange(-6.5,6,1.1) for zz in (-.02,-1.5,-3)]
    en=I(np.abs(x+10.45)-.07,y-6,-(y+7.8),cut,-(z+7.9)); tr=I(np.abs(gyroid(g,1.05))-.42,box(g,(-11.4+.0,-1,-3.8),(1.0,6.6,3.8),.2),cut)
    save('osteon',[('l1',g.mesh(U(*L1),60000),(1.9,9.0,-4.0)),('l2',g.mesh(U(*L2),60000),(-.9,9.0,-4.4)),('cem',g.mesh(U(*cem),24000),(-2.55,8.2,-1.4)),('inter',g.mesh(inter,30000),(-3.0,6.0,-2.6)),('ocl',g.mesh(U(ocl1),20000),(8.8,5.0,0)),('ocl2',g.mesh(ocl2,20000),()),('art',join(V),(.02,9.9,-2.5)),('vein',join(Vv),(.42,9.7,-2.3)),('nrv',join(N),(6.2,6.7,-1.9)),('vol',join(vol),(11.5,2.0,-1.8)),('lac',join(lac),(5.0,6.05,-2.2)),('can',join(can),(-6.1,6.05,-3.6)),('per',g.mesh(per,8000),(11.0,6.9,0)),('perc',g.mesh(perc,6000),(10.48,6.3,0)),('shp',join(sh),(10.2,-3.3,.05)),('endo',g.mesh(en,5000),(-10.45,4.8,.05)),('tra',g.mesh(tr,16000),(-11.5,-3,0))])

def fibre():
    ln=11; MF=[]; R=1.02
    for a in range(-2,3):
        for b in range(-2,3):
            if abs(a+b)<=2: MF.append((2.14*(a+b/2),2.14*b*np.sqrt(3)/2))
    I_=[];A_=[];Z_=[];H_=[];SR=[];TC=[];TT=[];MI=[]; q=rs(2); S=3.4; ends={}
    MF.sort(key=lambda p:-(p[0]+p[1])); 
    for i,(yy,zz) in enumerate(MF):
        e=[2.2,6.2,8.4,3.4,5.0][i%5] if np.hypot(yy,zz)>1.5 else 10.8; ends[i]=e
        for k in range(-4,5):
            z0=k*S
            def seg(a,b,L,r):
                a,b=max(a,-ln),min(b,e)
                if b-a>.05: L.append(tube([(a,yy,zz),(b,yy,zz)],r,16,1))
            seg(z0-.06,z0+.06,Z_,R+.015); seg(z0+.06,z0+.75,I_,R*.985); seg(z0-.75,z0-.06,I_,R*.985); seg(z0+.75,z0+1.5,A_,R); seg(z0+1.9,z0+2.65,A_,R); seg(z0+1.5,z0+1.9,H_,R*.99)
    outer=[i for i,(a,b) in enumerate(MF)]
    for i,(yy,zz) in enumerate(MF):
        e=min(ends[i]-1.6,2.2-.2*(i%3))
        for k in range(-4,3):
            for s in (-1,1):
                xj=k*S+s*.75
                if xj<-ln+.3 or xj>e: continue
                TT.append(ring((xj,yy,zz),R+.09,.055,(1,0,0),26,6)); TC+= [ring((xj+d,yy,zz),R+.1,.12,(1,0,0),26,6) for d in (-.2,.2)]
        for k in range(-4,3):
            for a0,a1 in ((k*S-.5,k*S+.5),(k*S+1.0,k*S+2.4)):
                if a0<-ln or a1>e: continue
                for t in np.linspace(0,2*pi,10)[:-1]:
                    c=lambda u,w:(u,yy+(R+.08)*np.cos(t+w),zz+(R+.08)*np.sin(t+w)); m=(a0+a1)/2; SR+= [tube([c(a0,0),c(m,.35),c(a1,0)],.05,5,3),tube([c(a0,0),c(m,-.35),c(a1,0)],.05,5,3)]
    for k in range(26):
        i=q.randint(len(MF)); yy,zz=MF[i]; t=q.choice([pi/2,pi/6,5*pi/6]); xx=q.uniform(-10,0); MI.append(tube([(xx,yy+1.24*np.cos(t),zz+1.24*np.sin(t)),(xx+1.3,yy+1.24*np.cos(t),zz+1.24*np.sin(t))],[.2,.2],8,2)); 
    g=Grid((-11.2,-7,-7),(-1.2,7,7),.13); x,y,z=g.x,g.y,g.z; r=np.sqrt(y*y+z*z); op=I(-(z+.4*y-.9*0-1.5),-(x+7.2)); E=-(x+1.6+.5*np.sin(np.arctan2(y,z)*3)) 
    sar=I(np.abs(r-5.75)-.09,x+4.2+.3*np.sin(np.arctan2(y,z)*4),-op); bl=I(np.abs(r-6.0)-.08,x+6.4+.3*np.sin(np.arctan2(y,z)*3),-op)
    nu=[]; 
    for xx,t in ((-6.0,2.2),(-9.3,3.6),(-8.8,-.4)): m=sph((0,0,0),(1.15,.55,.24),3); m=turn(m,(1,0,0),np.degrees(t)-0); 
    def curved(xx,t,r0,h): m=sph((0,0,0),h,3); v=m.vertices; w=t+v[:,1]/r0; rr=r0+v[:,2]; return trimesh.Trimesh(np.c_[xx+v[:,0],rr*np.cos(w),rr*np.sin(w)],m.faces,process=False)
    nu=[curved(-9.6,1.15,5.45,(1.2,.6,.2)),curved(-5.6,2.3,5.45,(1.2,.6,.2)),curved(-7.6,-1.6,5.45,(1.2,.6,.2)),curved(-5.4,.2,5.45,(1.1,.6,.2))]; sat=[curved(-9.4,2.35,5.98,(1.2,.55,.16))]
    en=[tube([(-11+ i*.0+u,6.35*np.cos(t+.25*np.sin(u*.9+i)),6.35*np.sin(t+.25*np.sin(u*.9+i))) for u in np.linspace(0,3.4+q.rand(),12)],.05,5,2) for i,t in enumerate(np.linspace(1.9,6.6,34))]
    cap=tube([(-11,6.9,1.2),(-8,7.0,.6),(-5,6.8,1.3),(-2,7.1,.8),(1,6.9,1.2)],.5,14,8)
    save('fibre',[('ab',join(A_),(4.6,-1.85,2.2)),('ib',join(I_),(7.2,1.0,.2)),('hz',join(H_),(8.5,0,1.03)),('zl',join(Z_),(10.2,.7,.75)),('sr',join(SR),(-1.4,-1.0,4.9)),('tc',join(TC),(-4.0,3.0,4.0)),('tt',join(TT),(.75,1.9,4.7)),('mi',join(MI),(-6.2,1.8,4.9)),('sar',g.mesh(sar,24000),(-4.9,-4.6,3.4)),('nu',join(nu),(-9.6,2.2,5.1)),('sat',join(sat),(-9.4,-4.2,4.3)),('bl',g.mesh(bl,16000),(-7.0,-5.2,3.0)),('en',join(en),(-10.4,-5.6,3.0)),('cap',cap,(-.5,7.0,1.4))])

def sarcomere():
    L=10; Th=[(yy,zz) for i,yy in enumerate(np.arange(-3,3.1,1.5)) for zz in ((0,-1.7) if i%2==0 else (-.85,))]; O={k:[] for k in ('z','aa','act','tm','tn','myo','hd','m','ti','neb','ai','bn_a','bn_i','bn_h')}
    for s in (-1,1): O['z'].append(tube([(s*L+(.22 if k%2 else -.22),y,.4) for k,y in enumerate(np.arange(-4,4.1,.5))],.16,8,1)); O['z'].append(tube([(s*L+(.22 if k%2 else -.22),y,-2.1) for k,y in enumerate(np.arange(-4,4.1,.5))],.16,8,1)); O['aa'].append(brick((s*L,0,-.85),(.12,4.05,1.35)))
    thin=[]
    for yy,zz in Th:
        O['myo'].append(tube([(-6.2,yy,zz),(-5.6,yy,zz),(5.6,yy,zz),(6.2,yy,zz)],[.08,.24,.24,.08],12,2))
        for k,xx in enumerate(np.arange(1.0,5.9,.36)):
            for s in (-1,1):
                for w in (0,pi): t=k*pi/3+w; d=A((0,np.cos(t),np.sin(t))); p=A((s*xx,yy,zz)); O['hd']+= [cyl(p+d*.2,p+d*.42+A((s*.16,0,0)),.045,5),sph(p+d*.47+A((s*.22,0,0)),(.13,.09,.09),1)]
        O['m']+=[brick((0,yy,zz),(.06,.34,.34))]
        for s in (-1,1): O['ti'].append(tube([(s*6.0,yy,zz)]+[(s*(6.2+u*.19),yy+.14*np.cos(u*1.6),zz+.14*np.sin(u*1.6)) for u in range(19)]+[(s*L,yy,zz)],.045,5,3))
    O['m']+=[brick((0,0,zz),(.05,3.4,.05)) for zz in (0,-.85,-1.7)]
    for i,yy in enumerate(np.arange(-3.75,3.8,.75)):
        for zz in ((-.45,-1.3) if i%2 else (.15,-.85)):
            if any(abs(yy-a)+abs(zz-b)<.45 for a,b in Th): continue
            thin.append((yy,zz))
    for yy,zz in thin:
        for s in (-1,1):
            n=int((L-1.9)/.2); a0=s*L
            for st in (0,pi): O['act']+= [sph((a0-s*(k*.2+.1),yy+.1*np.cos(k*.52+st),zz+.1*np.sin(k*.52+st)),.115,1) for k in range(n)]
            for st in (pi/2,-pi/2): O['tm'].append(tube([(a0-s*(k*.2+.1),yy+.17*np.cos(k*.52+st),zz+.17*np.sin(k*.52+st)) for k in range(0,n,2)],.035,4,2))
            O['tn']+= [sph((a0-s*u,yy+.2,zz+.12),(.16,.1,.1),1) for u in np.arange(.8,n*.2,1.15)]
            O['neb'].append(tube([(a0,yy-.2,zz),(a0-s*(n*.2),yy-.2,zz)],.028,4,1))
    O['bn_a']=[brick((0,-5.0,0),(6.0,.12,.12))]; O['bn_i']=[brick((s*8.6,-5.0,0),(2.5,.12,.12)) for s in (-1,1)]; O['bn_h']=[brick((0,-4.6,0),(1.8,.1,.1))]
    AT=dict(z=(10.2,2.5,.5),aa=(-10,-.6,.5),act=(-4.2,3.0+.75,.3),tm=(5.2,.75,.05),tn=(7.4,-2.05,.4),myo=(-2.6,1.5,-.6),hd=(3.6,3.3,.35),m=(0,3.35,.35),ti=(-7.6,0,.15),neb=(8.2,-.95,.15),bn_a=(3.6,-5,.12),bn_i=(8.6,-5,.12),bn_h=(-1.2,-4.6,.1))
    save('sarcomere',[(k,join(v),AT[k]) for k,v in O.items() if v])

def neuron():
    g=Grid((-9.2,-5.2,-4),(1.4,6,3.6),.12); q=rs(7); C=A((-4.8,.6,0)); S=ell(g,C,(2.25,2.0,1.9)); D=[]; sp=[]; 
    B=[((-6.3,1.8,.3),(-7.6,3.6,.8),(-8.6,5.4,.4)),((-7.0,.3,0),(-9.4,.3,.6),(-12.2,1.0,.8)),((-6.2,-1.0,.4),(-7.8,-2.8,.9),(-8.6,-5.2,.5)),((-4.2,2.4,-.3),(-3.6,4.4,-.7),(-3.0,6.6,-.4)),((-4.4,-1.2,-.3),(-4.1,-3.2,-.8),(-3.4,-5.4,-.5)),((-5.4,1.4,-1.4),(-6.6,2.6,-3.0),(-8.4,3.0,-3.8))]
    for i,(a,b,c) in enumerate(B):
        D.append(tube([C+(A(a)-C)*.72,a,b,c],[.95,.62,.4,.27],12,7)); c=A(c); d=c-A(b); d/=np.linalg.norm(d)
        for k in range(3):
            e=q.normal(size=3)*.75; e2=c+(d*1.7+e)*1.15; e3=e2+d*1.4+q.normal(size=3)*.5; D.append(tube([c-d*.25,c+(d*.9+e*.55),e2,e3],[.26,.18,.13,.07],8,5))
            for t in np.linspace(.2,1,9): p=e2*(1-t)+e3*t if t>.5 else c*(1-t*2)+e2*t*2; n=np.cross(d,q.normal(size=3)); n/=np.linalg.norm(n); sp+= [cyl(p,p+n*.3,.03,5),sph(p+n*.33,.075,1)]
        for t in np.linspace(.15,1,12): p=A(b)*(1-t)+c*t; n=np.cross(d,q.normal(size=3)); n/=np.linalg.norm(n); sp+= [cyl(p+n*.25,p+n*.55,.035,5),sph(p+n*.6,.085,1)]
    cone=capsule(g,(-3.4,.4,0),(-1.6,.2,0),1.15,.36); cutS=(z:=g.z)-.35+0*g.x; front=I(cutS,-1e9); S2=sU(S,cone,.5); som=I(S2,U(cutS,-(g.x+2.6)))
    cyto=None; nuc=ell(g,C+A((.1,.05,0)),(1.02,1.02,1.0)); som=I(som,-I(nuc-.02,-(z+.6)*0+nuc-.02)); nm=sph(C+A((.1,.05,-.0)),1.0,3); nol=sph(C+A((.2,.1,.93)),.27,2)
    nis=[]; 
    for p in scatter(75,3,C-A((2.0,1.8,0)),C+A((1.6,1.8,.01)),lambda p:1.2<np.hypot(p[0]-C[0]-.1,p[1]-C[1]) and np.hypot((p[0]-C[0])/2.25,(p[1]-C[1])/2.0)<.87 and p[0]<-3.2,.33): nis.append(sph((p[0],p[1],.36),(.2+.08*q.rand(),.09,.06),1,int(q.randint(99))))
    ax=lambda u:A((u,.2+.45*np.sin((u+1.6)*.42),.35*np.sin((u+1.6)*.3))); ini=tube([ax(u) for u in (-1.9,-1.2,-.4)],[.36,.27,.24],12,5); axn=tube([ax(u) for u in np.linspace(-.5,13.0,30)],.22,12,2); my=[];sch=[];nod=[];mc=[]
    seg=[(-.3,2.6),(2.95,6.0),(6.35,9.4),(9.75,12.6)]
    for i,(a,b) in enumerate(seg):
        us=np.linspace(a,b,16); my.append(tube([ax(u) for u in us],np.r_[.34,.6,.66,np.full(10,.68),.66,.6,.34],18,2)); m=(a+b)/2; sch.append(sph(ax(m)+A((0,.72,.12)),(.5,.17,.26),2)); mc.append(tube([ax(u) for u in us],np.r_[.36,.66,.73,np.full(10,.75),.73,.66,.36],14,2))
    for u in (2.78,6.18,9.58): nod.append(tube([ax(u-.17),ax(u+.17)],.25,12,1))
    T=ax(13.0); tel=[];bt=[]
    for e in ((1.6,1.9,.5),(2.4,.6,-.5),(2.3,-.9,.6),(1.4,-2.2,-.3)): e=A(e); tel.append(tube([T-A((.1,0,0)),T+e*.5+A((.2,0,0)),T+e],[.2,.12,.09],8,6)); bt.append(sph(T+e*1.04,.33,2))
    col=tube([ax(6.18),ax(6.18)+A((.3,-1.4,.4)),ax(6.18)+A((1.2,-3.0,.6))],[.16,.12,.1],8,6); tel.append(col); bt.append(sph(ax(6.18)+A((1.25,-3.1,.6)),.3,2))
    mcs=None
    save('neuron',[('soma',g.mesh(som,30000),(-4.0,-1.0,.5)),('den',join(D),(-10.2,.5,.95)),('spi',join(sp),(-8.0,4.3,1.0)),('nuc',nm,(-5.2,1.2,.75)),('nol',nol,(-4.6,.7,1.2)),('nis',join(nis),(-5.9,-.3,.4)),('hil',None,()),('ini',ini,(-1.1,.35,.3)),('axo',axn,(12.8,.5,.0)),('my',join(my),(4.6,.6,.6)),('sch',join(sch),(7.9,.9,.45)),('nod',join(nod),(9.58,-.2,.2)),('tel',join(tel),(6.9,-2.0,.6)),('bou',join(bt),(15.4,.9,-.3))])

def synapse():
    g=Grid((-9,-7.6,-7),(9,9,.3),.13); x,y,z=g.x,g.y,g.z; q=rs(4); cut=z
    B=sU(ell(g,(0,3.6,0),(6.2,3.9,5.6)),capsule(g,(0,6,0),(0,10,0),1.5),1.2); B=sI(B,-(y-.55-.0*x),.5); pre=I(B,-(B+.17),cut); prc=I(B+.17,cut+.12)
    S=sU(ell(g,(0,-4.0,0),(5.6,3.4,5.2)),capsule(g,(0,-6,0),(0,-10,0),1.6),1.4); S=sI(S,y+.75,.5); po=I(S,-(S+.17),cut); poc=I(S+.17,cut+.12)
    psd=I(np.abs(y+1.12)-.2,np.sqrt(x*x+z*z)-3.1,cut); az=[trimesh.creation.cone(.26,.55,sections=6) for _ in range(0)]; dens=[]
    for a in np.arange(-2.7,2.8,.9):
        for b in np.arange(-.1,-3,-.9): m=trimesh.creation.cone(.22,.5,sections=8); m.apply_transform(trimesh.geometry.align_vectors([0,0,1],[0,1,0])); m.apply_translation((a,.72,b)); dens.append(m)
    ves=[sph(p,.33,2) for p in scatter(95,5,(-4.8,1.7,-2.4),(4.8,5.6,-.05),lambda p:((p-A((0,3.6,0)))/A((5.5,3.2,5))@((p-A((0,3.6,0)))/A((5.5,3.2,5))))<.93 and not(-4.6<p[0]<-1.4 and 4.0<p[1]) ,.72)]
    doc=[sph((a,1.0,-.12),.33,2) for a in (-2.25,-.45,2.25)]; fus=[I(np.sqrt((x-1.35)**2+(y-.72)**2+(z+.1)**2)-.42,-(np.sqrt((x-1.35)**2+(y-.72)**2+(z+.1)**2)-.3),-(y-.52),cut+.05)]
    nt=[sph(p,.07,1) for p in scatter(70,6,(-2.6,-.55,-1.6),(2.6,.35,.0),lambda p:True,.2)]+[sph((1.35+a,.55+b,.0),.07,1) for a,b in ((0,0),(.12,.16),(-.13,.12),(.02,-.2))]
    rec=[]
    for a in np.arange(-2.6,2.7,.65):
        for b in np.arange(0,-2.4,-.75): rec+= [cyl((a+d*.09,-.98,b+e*.09),(a+d*.12,-.45,b+e*.12),.075,6) for d,e in ((1,0),(-.5,.87),(-.5,-.87))]
    cac=[cyl((a,.32,b),(a,.85,b),.13,8) for a in (-1.35,.45,3.0) for b in (0,-1.2)]
    mo=capsule(g,(-3.9,5.0,-.3),(-2.0,5.7,-.3),.75); mi=[g.mesh(I(mo,-(mo+.13),z),6000)]; d=A((1.9,.7,0)); d/=np.linalg.norm(d); e=A((-d[1],d[0],0))
    for k in range(7): c=A((-3.9,5.0,-.35))+d*(k*.33); s=1 if k%2 else -1; mi.append(cyl(c+e*s*.55,c-e*s*.25,.07,6))
    prc=I(prc,-(mo)); mt=[tube([(a,9,-.3),(a*1.1,7.2,-.3),(a*2.6+.4,5.9,-.4)],.07,6,5) for a in (-.4,0,.4)]
    ast=[]; 
    for s in (-1,1): f=I(np.abs(np.sqrt((x)**2/(1.18**2)+((y-1)/1.35)**2+(z/1.1)**2)-6.25-.0*y)-.45,cut,-(s*x-3.2),np.abs(y-.5)-5.2); ast.append(f)
    ast=I(U(*ast),-(B-.12),-(S-.12)); act=[tube([(a,-2.2,-.2),(a*1.3,-4,-.3),(a*.5,-7,-.3)],.05,5,5) for a in np.linspace(-2.4,2.4,7)]
    ser=I(np.abs(ell(g,(2.6,-4.6,-.4),(1.2,.6,.8)))-.12,cut)
    save('synapse',[('pre',g.mesh(pre,30000),(4.6,1.3,.05)),('prc',g.mesh(prc,14000),(3.9,5.3,-.1)),('ves',join(ves),(-3.4,2.9,.0)),('doc',join(doc+[g.mesh(fus[0],3000)]),(-.45,1.0,.2)),('az',join(dens),(2.7,.9,.0)),('cac',join(cac),(3.0,.6,.13)),('mit',join(mi),(-3.0,5.4,.35)),('mt',join(mt),(0,8,-.2)),('nt',join(nt),(1.35,-.15,.05)),('rec',join(rec),(-1.95,-.7,.15)),('po',g.mesh(po,30000),(-4.9,-3.0,.05)),('psd',g.mesh(psd,8000),(2.4,-1.12,.03)),('poc',g.mesh(poc,12000),(-2.6,-4.6,-.1)),('ser',g.mesh(ser,5000),(2.6,-4.6,.05)),('acf',join(act),(-1.2,-5.4,-.2)),('ast',g.mesh(ast,20000),(-7.0,.2,.05))])

def nerve():
    F=[(-3.6,1.9,2.7,8.0),(3.2,2.7,2.2,5.6),(1.6,-3.0,2.9,11.0),(-3.7,-3.6,1.7,5.6)]; g=Grid((-8.3,-8.3,-4),(8.3,8.3,4.2),.13); x,y,z=g.x,g.y,g.z; r=np.sqrt(x*x+y*y)+.25*np.sin(np.arctan2(y,x)*5); zt=z-2.6; zb=-(z+3.8)
    fs=U(*[np.sqrt((x-a)**2+(y-b)**2)-c for a,b,c,_ in F]); epi=I(r-8,zt,zb,-(fs-.32)); hol=[(-.2,4.9),(-.9,-.6),(5.7,-.2)]; q=rs(3)
    fat=[sph((a+dx,b+dy,2.45),(.42,.42,.4),2) for a,b in ((5.8,-1.6),(-6.6,-.9),(-.6,-6.6),(.2,6.6)) for dx,dy in ((0,0),(.75,.2),(.3,.75),(-.5,.6))]
    gl=Grid((-8.3,-8.3,-4),(8.3,8.3,11.6),.17); X,Y,Zz=gl.x,gl.y,gl.z; per=[];en=[]; AX=[];MY=[];SC=[];UN=[];CP=[]
    for i,(a,b,c,h) in enumerate(F):
        d=np.sqrt((X-a)**2+(Y-b)**2); per.append(I(np.abs(d-c-.13)-.15,Zz-(h-1.6),-(Zz+3.8))); en.append(I(d-c,Zz-(h-2.6),-(Zz+3.8)))
        P=scatter(140,10+i,(a-c,b-c,0),(a+c,b+c,.001),lambda p:np.hypot(p[0]-a,p[1]-b)<c-.34,.53)
        for k,p in enumerate(P):
            rr=.225 if k%4 else .16; hh=h-1.4+q.uniform(-.6,.6)+(2.0 if (i==2 and k==3) else 0); lo=h-3.4
            if k%7==5: UN+= [cyl((p[0]+.1*np.cos(t),p[1]+.1*np.sin(t),lo),(p[0]+.1*np.cos(t),p[1]+.1*np.sin(t),hh),.05,6) for t in (0,2,4)]; continue
            MY.append(tube([(p[0],p[1],lo),(p[0],p[1],hh)],rr,12,1)); AX.append(cyl((p[0],p[1],hh-.2),(p[0],p[1],hh+.75),rr*.5,8))
            if k%5==0: SC.append(sph((p[0]+rr,p[1],hh-.7),(.09,.14,.3),1))
        for t in (.6,3.4): CP.append(cyl((a+c*.55*np.cos(t),b+c*.55*np.sin(t),h-3.4),(a+c*.55*np.cos(t),b+c*.55*np.sin(t),h-1.9),.13,8))
    art=[tube([(px,py,1),(px,py,3.6)],.34,14,1) for px,py in hol[:2]]+[]; ve=[tube([(px+.8,py-.1,1),(px+.8,py-.1,3.3)],.42,14,1) for px,py in hol[:2]]
    save('nerve',[('epi',g.mesh(epi,40000),(6.8,2.6,2.6)),('per',join([gl.mesh(f,9000) for f in per]),(-.8,1.9,6.2)),('en',join([gl.mesh(f,5000) for f in en]),(3.3,-2.4,8.45)),('my',join(MY),(2.4,-2.6,9.7)),('ax',join(AX),(1.0,-3.5,10.5)),('un',join(UN),()),('sc',join(SC),()),('cp',join(CP),()),('art',join(art),(-.2,4.9,3.65)),('ve',join(ve),(-.1,-.7,3.35)),('fat',join(fat),(5.9,-1.6,2.9))])

def artery():
    def tel(cx,R,hs,wav): 
        g=Grid((cx-R[-1]-.6,-7.2,-R[-1]-.6),(cx+R[-1]+.6,max(hs)+.3,R[-1]+.6),.125); x,y,z=g.x-cx,g.y,g.z; r=np.sqrt(x*x+z*z); th=np.arctan2(z,x); return g,x,y,z,r,th
    R=[2.1,2.32,2.62,5.0,5.3,6.6]; H=[8.4,7.4,6.6,4.4,2.6,.8]; g,x,y,z,r,th=tel(-4.6,R,H,1); w=.11*np.sin(th*26)
    lay=lambda a,b,h,ww=0:I(r-b-ww,-(r-a-ww),y-h,-(y+7)); mW=lambda k:None
    en=lay(1.95,2.12,H[0],w); sub=lay(2.12,2.28,H[1],w); iel=lay(2.28,2.6,H[2],w); med=lay(2.6,5.0,H[3],w*0); med=I(med,-(r-2.6-w)); eel=lay(5.0,5.26,H[4]); adv=lay(5.26,6.7,H[5]); adv=I(adv,-(1e-9-1)*0-1+0*adv+1+adv-0) if 0 else adv
    q=rs(5); sm=[ring((-4.6,yy,0),rr,.13,(0,1,0),60,6) for rr in np.arange(2.95,4.9,.37) for yy in (H[3]+.02,)]; smn=[]
    for rr in np.arange(2.95,4.9,.37):
        for k in range(int(rr*3)): t=k*2*pi/int(rr*3)+rr; m=sph((0,0,0),(.32,.06,.08),1); m=turn(m,(0,1,0),90-np.degrees(t)); m.apply_translation((-4.6+rr*np.cos(t),H[3]+.13,rr*np.sin(t))); smn.append(m)
    enn=[]; 
    for k in range(26): t=q.uniform(0,2*pi); m=sph((0,0,0),(.06,.28,.13),1); m=turn(m,(0,1,0),-np.degrees(t)); m.apply_translation((-4.6+2.18*np.cos(t),H[1]+.2+q.rand()*.6,2.18*np.sin(t))); enn.append(m)
    vv=[tube([(-4.6+rr*np.cos(t),yy,rr*np.sin(t)) for t,yy,rr in zip(np.linspace(a,a+1.2,7),np.linspace(-5.5,.4,7),np.linspace(6.75,6.2,7))],.13,8,4) for a in (.3,1.4,2.3)]; nv=[tube([(-4.6+6.78*np.cos(t),yy,6.78*np.sin(t)) for t,yy in zip(np.linspace(a,a-.5,6),np.linspace(-6.5,.2,6))],.11,8,4) for a in (1.0,2.0)]
    V=[2.9,3.05,3.7,5.2]; HV=[5.2,3.6,.8]; g2,x2,y2,z2,r2,t2=tel(6.9,V,HV,0); sq=np.sqrt((x2*1.0)**2+(z2*1.12)**2); lv=lambda a,b,h:I(sq-b,-(sq-a),y2-h,-(y2+7)); win=I(-(z2-.3),y2-20,-(y2+4.2)); ve=lv(2.9,3.08,HV[0]); vm=lv(3.08,3.72,HV[1]); va=lv(3.72,5.2,HV[2]); ve,vm,va=[I(f,-I(-(z2-.2),-(y2+3.2))) for f in (ve,vm,va)]
    val=[]
    for s in (-1,1): f=I(np.abs(np.sqrt((x2-s*1.55)**2*1.1+((y2+.6)/1.9)**2+(z2*.62)**2)-1.6)-.09,sq-2.95,(y2+.4),-(y2+3)); val.append(f)
    save('artery',[('en',g.mesh(en,20000),(-4.6+2.05,8.0,.6)),('enn',join(enn),(-5.6,8.0,1.9)),('sub',g.mesh(sub,20000),()),('iel',g.mesh(iel,40000),(-3.0,6.2,2.0)),('med',g.mesh(med,30000),(-6.2,2.2,4.75)),('smc',join(sm+smn),(-7.8,4.5,1.6)),('eel',g.mesh(eel,20000),(-2.9,1.8,4.95)),('adv',g.mesh(adv,24000),(-6.8,-3.6,6.3)),('vv',join(vv),(-3.0,-1.6,6.6)),('nv',join(nv),(-6.0,-2.0,6.7)),('ve',g2.mesh(ve,16000),(6.9,4.6,2.7)),('vm',g2.mesh(vm,16000),(4.0,3.0,1.8)),('va',g2.mesh(va,20000),(10.6,.2,2.6)),('val',g2.mesh(U(*val),20000),(6.0,-1.6,1.0))])

def capil():
    X=(-8.6,0,8.6); O={k:[] for k in ('c','f','s','nuc','bl','per','fen','rbc','tj','cav','mac')}; q=rs(6)
    def rbc(c,t): 
        P=np.linspace(0,pi,26); r=1.5*np.sin(P); h=(.2+.55*np.sin(P)**2)*np.cos(P)*.62; m=trimesh.creation.revolve(np.c_[r,h],sections=30); m.fix_normals(); m=turn(m,(1,0,0),t[0]); m=turn(m,(0,0,1),t[1]); m.apply_translation(c); return m
    for i,cx in enumerate(X):
        R=(2.0,2.0,3.0)[i]; g=Grid((cx-4.1,-7,-4),(cx+4.1,7,.35),.115); x,y,z=g.x-cx,g.y,g.z; wob=.35*np.sin(y*.75+.6)*(i==2)+.25*np.sin(y*1.5)*(i==2); r=np.sqrt(x*x+z*z)-wob; cut=z-.05; nz=[(1,3.2),(-1,-2.6)]
        th=(.22,.11,.11)[i]; nb=U(*[ell(g,(cx+s*(R+.02),yy,-.2),(.5,1.25,1.1)) for s,yy in nz]); e=I(np.abs(r-R)-th,cut); e=sU(e,I(nb,r-R-.42,cut),.2)
        if i: 
            holes=[]; a=np.arctan2(x,-z); 
            if i==1: w=np.sqrt(((a*R+.35)%.7-.35)**2+((y+.35)%.7-.35)**2)-.14; reg=(np.sin(y*1.1)*np.cos(a*2.2)+.35); e=I(e,-I(w,-reg,-(nb-.25))); 
            else: w=np.sqrt(((a*R+.6)%1.2-.6)**2+((y+.6)%1.2-.6)**2)-.34+.12*np.sin(y*3+a*4); e=I(e,-I(w,-(nb-.3)))
            if i==1: O['fen'].append(g.mesh(I(np.abs(r-R)-.045,w-.01,-reg,-(nb-.25),cut),30000))
        O['cfs'[i]].append(g.mesh(e,46000)); 
        bl=I(np.abs(r-R-.34)-.07,cut); 
        if i==2: bl=I(bl,-(np.sin(y*2.1+a*2)*np.cos(a*3-y)-.15))
        O['bl'].append(g.mesh(bl,20000))
        O['nuc']+=[sph((cx+s*(R+.03),yy,.0),(.26,.85,.4),2) for s,yy in nz]
        for k,yy in enumerate((-4.9,-1.0,2.0,5.0) if i<2 else (-4.6,-.8,3.2)): O['rbc'].append(rbc((cx+(0 if i<2 else (-.9,1,-.6)[k]),yy,-.55),((70,20),(95,-25),(60,40),(100,10))[k]))
        if i<2: 
            O['per'].append(g.mesh(I(sU(ell(g,(cx-(R+.62),1.0,-.6),(.42,1.3,1.1)),I(np.abs(r-R-.55)-.13,U(*[np.abs(y-1-k*1.25-.3*np.sin(np.arctan2(x,-z)*2))-.2 for k in (-2,-1,0,1,2)]),-(-x*0-(-(x-.5)))),.2),cut,-(r-R-.42)),16000))
        if i==0: 
            O['tj']+=[ring((cx,0,0),1,.0001)] if 0 else [brick((cx+s*2.0,yy,.02),(.24,.09,.1)) for s,yy in ((1,-.2),(-1,1.2))]
            O['cav']+=[sph((cx+s*(2.0+d),yy,.02),.075,1) for s in (-1,1) for yy in np.arange(-6,6,.55) for d in (-.14,.14) if abs(yy-3.2*s)>1.5 and abs(yy+2.6*-s)>0]
        if i==2: m=sph((cx+1.75,-1.6,-.5),(.95,1.2,.8),3,3); O['mac'].append(m)
    AT=dict(c=(-6.65,-5.2,.05),f=(1.95,-5.6,.05),s=(11.4,4.8,.05),nuc=(-6.57,3.2,.3),bl=(-10.95,-4.4,.05),per=(-11.2,1.0,.05),fen=(.2,.0,-1.9),rbc=(-8.6,5.0,.6),tj=(-6.6,-.2,.15),cav=(-10.5,-1.0,.1),mac=(10.4,-1.6,.3))
    save('capil',[(k,join(v),AT[k]) for k,v in O.items()])

if __name__=='__main__':
    for n in sys.argv[1:] or ['osteon','fibre','sarcomere','neuron','synapse','nerve','artery','capil']: globals()[n]()
