"""Models added in version ui55, third part (organs). python3 more3.py [names]"""
from kit import *
A=np.array; pi=np.pi

def node():
    g=Grid((-11,-8.6,-7),(11,8.6,.2),.13); x,y,z=g.x,g.y,g.z; b=np.sqrt((x/10)**2+((y-.0)/7.4)**2+(z/6.6)**2); K=(b-1)*7; K=sI(K,-(np.sqrt((x)**2+(y+8.6)**2+(z*.8)**2)-3.0),1.0); cut=z
    cap=I(K,-(K+.32),cut); sc=I(K+.32,-(K+.72),cut+.1)
    TR=[(-7.2,3.6),(-3.6,6.1),(.4,6.9),(4.2,5.9),(7.6,3.2)]; ends=[(-3.9,1.7),(-1.9,2.2),(.2,2.3),(2.2,2.1),(4.2,1.5)]
    tr=U(*[capsule(g,(a,b_,-.3),(c,d,-.5),.24,.16) for (a,b_),(c,d) in zip(TR,ends)],*[capsule(g,(a,b_,-3.4),(c,d,-3),.24,.16) for (a,b_),(c,d) in zip(TR,ends)]); ts=I(tr-.32,-tr,K+.32,cut+.1); tr=I(tr,K,cut)
    med=sU(ell(g,(0,-1.4,-1),(5.0,2.5,4.4)),capsule(g,(0,-1,-1),(0,-6,-1),1.5),1.2)
    cor=I(K+.72,-(med),-(tr-.32),cut); FO=[(-8.0,.6,1.25),(-5.8,3.0,1.45),(-2.0,4.55,1.35),(2.3,4.5,1.4),(6.0,2.8,1.4),(8.0,.4,1.2)]
    fo=U(*[ball(g,(a,b_,-.3),r) for a,b_,r in FO]); gc=U(*[ball(g,(a,b_-.1,-.2),r*.62) for a,b_,r in FO]); par=I(cor,med-1.5,-(fo+.05)); cor=I(cor,-(med-1.5),-(fo+.02)); 
    mc=I(gyroid(g,1.15)+.25,med,K+.72,cut); ms=I(-(gyroid(g,1.15)+.25)+.12,med,K+.45,cut+.12)
    aff=[];val=[]
    for a,b_,c,d in ((-9.6,6.4,-7.6,4.3),(-4.6,9.6,-3.9,6.7),(1.6,10.4,1.2,7.3),(6.8,9.0,5.6,5.9),(10.6,5.4,8.6,3.4)): aff.append(tube([(a,b_,-.4),((a+c)/2,(b_+d)/2+.1,-.3),(c,d,-.4)],[.42,.36,.42],14,6)); val.append(sph(((a+c)/2,(b_+d)/2+.1,-.3),(.44,.2,.44),2))
    eff=tube([(.7,-3.6,-.2),(.9,-6,-.1),(1.5,-8.6,.1),(2.4,-10.6,.2)],[.4,.5,.6,.62],16,7); art=tube([(-.6,-10.6,.1),(-.4,-8,0),(-.2,-5.5,.0),(-1.4,-2.2,.05),(-2.6,1.2,.05)],[.4,.38,.3,.2,.12],12,7); ve=tube([(.2,-10.8,.1),(.25,-8,.0),(.3,-5.5,.05),(1.0,-2.2,.05),(2.6,1.0,.05)],[.5,.48,.38,.26,.18],12,7)
    hev=[tube([(a,b_,.02),(a+.5,b_+.5,.05),(a+1.1,b_+.55,.02)],.2,10,5) for a,b_ in ((-2.6,1.2),(-4.6,.5),(2.4,.9),(4.0,.4),(-.6,2.3))]
    fr=[sph(p,.09,0) for p in scatter(150,4,(-5,-4.5,.0),(5,1.2,.03),lambda p:(p[0]/4.6)**2+((p[1]+1.4)/2.2)**2<1,.3)]
    save('node',[('cap',g.mesh(cap,30000),(-9.6,1.2,.02)),('scs',g.mesh(sc,24000),(9.0,1.6,-.08)),('tr',g.mesh(tr,16000),(.33,5.4,.0)),('trs',g.mesh(ts,16000),(3.55,4.4,-.08)),('cor',g.mesh(cor,24000),(-3.9,4.0,.02)),('fo',g.mesh(I(fo,-gc,cut+0),16000),(-6.7,3.5,.02)),('gc',g.mesh(I(gc,cut),9000),(6.0,2.7,.02)),('par',g.mesh(par,20000),(-5.4,.2,.02)),('hev',join(hev),(3.0,1.35,.2)),('mc',g.mesh(mc,40000),(-2.9,-1.7,.02)),('ms',g.mesh(ms,30000),(3.2,-1.4,-.1)),('mac',join(fr),()),('aff',join(aff),(-9.0,5.8,.0)),('val',join(val),(6.2,7.5,.1)),('eff',eff,(1.7,-9.0,.7)),('art',art,(-.5,-9.4,.45)),('ve',ve,(.25,-9.9,.6))])

