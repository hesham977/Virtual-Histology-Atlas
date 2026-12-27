"""Wall between two alveoli with the blood-air barrier, cut at z = 0 and seen from the front: thin side of the capillaries above, thick side below. About 1 unit = 1 micrometre for the cells; the thin layers are drawn thicker."""
from sdf import *
A=np.array; g=Grid((-17.5,-7.2,-11),(17.5,10.6,.12),.115); x,y,z=g.x,g.y,g.z; cut=I(z,-10.7-z); C=[(-6.2,.6),(4.2,.6)]; wob=.35*np.sin(z*.35+1)
circ=lambda c,r,e=1.: np.sqrt((x-c[0]-wob)**2+((y-c[1])*e)**2)-r
caps=U(*[circ(c,0) for c in C]); S=sU(caps-3.72,np.abs(y+1.15)-1.75,1.3)
for c in C: S=sU(S,np.sqrt((x-c[0]-wob)**2+(y+.75)**2)-3.95,.9)
pore=np.sqrt((x+13.2)**2+(z+1.6)**2)-(1.55+.10*(y+1.1)**2); S=sI(S,-pore,.9)
t2=(np.sqrt(((x-11.6)/2.7)**2+((y-2.3)/2.75)**2+((z+2.3)/3.6)**2)-1)*2.7
lum=caps-3.18; endo=I(caps-3.44,-lum); nE=U(*[(np.sqrt(((x-c[0]-wob-a)/1.35)**2+((y-c[1]-b)/.62)**2+((z+q)/1.9)**2)-1)*.7 for c,a,b,q in ((C[0],-1.1,-2.75,1.2),(C[1],.9,-2.8,1.0))]); endo=sU(endo,I(nE-.25,caps-3.44),.25); lum=I(lum,-(nE-.22))
bl_e=I(caps-3.60,-(caps-3.44)); bl_a=I(S,-(S+.17)); film=I(S-.62,-(S-.42),-(t2-.12))
t1=I(S-.40,-S,-(t2-.03)); n1=(np.sqrt(((x+1.0)/1.7)**2+((y-1.05)/.72)**2+((z+1.3)/2.0)**2)-1)*.8; t1=sU(t1,I(n1-.28,-S),.3); film=I(film,-(n1-.6))
inter=I(S+.17,-(caps-3.60)); T2=I(t2,-S); nuc2=(np.sqrt(((x-11.4)/1.25)**2+((y-1.9)/1.1)**2+((z+1.6)/1.7)**2)-1)*1.1
LBp=[(10.0,3.2,-.35),(12.9,3.3,-.3),(11.5,4.0,-.5),(13.3,2.0,-.6),(9.75,1.75,-.5)]; lb=U(*[np.abs(np.abs(ball(g,p,.36))-.17)-.075 for p in LBp]); lb=U(lb,*[ball(g,p,.14) for p in LBp]); holes=U(*[ball(g,p,.66) for p in LBp]); T2=I(T2,-I(holes,-1),-I(nuc2,9e9*0+nuc2)); lb=I(lb,cut+.02)
fib=(np.sqrt(((x+.9)/2.7)**2+((y+1.6)/.62)**2+((z+1.2)/1.5)**2)-1)*.62; nF=(np.sqrt(((x+.9)/1.15)**2+((y+1.6)/.36)**2+((z+1.0)/.9)**2)-1)*.4
fibs=lambda ys,zs,a,ph: tube([(u,ys+a*np.sin(u*.75+ph),zs) for u in np.linspace(-11,15.5,34)],.15,4,7)
inter=I(inter,-fib); EL=join([fibs(-2.55,-.05,.16,0),fibs(-2.45,-3.4,.2,1.2),fibs(-2.6,-6.6,.18,2.2)]); CO=join([tube([(u,-1.35+d*.2+.12*np.sin(u+d),-.03-.0*d) for u in np.linspace(7.6,16.6,16)],.10,3,6) for d in range(5)]+[tube([(u,-1.5+d*.22,-.03) for u in np.linspace(-11.2,-9.9,5)],.10,3,6) for d in range(5)])
mc=(np.sqrt(((x+3.2)/3.1)**2+((y-5.6)/1.75)**2+((z+4.2)/2.7)**2)-1)*1.9+.75*noise(g,1.5,5); mac=I(mc,-(S-.65)); nm=(np.sqrt(((x+3.4)/1.2)**2+((y-6.9)/.95)**2+((z+2.7)/1.)**2)-1)*.95
def rbc(c,ax_,R=2.65):
    th=np.linspace(0,np.pi,40); r=R*np.sin(th); h=R*.5*(.21+1.0*np.sin(th)**2*0+0)*0+np.sqrt(np.clip(1-(r/R)**2,0,1))*(.10*3.91+1.0*(r/R)**2*3.91-.56*(r/R)**4*3.91)*R/3.91*np.sign(np.cos(th)); P=np.c_[r,h]; m=trimesh.creation.revolve(P,sections=40); m.fix_normals(); m.apply_transform(trimesh.geometry.align_vectors([0,0,1],A(ax_,float)/np.linalg.norm(ax_))); m.apply_translation(c); return m
RB=join([rbc((-6.2,.75,-1.55),(.25,.35,1)),rbc((4.3,.7,-2.4),(-.75,.3,1)),rbc((-6.1,.6,-6.5),(1,.2,.6)),rbc((4.2,.7,-7.2),(.1,1,.4))]); D=lambda f,n: g.mesh(I(f,cut),n)
parts=[('film',D(film,26000),(1.6,3.35,0)),('t1',D(t1,42000),(-9.2,3.2,-.1)),('nuc1',D(n1,2500),(-1.0,1.05,0)),('bla',D(bl_a,40000),(8.1,.6,0)),('ble',D(bl_e,26000),(-2.75,0,0)),('endo',D(endo,36000),(-9.4,.4,0)),('plas',D(lum,20000),(5.9,-1.2,0)),('rbc',RB,(-5.4,1.4,-.7)),('int',D(inter,40000),(1.4,-2.3,0)),('fib',D(fib,7000),(.9,-1.6,0)),('el',EL,(6.4,-2.6,.1)),('col',CO,(14.6,-1.0,0)),('t2',D(T2,16000),(13.1,1.2,0)),('nuc2',D(nuc2,3500),(11.4,1.9,0)),('lb',D(lb,16000),(11.5,4.0,0)),('mac',D(mac,16000),(-3.2,6.4,-1.9)),('pore',g.mesh(I(pore+1.3,S+.3 if 0 else np.abs(y+1.1)-2.7,cut),1500),(-13.2,-1.1,0))]
if __name__=='__main__': pack('barrier',parts,'/home/claude/r/h/vha/data-m3d'); [print(i,len(m.faces),m.bounds.round(1).tolist()) for i,m,_ in parts]
