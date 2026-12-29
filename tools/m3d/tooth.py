"""Lower molar in its socket, cut lengthwise through both roots. Unit: 1 = 1 mm. x mesio-distal, y up, z towards the viewer; the front half (z > 0) is taken away."""
from sdf import *
g=Grid((-10.5,-21,-7.5),(10.5,8.5,.6),.085); x,y,z=g.x,g.y,g.z
def body(e=0):   # outer surface of the tooth, e: grown by e
    t=np.clip(y/7,0,1); a=4.35+1.25*np.sin(np.clip((y+.2)/6.2,0,1)*np.pi*.82)-.25*t; b=4.15+1.0*np.sin(np.clip((y+.2)/6.2,0,1)*np.pi*.82)-.2*t
    top=5.75+sum(1.15*np.exp(-(((x-cx)/1.75)**2+((z-cz)/1.7)**2)) for cx in(-2.75,0.15,2.85) for cz in(-2.5,2.5))-.55*np.exp(-(z/.7)**2)-.35*np.exp(-((x+1.2)/.45)**2)-.35*np.exp(-((x-1.5)/.45)**2)
    q=((np.abs(x)/a)**2.7+(np.abs(z)/b)**2.5)**(1/2.6)-1; side=q*4.2; crown=sI(sI(side,y-top,.9),-y-3.2,.5)
    d=np.clip((-np.maximum(y,-13.3)-1)/13.2,0,1); roots=9.
    for s in(-1,1):
        cx=s*(2.45+.55*np.sin(d*2.2))+.9*d**2.4; ra=2.05*(1-d**1.7)**.62+.02; rb=3.35*(1-d**1.9)**.6+.02; m_=np.minimum(ra,rb); lat=(np.sqrt(((x-cx)/ra)**2+(z/rb)**2)-1)*m_+m_; r=np.sqrt(np.maximum(lat,0)**2+np.minimum(y+13.3,0)**2)-m_; roots=np.minimum(roots,I(r,y+.6))
    trunk=I(((np.abs(x)/(4.35))**2.7+(np.abs(z)/4.15)**2.5)**(1/2.6)*4.2-4.2,y+.2,-y-3.1); return sU(sU(crown,trunk,.5),roots,.75)-e