def skin():
    g=Grid((-11,-12.2,-6),(11,6.2,.2),.13); x,y,z=g.x,g.y,g.z; bx=I(np.abs(x)-10.5,-(z+5.8),z); sf=.10*np.sin(x*1.5+z)+.08*np.sin(z*2.1); pap=1.0*np.sin(x*2.0+.6)*np.cos(z*1.7+.2); top=5.0+sf
    H=A((3.2,5,-.12)); dr=A((.34,1,0)); dr=dr/np.linalg.norm(dr); hb=H-dr*11.2; fol=capsule(g,H+dr*.4,hb,.85,.95); bulb=ball(g,hb+dr*.1,1.35); fo=sU(fol,bulb,.5)
    lv=lambda a:y-(top-a); jx=y-(2.3+.55*pap)
    cor=I(bx,lv(0),-lv(.55)); luc=I(bx,lv(.55),-lv(.68)); gra=I(bx,lv(.68),-lv(1.05)); spi=I(bx,lv(1.05),-(jx-.42)); bas=I(bx,jx-.42,-jx); E=[I(f,-(fo-.0)) for f in (cor,luc,gra,spi,bas)]
    pd=I(bx,jx,-(y-.9+.0*x)); rd=I(bx,y-.9,-(y+6.6+.3*np.sin(x*.9))); hy=I(bx,y+6.6+.3*np.sin(x*.9),-(y+12))
    hc=I(fo,-(fo+.32),z+.02,-(z+5.8),y-top); hi=I(fo+.32,-(capsule(g,H,hb,.36)-.06),z+.05,y-top+1.6); shaft=I(capsule(g,H+dr*3.0+A((0,0,0)),hb+dr*.9,.34),z+9)
    hp=ell(g,hb-dr*.35,(.42,.62,.42)); shaft=tube([hb+dr*.9,(hb+H)/2,H+dr*3.2],[.36,.34,.28],14,6)
    sg=U(*[ball(g,c,r) for c,r in (((5.0,1.0,-.1),.72),((4.9,-.1,-.1),.75),((5.9,.4,-.1),.72),((5.6,1.35,-.3),.6),((5.8,-.5,-.2),.62))]); sg=sU(sg,capsule(g,(4.6,1.2,-.1),(3.0,2.4,-.1),.4),.4); sg=I(sg,-(fo-.02))
    ar=tube([hb+dr*3.4+A((.85,0,.1)),hb+dr*5.0+A((2.6,0,.1)),(6.9,-.4,.0),(8.9,1.6,.0)],[.34,.36,.3,.15],10,8)
    rd=I(rd,-(fo-.03),-(sg-.06)); pd=I(pd,-(fo-.03),-(sg-.06)); hy=I(hy,-(fo-.03))
    q=rs(3); fat=[]
    for p in scatter(150,5,(-10,-11.6,-.75),(10,-7.4,-.2),lambda p:True,1.08): fat.append(sph(p+A((0,0,.15)),(.56,.56,.42),2))
    sw=[tube([A((-6.2+.95*np.cos(t)*(1+.2*np.sin(3.1*t)),-4.9+.85*np.sin(t*1.0+.4)+.25*np.sin(2.3*t),.0+.45*np.sin(t*.53))) for t in np.linspace(0,15,90)],.24,10,2)]; swd=[tube([(-6.0,-4.3,.05),(-5.6,-3,.05),(-6.1,-1,.05),(-5.7,1.0,.05),(-5.9,2.4,.05)],.2,10,7)]+[coil((-5.9,2.4,-.1),(-5.9,5.1,-.1),.22,3.5,.13,8)]
    dv=[];de=[]
    for yy,s in ((-6.3,0),(.9,1)): dv.append(tube([(a,yy+.2*np.sin(a),.02) for a in np.linspace(-10.3,10.3,24) if s==0 or a<.9],.17 if s else .26,8,2)); de.append(tube([(a,yy-.45+.2*np.sin(a+1),.02) for a in np.linspace(-10.3,10.3,24) if s==0 or a<.9],.2 if s else .3,8,2))
    dv+=[tube([(a,-6.3,.02),(a+.4,-2.8,.05),(a,.9,.02)],.17,8,6) for a in (-8.6,-2.6)]; de+=[tube([(a,-6.7,.02),(a+.4,-2.8,.05),(a,.45,.02)],.2,8,6) for a in (-8.0,-2.0)]
    pk=[a for a in np.arange(-10,1.5,.01) if abs(2*a+.6-pi/2-2*pi*round((2*a+.6-pi/2)/(2*pi)))<.011]; pk=[a for i,a in enumerate(pk) if i==0 or a-pk[i-1]>1]; 
    for a in pk: dv.append(tube([(a-.2,.9,.05),(a-.18,2.2,.08),(a,2.62,.08),(a+.18,2.2,.08),(a+.2,.5,.05)],.075,7,6))
    me=[]; mx=pk[1] if len(pk)>1 else -6; me=[sph((mx+.0,2.05,.12),(.22,.42,.2),2)]+[ring((mx,1.75+.15*k,.12),.24,.04,(0,1,0),20,5) for k in range(5)]
    pc=A((7.4,-9.4,.0)); pg=ell(g,pc,(1.5,1.15,1.1)); pa=I(np.abs((pg%.24)-.12)-.062,pg,z-.12); pcore=tube([pc+A((-1.0,0,.2)),pc+A((.9,0,.2))],.1,8,2); nv=[tube([(10.4,-10.6,-.1),(9.4,-9.8,-.1),pc+A((.9,0,.2))],[.22,.18,.1],8,6),tube([(mx-1.2,-6.9,.1),(mx-1.0,-3,.15),(mx-.6,.4,.15),(mx,1.65,.14)],[.2,.17,.13,.08],8,7),pcore]
    fat=[m for m in fat if np.linalg.norm((m.vertices.mean(0)-pc)[:2]/A((2.2,1.9)))>1 and np.linalg.norm(m.vertices.mean(0)[:2]-hb[:2])>1.9]
    fib=[tube([(a,b_,.03),(a+c*.5,b_+d*.5+.12,.04),(a+c,b_+d,.03)],.075,5,5) for a,b_,c,d in zip(q.uniform(-10,8,70),q.uniform(-5.6,-.6,70),q.uniform(.8,1.9,70),q.uniform(-.7,.7,70)) if abs(a+6.1)>1.6 or b_>-3.6]
    mel=[sph((a+.12,2.62+.55*np.sin(2*a+.6)*np.cos(.2),.03),(.15,.17,.07),1) for a in np.arange(-10.2,.9,1.13)]
    M=lambda f,n:g.mesh(f,n)
    save('skin',[('cor',M(E[0],24000),(-9.4,4.75,.05)),('luc',M(E[1],12000),(-3.6,4.4,.05)),('gra',M(E[2],14000),(-7.9,4.15,.05)),('spi',M(E[3],30000),(-1.7,3.3,.05)),('bas',M(E[4],30000),(-9.0,2.8*.98,.05)),('mel',join(mel),(-6.81,2.6,.1)),('pd',M(pd,24000),(-.2,1.6,.05)),('rd',M(rd,24000),(-.6,-3.6,.05)),('col',join(fib),(8.6,-4.0,.1)),('hy',M(hy,12000),(9.4,-7.4,.02)),('fat',join(fat),(-4.0,-9.6,.3)),('shf',shaft,H+dr*2.4+A((0,0,.3))),('irs',M(hi,16000),hb+dr*7+A((.5,0,.86))),('ors',M(hc,24000),hb+dr*5+A((-.75,0,.8))),('seb',M(sg,12000),(5.6,.6,-.2)),('arr',ar,(6.9,-.4,.3)),('swe',join(sw),(-6.7,-4.9,.4)),('swd',join(swd),(-5.8,-2.0,.12)),('art',join(dv),(-2.2,-2.8,.22)),('ven',join(de),(-7.6,-2.8,.25)),('mei',join(me),(mx+.2,2.1,.3)),('pac',M(pa,40000),pc+A((-.6,.6,.2))),('nrv',join(nv),(mx-1.0,-3,.32))])

