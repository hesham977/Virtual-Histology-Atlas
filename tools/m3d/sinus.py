"""A sinusoid of the liver between two plates of hepatocytes, cut lengthwise at z = 0 and seen from the front. About 1 unit = 2 micrometres; the thin layers are drawn thicker."""
from sdf import *
A=np.array; g=Grid((-17,-14.6,-9.5),(17,14.6,.12),.125); x,y,z=g.x,g.y,g.z; cut=I(z,-9.2-z); ay=np.abs(y); r=np.sqrt(y*y+(z*.92)**2)+.25*np.sin(x*.55)
R0=4.35; lum=r-R0; W=11.2                                                       # one hepatocyte is W wide
cx=[-W,0,W]; cell=np.full(x.shape,1e9,np.float32)
off=np.where(y>0,0.,W/2).astype(np.float32); u=np.abs((x-off+W*2.5)%W-W/2)         # half distance to the nearest border between two cells
border=W/2-u if 0 else u*0+np.minimum((x-off+W*2.5)%W,W-(x-off+W*2.5)%W)
zz=np.minimum((z+W*2+3.6)%W,W-(z+W*2+3.6)%W); gap=np.minimum(border,zz)-.09
plate=sI(-(r-5.75),ay-14.0,.6); hepS=sI(plate,-gap,.5); yc=10.1
canx=np.sqrt(np.minimum(border,99)**2+(ay-yc)**2); canz=np.sqrt(zz**2+(ay-yc)**2); can=np.minimum(canx,canz); hepS=sI(hepS,-(can-.95),.35)
mv=np.sin(x*4.1+.6*np.sin(z))*np.sin(np.arctan2(y,z)*24)*.30; ssurf=I(hepS,-(hepS+.42),r-6.55); ssurf=sU(ssurf,I(r-5.75+0*x,-(r-5.15-mv),-(hepS-.75)),.15); body=I(hepS,-(ssurf-.02))
csurf=I(can-1.3,-(can-.92),-gap*0-9); csurf=I(csurf,ay-13.9); lumc=can-.62; tj=I(np.minimum(border,zz)-.30,np.abs(np.abs(ay-yc)-1.55)-.32,ay-13.9,-(r-6.2))
dis=I(r-5.72,-(r-R0-.36),-(ssurf-.03)); th=np.arctan2(y,z); fen=np.sqrt((((x*1.0+3)%1.05)-.52)**2+((((th*R0)+20)%1.05)-.52)**2)-.24; pat=np.sin(x*.62+1)*np.sin(th*2.3+.5)-.05
endo=I(r-R0-.30,-(r-R0),-np.maximum(fen,pat)); nE=(np.sqrt(((x-6.8)/2.5)**2+((y-3.95)/.85)**2+((z+1.2)/1.8)**2)-1)*.9; endo=sU(endo,I(nE-.25,r-R0-.3),.3); lum=I(lum,-(nE-.25))
st=(np.sqrt(((x+6.3)/2.7)**2+((y+5.35)/.92)**2+((z+.9)/2.0)**2)-1)*.95; dr=[(-7.4,-5.4,-.35),(-5.5,-5.25,-.3),(-6.5,-5.75,-.5),(-4.7,-5.5,-.6)]; drop=U(*[ball(g,p,.47) for p in dr]); nS=(np.sqrt(((x+6.35)/.8)**2+((y+5.0)/.36)**2+((z+.9)/.8)**2)-1)*.4
arms=join([tube([(-8.6,-5.2,-.9),(-11,-5.05,-.7),(-13.5,-5.1,-.3)],[.36,.22,.12],14,7),tube([(-4.0,-5.2,-.9),(-1.6,-5.05,-.5),(.8,-5.1,-.2)],[.36,.22,.12],14,7),tube([(-8.2,-4.9,-2),(-10,-3.6,-3.4),(-12,-1.8,-4.6)],[.3,.2,.12],14,7)])
body=I(body,-(st-.12)); ssurf=I(ssurf,-(st-.12)); dis=I(dis,-st)
k=(np.sqrt(((x-.2)/2.7)**2+((y+1.9)/1.35)**2+((z+2.4)/1.9)**2)-1)*1.5+.28*noise(g,1.1,4); kf=join([tube([(2.3,-2.2,-2),(4.1,-3.2,-1.6),(5.3,-4.15,-1.2)],[.55,.35,.2],14,8),tube([(-1.9,-2.2,-2.2),(-3.2,-3.3,-1.8),(-3.9,-4.1,-1.4)],[.5,.32,.2],14,8),tube([(.6,-.7,-2.4),(1.4,1.2,-3.0),(1.2,3.0,-3.0)],[.5,.28,.15],14,8)])
nuc=np.full(x.shape,1e9,np.float32)
for s in (1,-1):
    for c in cx+[W*1.5]*0: 
        X=c+(0 if s>0 else W/2); nuc=np.minimum(nuc,ball(g,(X,s*10.1,-.7),2.0))
body=I(body,-(nuc)); from barrier import rbc
RB=join([rbc((-9.2,.7,-2.0),(1,.4,.5),1.9),rbc((9.6,-.9,-2.2),(-.8,.5,.7),1.9),rbc((13.4,1.0,-2.4),(.6,1,.3),1.9)]); fibers=join([tube([(u,s*(5.35+.12*np.sin(u*1.3)),-.02) for u in np.linspace(-16.5,16.5,60) if s>0 or not -9.2<u<-3.2] if 0 else [(u,5.3+.15*np.sin(u*1.3),-.04) for u in np.linspace(-16.5,16.5,60)],.11,3,6) for s in (1,)]+[tube([(q,5.35*np.cos(a),5.35*np.sin(a)/.92) for a in np.linspace(np.pi+.2,2*np.pi-.05,16)] ,.09,3,6) for q in (-13,-1.5,3.5,12.2)])
D=lambda f,n: g.mesh(I(f,cut),n)
parts=[('hep',D(body,60000),(-2.4,8.2,0)),('nuc',D(nuc,9000),(0,10.1,0)),('ssurf',D(ssurf,90000),(9.2,6.0,0)),('csurf',D(csurf,36000),(5.6,11.2,0)),('canal',D(lumc,16000),(5.6,10.1,0)),('tj',D(tj,9000),(5.75,11.75,0)),('dis',D(dis,50000),(-10.6,5.2,0)),('endo',D(endo,60000),(7.2,4.0,0)),('lum',D(lum,14000),(6.0,.6,0)),('rbc',RB,(-9.2,.7,-.6)),('kup',join([D(k,12000),kf]),(.2,-1.9,-.8)),('stel',join([D(I(st,-(drop),-nS),9000),arms]),(-8.4,-5.1,-.1)),('drop',D(drop,4000),(-5.5,-5.25,0)),('ret',fibers,(3.0,5.3,0))]
if __name__=='__main__': pack('sinus',parts,'/home/claude/r/h/vha/data-m3d'); [print(i,len(m.faces),m.bounds.round(1).tolist()) for i,m,_ in parts]