T=body(); cej=.35+.35*np.cos(x*.62)      # border of enamel and root
th=np.clip((y-cej)/4.6,0,1)**.75*2.05    # enamel is thickest over the cusps
inner=T+np.maximum(th,.0); enam=I(T,-(inner),cej-y+.0*x); cut=z
ch=I(((np.abs(x)/2.45)**2.6+(np.abs(z)/2.0)**2.4)**(1/2.5)*2.1-2.1,y-(2.35+sum(.95*np.exp(-(((x-cx)/.75)**2+((z-cz)/.8)**2)) for cx in(-1.75,1.85) for cz in(-1.4,0,1.4))),-y-1.9); d=np.clip((-y-1)/13.2,0,1); P=ch
for s in(-1,1): cx=s*(2.45+.55*np.sin(d*2.2))+.9*d**2.4; r=.62*(1-d*.72); P=sU(P,I(np.sqrt((x-cx)**2+(z/1.7)**2)-r,y+.4,-14.6-y),.5)
root=I(T,y-cej); cth=.22+.55*np.clip((-y-6)/8,0,1); cem=I(root,-(T+cth),-P+0); dent=I(I(T,-P),I(-I(T,-inner,cej-y),I(-I(T,-(T+cth),y-cej),-9)))
dent=I(T,-P,np.where(y>cej,inner,T+cth)); crest=-2.1-.25*np.cos(x*.7)
pdl=I(T-.38,-T,y+1.15); sock=T-.38; block=I(np.abs(x)-9.6,np.abs(z)-6.6-.0*x,y-crest-.35*np.exp(-(np.maximum(np.abs(x)-6,0))**2),-19.3-y); block=sU(block,block,.2)
lam=I(block,-sock,I(-(-(sock-.55)),-9)); cort=I(block,-sock,-I(-(sock-.5),block+.75)); nb=noise(g,.9,3); spong=I(block+.7,-(sock-.48),np.abs(gyroid(g,1.62)+.5*nb)-.50); can=np.sqrt((y+17.6)**2+(z+.15)**2)-1.25
cort=I(cort,-(can)); spong=I(spong,-(can-.35)); canw=I(np.abs(can-.12)-.18,np.abs(x)-9.6)
gin=I(I(y-(1.15+.55*np.clip((np.abs(x)-4)/3,0,1)*np.exp(-((np.abs(x)-7.6)/2.4)**2)*2.2-.0),-(T-.06)),-(block-.0),np.abs(x)-9.6,np.abs(z)-7.1,-5.2-y); gin=I(gin,-(I(T-.30,-y+.15)))
D=lambda f,n: g.mesh(I(f,cut),n)
apex=[(-2.45-.55*np.sin(2.2)+.9,-14.2),(2.45+.55*np.sin(2.2)+.9,-14.2)]
cxf=lambda s,yy:(lambda d:s*(2.45+.55*np.sin(d*2.2))+.9*d**2.4)(np.clip((-yy-1)/13.2,0,1))
def branch(dx,dz,r,sd):
    L=[]
    for s in(-1,1):
        ys=[-17.2,-15.6,-14.0,-12.5,-9.5,-6.5,-3.5,-1.2,.5]; L.append(tube([(cxf(s,yy)+dx*(1.0 if yy>-14 else 1.6)*(.55 if yy<-11 else 1),yy,-.10+dz) for yy in ys]+[(s*1.55+dx*1.6,1.7,-.12+dz)],[r*1.1]*2+[r]*7+[r*.5],8,6))
        for k,(ex,ey) in enumerate(((s*2.25,2.75),(s*.7,1.85),(s*1.3,2.15))): L.append(tube([(s*1.7+dx,.4,-.1+dz),(s*1.6+dx+.2*(k-1),1.2,-.12+dz),(ex*.8+dx*.8,ey,-.15+dz)],[r*.7,r*.55,r*.25],7,6))
    return L
trunkx=lambda dy,dz,r: tube([(-9.6,-17.6+dy,-.35+dz),(-4,-17.55+dy,-.3+dz),(2,-17.65+dy,-.35+dz),(9.6,-17.6+dy,-.35+dz)],r,12,10)
def link(dy,dz,r,dx): return [tube([(cxf(s,-14)+dx*1.6-1.2*0,-17.6+dy,-.3+dz),(cxf(s,-14)+dx*1.5,-16.9,-.25),(cxf(s,-14)+dx*1.3,-15.9,-.15)],r,8,6) for s in(-1,1)]
art=join(branch(-.27,.05,.11,1)+[trunkx(.42,.25,.28)]+link(.42,.25,.12,-.24)); vei=join(branch(0,.07,.125,2)+[trunkx(-.38,.25,.34)]+link(-.38,.25,.14,.02)); ner=join(branch(.27,.05,.10,3)+[trunkx(.05,-.42,.38)]+link(.05,-.42,.12,.27))
parts=[('enamel',D(enam,26000),(3.9,5.2,0)),('dentin',D(dent,30000),(3.55,1.3,0)),('pulp',D(P,14000),(-.6,.7,0)),('canal',g.mesh(I(P,cut,y+2.4),9000),(cxf(1,-8.5)+.1,-8.5,0)),('cement',D(cem,22000),(cxf(-1,-12.5)-.75,-12.5,0)),('pdl',D(pdl,24000),(cxf(1,-9.5)+1.92,-9.5,.02)),('lamina',D(cort,30000),(7.4,-2.7,0)),('spongy',D(spong,60000),(-7.2,-11.5,0)),('gum',D(gin,20000),(-6.6,.8,0)),('canalm',D(canw,9000),(8.6,-16.35,0)),('artery',art,(-8.8,-17.1,.1)),('vein',vei,(-7.6,-18.0,.1)),('nerve',ner,(cxf(1,-6)+.27,-6,0))]
pulpc=I(P,-(y+2.4)); parts[2]=('pulp',D(pulpc,14000),(-.6,.9,0))
if __name__=='__main__': pack('tooth',parts); [print(i,len(m.faces),m.bounds.round(1).tolist()) for i,m,_ in parts]