def gastric():
    q=rs(5); O={k:[] for k in ('srf','pit','neck','par','chi','ent','stem','lp','mm','cap','sm')}; X=(-6.2,0,6.2)
    def ballc(k,c,r,s=None): O[k].append(sph(c,r,2,s))
    g=Grid((-10.6,-11.6,-4),(10.6,8.4,.1),.15); x,y,z=g.x,g.y,g.z; base=I(np.abs(x)-10.2,-(z+3.8),z+.02)
    prof=lambda yy:np.interp(yy,[-8.6,-8.2,0,3.0,4.2,7.6,8.2],[0,1.55,1.35,1.1,1.25,1.75,2.3]); R=np.interp(y,[-8.6,-8.2,0,3.0,4.2,7.6,8.2],[0,1.75,1.55,1.3,1.45,1.95,2.5]).astype(np.float32)
    gl=U(*[np.sqrt((x-a-.25*np.sin(y*.5+i))**2+z*z)-R for i,a in enumerate(X)]); lp=I(base,y-7.0,-(y+9.1),-gl); mm=I(base,y+9.1,-(y+10.1)); sm=I(base,y+10.1,-(y+11.4)); O['lp']=[g.mesh(lp,30000)]; O['mm']=[g.mesh(I(mm,-(np.abs((y+9.6))-.03)),6000)]; O['sm']=[g.mesh(sm,5000)]
    lum=I(U(*[np.sqrt((x-a-.25*np.sin(y*.5+i))**2+z*z)-np.interp(y,[-8.0,-7.4,0,3,4.2,7.6,8.4],[0,.32,.3,.32,.55,.95,1.5]) for i,a in enumerate(X)]),z+.35,y-8.0)
    for i,a in enumerate(X):
        yy=7.5
        while yy>-8.5:
            r=float(prof(yy))-.1; cx=a+.25*np.sin(yy*.5+i); h=.8 if yy<2.6 else .62
            n=max(5,int(pi*r/.62))
            for k in range(n+1):
                t=pi+pi*k/n+(.0); c=A((cx+r*.78*np.cos(t),yy,r*.78*np.sin(t)-.0)); 
                if yy>3.6: kind='pit'
                elif yy>2.4: kind='stem' if (k+int(yy*3))%2 else 'neck'
                elif yy>-.6: kind='par' if q.rand()<.42 else 'neck'
                elif yy>-3.2: kind='par' if q.rand()<.5 else ('chi' if q.rand()<.6 else 'neck')
                else: kind='par' if q.rand()<.13 else ('ent' if q.rand()<.10 else 'chi')
                rad={'pit':(.36,.36,.36),'neck':(.34,.4,.34),'stem':(.28,.36,.28),'par':(.56,.5,.52),'chi':(.44,.42,.42),'ent':(.3,.34,.3)}[kind]
                if kind in ('par','ent'): c=A((cx+r*.92*np.cos(t),yy,r*.92*np.sin(t)))
                ballc(kind,c,rad)
            yy-=h
    for a in np.arange(-10,10.1,.62):
        for b in np.arange(-3.6,.1,.62):
            if min(np.hypot(a-c,b) for c in X)>1.75: ballc('srf',(a,7.75,b),(.33,.62,.33))
    for a in (-3.1,3.1,-9.4,9.4): O['cap'].append(tube([(a,-9,.05),(a+.3,-4,.1),(a-.2,1,.1),(a,5.6,.1),(a+.7,6.6,.05)],.2,8,7))
    save('gastric',[('srf',join(O['srf']),(-3.1,8.2,.2)),('pit',join(O['pit']),(-7.3,5.8,.2)),('stem',join(O['stem']),(6.8,2.9,.2)),('neck',join(O['neck']),(.95,1.4,.2)),('par',join(O['par']),(7.4,-1.0,.4)),('chi',join(O['chi']),(-7.3,-6.0,.4)),('ent',join(O['ent']),()),('lum',g.mesh(lum,14000),(0,5.4,-.35)),('lp',O['lp'][0],(3.4,-6.4,0)),('cap',join(O['cap']),(-2.8,-4,.3)),('mm',O['mm'][0],(-8.6,-9.5,0)),('sm',O['sm'][0],(-8.6,-10.8,0))])

def glom():
    g=Grid((-9.5,-9.5,-7.6),(9.5,9.8,7.6),.14); x,y,z=g.x,g.y,g.z; q=rs(11); b=ell(g,(0,0,0),(6.9,6.9,6.7)); op=I(-(z+.35*x-.4),-(1e-9+0*x+1)) ; win=-(z-.15*y-.3)
    pt=capsule(g,(0,-6.2,0),(0,-9.4,0),1.75); outer=sU(b,pt,1.2); par=I(outer,-(outer+.3),-win if 0 else z-.15*y-.3); par=I(np.maximum(outer,-(outer+.32)),z-.12*y-.2)
    lum=I(outer+.32,z-.12*y-.35); 
    vp=A((0,6.6,0)); L=[];PD=[];FP=[];ME=[]
    def loop(k):
        t=k*2*pi/9; e=A((np.cos(t)*3.5,-.4+1.3*np.sin(2.3*k),np.sin(t)*3.3)); m1=vp*.45+e*.5+q.normal(size=3)*.5; m2=vp*.45+e*.55+A((np.sin(t),0,-np.cos(t)))*1.3; lo=A((np.cos(t+.5)*2.6,-3.3+.6*np.sin(k),np.sin(t+.5)*2.5)); 
        return [vp*.62+A((-.7,0,0)),m1,e*1.12,lo,e*.55+A((0,-1.8,0)),m2,vp*.6+A((.7,0,0))]
    LP=[]
    for k in range(9):
        P=loop(k); m=tube(P,.62,14,12); L.append(m); 
        from scipy.interpolate import CubicSpline
        p=A(P); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; C=CubicSpline(s,p); LP.append((C,s[-1]))
    for k in range(3): L.append(tube([(1.4-1.4*k,2.8,1.2),(1.5-1.5*k,.4,2.7),(.4-1.0*k,-1.8,2.2),(-.8+.6*k,-.4,1.0)],.6,14,10))
    ME=[tube([vp*.7,(0,2,0),(0,-.5,0),(.2,-2.2,0)],[1.2,1.3,1.1,.5],14,8)]+[tube([(0,1.0-.3*k,0),(1.8*np.cos(t),.6-.5*(k%3),1.8*np.sin(t))],[.7,.35],10,3) for k,t in enumerate(np.linspace(0,2*pi,9)[:-1])]
    for C,S in LP:
        for u in np.linspace(S*.16,S*.86,8):
            c=C(u); d=C(u+.05)-C(u-.05); d/=np.linalg.norm(d); o=c-A((0,.3,0)); o=o-d*(o@d); 
            if np.linalg.norm(o)<.2: continue
            o/=np.linalg.norm(o); s=np.cross(d,o); PD.append(sph(c+o*.95,(.42,.42,.42),2,int(u*10)))
            for e in (-1,1):
                w=[c+(o*np.cos(a)+e*s*np.sin(a))*.72+d*.12*e for a in np.linspace(0,1.9,7)]; PD.append(tube(w,[.2,.17,.14,.12,.1,.08,.06],7,2))
                for a in np.linspace(.35,1.8,6):
                    p0=c+(o*np.cos(a)+e*s*np.sin(a))*.70; FP+= [tube([p0+d*.12*e,p0+d*(.12*e+f*.42)],[.06,.045],5,1) for f in (-1,1)]
    af=tube([(-4.6,9.6,.3),(-2.6,8.9,.2),(-1.3,7.6,.1),(-.8,6.0,0),(-.5,4.2,0)],[.85,.85,.82,.72,.62],16,8); ef=tube([(4.4,9.4,.3),(2.5,8.7,.2),(1.3,7.5,.1),(.8,6.0,0),(.5,4.2,0)],[.55,.55,.55,.55,.6],16,8)
    jg=[]; 
    for a in np.linspace(.12,.52,5):
        for t in np.linspace(0,2*pi,9)[:-1]: P=A([(-4.6,9.6,.3),(-2.6,8.9,.2),(-1.3,7.6,.1),(-.8,6.0,0)]); u=(1-a)*3; i=int(min(u,2)); c=P[i]*(1-(u-i))+P[i+1]*(u-i); d=P[i+1]-P[i]; d/=np.linalg.norm(d); e1=np.cross(d,(0,0,1.)); e1/=np.linalg.norm(e1); e2=np.cross(d,e1); jg.append(sph(c+(e1*np.cos(t)+e2*np.sin(t))*.98,(.33,.33,.33),2))
    dt=capsule(g,(0,9.35,-7),(0,9.35,3.2),1.2); 
    g2=Grid((-1.8,7.4,-7.2),(1.8,11.2,3.4),.12); r2=np.sqrt((g2.x-0)**2+(g2.y-9.35)**2); tb=I(r2-1.32,-(r2-.72),g2.z-3.0,-(g2.z+7)); mdm=I(tb,g2.y-9.05,np.abs(g2.x)-1.0); tb=I(tb,-(I(g2.y-9.05,np.abs(g2.x)-1.0))); mdn=[sph((a,8.38,b_),(.12,.2,.15),1) for a in (-.6,-.2,.2,.6) for b_ in np.arange(-3,3.01,.5)]
    eg=[sph(p,(.34,.24,.3),2) for p in scatter(26,3,(-.9,6.7,-1.3),(.9,7.75,1.3),lambda p:abs(p[0])<.35+.6*(p[1]-6.7),.4)]
    pn=[sph((6.78*np.cos(t)*np.cos(.2),6.78*np.sin(t),-.55+.12*6.78*np.sin(t)),(.16,.42,.4),2) for t in np.linspace(-1.2,pi+1.2,13) if abs(t-pi/2)>.35]; pn=[turn(sph((0,0,0),(.13,.5,.4),2),(0,0,1),np.degrees(t)) for t in np.linspace(-1.2,pi+1.2,13) if abs(t-pi/2)>.35]; [m.apply_translation((6.72*np.cos(t),6.72*np.sin(t),.12*6.72*np.sin(t)-.25)) for m,t in zip(pn,[t for t in np.linspace(-1.2,pi+1.2,13) if abs(t-pi/2)>.35])]
    pc=[sph((1.55*np.cos(t),yy,1.55*np.sin(t)-.0),(.45,.5,.45),2) for yy in np.arange(-9.3,-7.0,.75) for t in np.linspace(pi,2*pi,8)]
    save('glom',[('cap_',join(L),(3.0,-1.9,2.3)),('pod',join(PD),(-3.6,.6,1.6)),('foot',join(FP),()),('mes',join(ME),(0,.8,1.2)),('par',g.mesh(par,40000),(-6.75,-1.0,-.2)),('parn',join(pn),(6.75,1.6,.1)),('spa',g.mesh(lum,20000),(4.9,-3.2,-.7)),('pct',join(pc),(1.2,-8.6,-.2)),('af',af,(-3.7,9.35,1.0)),('ef',ef,(3.5,9.1,.8)),('jg',join(jg),(-1.6,8.2,1.0)),('dt',g2.mesh(tb,16000),(.9,10.2,3.05)),('md',join([g2.mesh(mdm,8000)]),(.3,8.4,3.05)),('mdn',join(mdn),(-.6,8.4,3.1)),('eg',join(eg),(.1,7.3,1.4))])

def retina():
    q=rs(8); O={k:[] for k in ('sc','bru','cho','rpe','rodo','cono','olm','rodn','conn','opl','bip','hor','ama','mul','ipl','gan','nfl','ilm','ves')}
    # light comes from below (vitreous side); outer layers on top
    W=8.6; D=3.4; X=np.arange(-8.2,8.3,.52); Z=[-.3-.62*k for k in range(5)]; br=lambda y0,y1,k,h=0: O[k].append(brick((0,(y0+y1)/2,-D/2-.1),(W,(y1-y0)/2,D/2)))
    br(9.75,9.9,'bru'); O['cho']+= [tube([(a,10.35+.12*np.sin(a*2),-.35-1.1*k) for a in np.linspace(-W,W,30)],.33,12,2) for k in range(3)]
    g=Grid((-W-.1,8.6,-D-.3),(W+.1,9.9,.2),.09); f=I(box(g,(0,9.25,-D/2-.1),(W,.48,D/2),.05),-(np.minimum(np.abs(((g.x+W)%1.15)-.575+0*g.x)*0+np.abs(((g.x+W)%1.15)-0)-.03,9))); 
    for a in np.arange(-W+.57,W,1.15):
        for b in (-.65,-1.8,-2.95): m=trimesh.creation.box(extents=(1.1,.95,1.1)); m.apply_translation((a,9.25,b)); O['rpe'].append(m)
        O['rpe']+= [tube([(a+d,8.8,-.15),(a+d+.03,8.2,-.15)],.05,5,2) for d in (-.4,-.15,.15,.4)]
    rn=[]; mel=[sph(p,(.05,.11,.05),0) for p in scatter(260,2,(-W,8.85,-.1),(W,9.4,-.06),lambda p:True,.13)]; O['mel']=mel; O['rpn']=[sph((a,9.45,-.12),(.26,.15,.12),2) for a in np.arange(-W+.57,W,1.15)]
    for j,b in enumerate(Z):
        for i,a in enumerate(X):
            a2=a+(j%2)*.26; cone=(i+j*2)%5==2
            if cone:
                O['cono'].append(tube([(a2,5.05,b),(a2,5.5,b),(a2,6.1,b),(a2,6.45,b)],[.12,.22,.22,.12],10,4)); O['cono'].append(tube([(a2,6.5,b),(a2,7.4,b)],[.17,.05],10,1)); O['conn'].append(sph((a2,4.45,b),(.21,.27,.21),2)); O['cono'].append(tube([(a2,4.9,b),(a2,5.05,b)],.11,6,1)); O['cono'].append(tube([(a2,4.2,b),(a2+.05,3.2,b),(a2,2.35,b),(a2,2.1,b)],[.05,.05,.07,.17],7,5))
            else:
                O['rodo'].append(tube([(a2,5.05,b),(a2,6.5,b)],.10,8,1)); O['rodo'].append(tube([(a2,6.62,b),(a2,8.35,b)],.115,9,1)); O['rodo'].append(cyl((a2+.06,6.5,b),(a2+.06,6.64,b),.03,5)); yy=2.95+((i*7+j*3)%5)*.36; O['rodn'].append(sph((a2,yy,b),(.19,.2,.19),2)); O['rodo'].append(tube([(a2,yy+.1,b),(a2,5.05,b)],.045,5,1)); O['rodo'].append(tube([(a2,yy-.1,b),(a2,2.25,b)],.04,5,1)); O['rodo'].append(sph((a2,2.2,b),(.1,.09,.1),1))
    br(4.93,5.0,'olm'); g3=None
    for j,b in enumerate(Z[:4]):
        for i,a in enumerate(np.arange(-8,8.1,.8)):
            a2=a+(j%2)*.4; yy=.75-(i%2)*.35; O['bip'].append(sph((a2,yy,b),(.21,.26,.21),2)); O['bip'].append(tube([(a2,yy+.2,b),(a2,1.6,b)],.055,6,1)); O['bip']+= [tube([(a2,1.6,b),(a2+d,2.0,b+e)],.035,5,1) for d,e in ((-.26,0),(.26,0),(0,.15))]; O['bip'].append(tube([(a2,yy-.2,b),(a2+.05,-1.6-(i%3)*.4,b)],[.05,.05],6,1)); O['bip']+= [sph((a2+.05+d,-1.65-(i%3)*.4,b),.09,1) for d in (-.12,.12)]
        for i,a in enumerate((-6.7,-2.1,2.5,7.0)):
            if j>1: break
            O['hor'].append(sph((a,1.32,b+.1),(.4,.19,.22),2)); O['hor']+= [tube([(a,1.4,b+.1),(a+s*.8,1.65,b+.1),(a+s*w,1.95,b+.1)],[.09,.06,.04],6,4) for s in (-1,1) for w in (1.1,1.8)]
        for i,a in enumerate((-7.5,-4.4,-.6,3.3,5.7)):
            if j>1: break
            O['ama'].append(sph((a,-.35,b+.12),(.27,.24,.24),2)); O['ama']+= [tube([(a,-.5,b+.12),(a+s*.4,-1.3,b+.12),(a+s*w,-1.7,b+.12)],[.07,.05,.03],6,4) for s in (-1,1) for w in (.7,1.4)]
    for a in np.arange(-7.6,8,2.2): O['mul'].append(tube([(a,-5.3,.02),(a,-4.9,.02),(a+.1,-2,.02),(a,.35,.02),(a+.1,2.8,.02),(a,4.95,.02)],[.42,.13,.1,.17,.1,.2],8,7)); O['mul'].append(sph((a,.35,.06),(.2,.32,.16),2))
    for j,b in enumerate((-.35,-1.7,-3.0)):
        for i,a in enumerate(np.arange(-7.2+j*.8,8,2.5)):
            O['gan'].append(sph((a,-3.45,b),(.52,.42,.42),2)); O['gan']+= [tube([(a,-3.2,b),(a+s*.45,-2.6,b),(a+s*w,-2.0,b)],[.14,.08,.04],7,4) for s in (-1,1) for w in (.55,1.1)]; P=[(a,-3.75,b),(a+.3,-4.2,b),(min(a+1.0,W-.05),-4.45-.1*(i%3),b),(W,-4.5-.1*(i%3),b)]; O['nfl']+= [tube([u,v],.085,7,1) for u,v in zip(P[:-1],P[1:])]
    for k in range(26): b=-.15-3.1*q.rand(); yy=-4.25-.5*q.rand(); O['nfl'].append(tube([(-W,yy,b),(0,yy+.08,b),(W,yy,b)],.075,6,5))
    br(-5.42,-5.32,'ilm'); O['ves']=[tube([(-.4,-4.1,.0),(-.3,-4.1,-1.6),(-.4,-4.1,-3.2)],.36,14,5)]
    O['vit']=[brick((0,-6.0,-D/2-.1),(W,.5,D/2))]
    AT=dict(cho=(-6,10.4,0),bru=(6,9.82,.02),rpe=(-7.4,9.2,.02),mel=(1.5,9.1,.0),rodo=(-3.4,7.6,-.2),cono=(3.24,6.0,-.1),olm=(-6.6,4.96,.02),rodn=(5.0,3.6,-.1),conn=(-2.0,4.45,-.1),bip=(-4.8,.75,-.1),hor=(2.5,1.32,.1),ama=(5.7,-.35,.05),mul=(1.2,.35,.25),gan=(-2.2,-3.45,.1),nfl=(5.6,-4.45,.0),ilm=(-5.8,-5.36,.02),ves=(-.4,-4.1,.35),vit=(5.8,-6.0,.05))
    save('retina',[(k,join(O[k]),AT[k]) for k in ('cho','bru','rpe','mel','rodo','cono','olm','rodn','conn','hor','bip','mul','ama','gan','nfl','ves','ilm','vit')])

def semtub():
    q=rs(9); O={k:[] for k in ('bm','myo','ser','sern','tj','sga','sgb','sp1','sp2','rst','est','spz','ley','cap','int')}; L=6.
    g=Grid((-9.4,-9.4,-L),(9.4,9.4,.2),.16); r=np.sqrt(g.x**2+g.y**2); cut=g.z; O['bm']=[g.mesh(I(np.abs(r-7.55)-.12,cut,-(g.z+5.8)),12000)]
    def at(R,t,z): return A((R*np.cos(t),R*np.sin(t),z))
    def cell(k,R,t,z,rad,s=None): O[k].append(turn(sph((0,0,0),rad,2,s),(0,0,1),np.degrees(t))); O[k][-1].apply_translation(at(R,t,z))
    for zz in (-.2,-1.7,-3.2,-4.7):
        for k in range(10): cell('myo',7.86,k*2*pi/10+zz,zz,(.12,1.1,.5))
        ns=12
        for k in range(ns):
            t=k*2*pi/ns+zz*.3
            if zz>-1: cell('ser',4.7,t,zz,(2.75,.42,.55),k)
            cell('sern',6.35,t,zz+.42,(.5,.27,.2)); 
            if zz>-1: O['tj']+= [tube([at(5.85,t+s*.02,zz+.45),at(5.75,t+s*.14,zz+.5),at(5.85,t+s*.24,zz+.45)],.07,6,4) for s in (-1,1)]
            for s in (-1,1): cell('sga' if (k+s)%4 else 'sgb',7.02,t+s*.165,zz,(.36,.44,.4))
            for s in (-1,1): cell('sp1',5.55 if s>0 else 5.35,t+s*.17,zz,(.56,.52,.52))
            if k%3==0: cell('sp2',4.55,t+.26,zz,(.36,.36,.36))
            for s in (-1,1): 
                if not(k%3==0 and s>0): cell('rst',4.5,t+s*.17,zz,(.3,.3,.3))
                cell('rst',3.8,t+s*.13,zz-.2,(.28,.28,.28))
            for d in (-.09,-.03,.03,.09): 
                a=at(3.15,t+d,zz); b=at(2.55,t+d,zz); O['est'].append(tube([a,b],[.13,.06],6,1)); O['est'].append(tube([b,at(1.9,t+d+.1,zz+.05),at(1.2,t+d+.35,zz)],.025,4,4))
    for p in scatter(22,4,(-1.3,-1.3,-5),(1.3,1.3,0),lambda p:np.hypot(p[0],p[1])<1.2,.5): d=q.normal(size=3); d/=np.linalg.norm(d); O['spz']+= [sph(p,(.12,.08,.16),1),tube([p,p+d*.5,p+d*1.0+A((.1,.1,0))],[.05,.03,.02],4,4)]
    for c in ((6.9,6.4),(-7.0,6.1),(6.6,-6.7),(-6.6,-6.6)):
        for p in scatter(9,int(abs(c[0]*10)),(c[0]-1.7,c[1]-1.7,-2),(c[0]+1.7,c[1]+1.7,-.2),lambda p:np.hypot(p[0],p[1])>8.75,.85): O['ley'].append(sph(p,(.5,.46,.46),2)); 
        O['cap'].append(tube([(c[0]+np.sign(c[0])*1.5,c[1]-.6,.1),(c[0]+np.sign(c[0])*1.2,c[1]+.2,-1),(c[0]+np.sign(c[0])*1.4,c[1]+.8,-4)],.36,12,6))
    AT=dict(bm=(-7.55,1.0,.05),myo=(7.95,-1.0,.2),ser=(4.6,.0,.35),sern=(3.2,5.5,.45),tj=(-5.8,-.6,.45),sga=(6.2,3.3,.2),sgb=(-6.0,-3.7,.2),sp1=(-2.6,-4.8,.35),sp2=(4.4,1.1,.15),rst=(-3.3,-3.0,.15),est=(-.3,2.9,.1),spz=(.2,-.4,.1),ley=(-6.9,6.7,.2),cap=(8.2,6.4,.3))
    save('semtub',[(k,join(O[k]),AT.get(k,())) for k in ('bm','myo','ser','sern','tj','sga','sgb','sp1','sp2','rst','est','spz','ley','cap')])

def follicle():
    g=Grid((-10.4,-10.4,-9.8),(10.4,10.4,.2),.16); x,y,z=g.x,g.y,g.z; cut=z; b=np.sqrt(x*x+y*y+z*z); gr=.25*np.sin(4*np.arctan2(y,x))+.15*np.sin(7*np.arctan2(y,x)+z)
    te=I(b-9.3,-(b-8.5),cut); ti=I(b-8.5,-(b-7.75),cut); bm=I(np.abs(b-7.68)-.08,cut); OC=A((-3.9,1.0,-.0)); hill=np.sqrt((x-OC[0]-.0)**2+(y-OC[1])**2+z**2)-2.95
    an=sI(b-6.3+gr,-(hill),.9); an=sI(an,-(capsule(g,OC,(-8,2.0,0),1.9)),.9); gran=I(b-7.6,-an,-(np.sqrt((x-OC[0])**2+(y-OC[1])**2+z**2)-1.95),cut); 
    q=rs(12); gn=[sph((p[0],p[1],.02),(.17,.17,.08),1) for p in scatter(620,3,(-7.5,-7.5,0),(7.5,7.5,.001),lambda p:(np.hypot(p[0],p[1])<7.45 and (np.hypot(p[0],p[1])>6.45 or np.hypot(p[0]-OC[0],p[1]-OC[1])<2.8 or (p[0]<-5.5 and abs(p[1]-1.5)<1.8)) and np.hypot(p[0]-OC[0],p[1]-OC[1])>2.35),.42)]
    d=np.sqrt((x-OC[0])**2+(y-OC[1])**2+z**2); zp=I(d-1.55,-(d-1.28),cut+.0); oo=I(d-1.26,-(np.sqrt((x-OC[0]+.25)**2+(y-OC[1]-.2)**2+z**2)-.5),cut); nu=I(np.sqrt((x-OC[0]+.25)**2+(y-OC[1]-.2)**2+z**2)-.49,cut); nol=sph(OC+A((-.15,.25,.0)),.15,2)
    cr=[turn(sph((0,0,0),(.33,.14,.16),2),(0,0,1),np.degrees(t)) for t in np.linspace(0,2*pi,25)[:-1]]; [m.apply_translation(OC+A((1.93*np.cos(t),1.93*np.sin(t),0))) for m,t in zip(cr,np.linspace(0,2*pi,25)[:-1])]
    liq=I(an+.06,z+.5); cp=[tube([(8.1*np.cos(t),8.1*np.sin(t),.05) for t in np.linspace(a,a+.45,8)],.14,8,2) for a in np.arange(0,6.2,.62)]; tn=[turn(sph((0,0,0),(.12,.26,.08),1),(0,0,1),np.degrees(t)) for t in np.linspace(0,2*pi,70)[:-1]]; [m.apply_translation(((8.1+.2*(-1)**i)*np.cos(t),(8.1+.2*(-1)**i)*np.sin(t),.03)) for i,(m,t) in enumerate(zip(tn,np.linspace(0,2*pi,70)[:-1]))]
    xt=[tube([(9.4*np.cos(t)*1.0,9.4*np.sin(t),-.2),(9.1*np.cos(t+.15),9.1*np.sin(t+.15),.05),(8.9*np.cos(t+.4),8.9*np.sin(t+.4),.05)],.2,8,5) for t in (.5,2.6,4.4)]
    st=I(sU(box(g,(0,-9.6,-4),(10,.7,4.8),.2),b-9.3,.8),-(b-9.32),cut)
    save('follicle',[('te',g.mesh(te,24000),(8.9*.8,8.9*.6,.02)),('ti',g.mesh(ti,24000),(-8.1*.6,8.1*.8,.02)),('tin',join(tn),(8.1*.94,-8.1*.34,.1)),('cap',join(cp+xt),(8.1*np.cos(.8),8.1*np.sin(.8),.2)),('bm',g.mesh(bm,16000),(7.68*.5,-7.68*.866,.05)),('gra',g.mesh(gran,40000),(6.95*.92,6.95*.39,.02)),('gn',join(gn),(-2.2*1.0,-6.7,.08)),('an',g.mesh(liq,16000),(2.6,-1.6,-.5)),('cum',None,()),('cr',join(cr),(OC[0]+1.93*.7,OC[1]-1.93*.7,.15)),('zp',g.mesh(zp,8000),(OC[0]-.4,OC[1]-1.36,.02)),('oo',g.mesh(oo,8000),(OC[0]+.7,OC[1]-.5,.02)),('nu',g.mesh(nu,3000),(OC[0]-.5,OC[1]+.0,.02)),('nol',nol,(OC[0]-.15,OC[1]+.25,.15))])

if __name__=='__main__':
    for n in sys.argv[1:] or ['node','skin','gastric','glom','retina','semtub','follicle']: globals()[n]()
