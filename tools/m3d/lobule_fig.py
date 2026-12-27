import cairocffi as cairo,numpy as np; from PIL import Image
W,H=1440,1000; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); rng=np.random.default_rng(4); L=[]
hx=lambda h:[int(h[i:i+2],16)/255 for i in(1,3,5)]
def col(h,a=1): c.set_source_rgba(*hx(h),a)
def spl(P,close=False,n=24):
    P=[np.array(p,float) for p in P]; N=len(P); g=(lambda i:P[i%N]) if close else (lambda i:P[min(max(i,0),N-1)]); O=[]
    for i in range(N if close else N-1):
        a,b,d,e=g(i-1),g(i),g(i+1),g(i+2)
        for t in np.linspace(0,1,n,endpoint=False): O.append(.5*((2*b)+(d-a)*t+(2*a-5*b+4*d-e)*t*t+(3*b-a-3*d+e)*t**3))
    if not close: O.append(P[-1])
    return np.array(O)
def path(Q,close=False):
    c.new_path(); c.move_to(*Q[0]); [c.line_to(*q) for q in Q[1:]]; close and c.close_path()
def stroke(P,h,w,edge=None,ew=4,smooth=True):
    Q=spl(P) if smooth else P; c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if edge: path(Q); col(edge); c.set_line_width(w+ew); c.stroke()
    path(Q); col(h); c.set_line_width(w); c.stroke()
col('#fbf4ee'); c.paint()
# three lobules on the pleura; the middle one is drawn in full
def alv(poly,n,seed):
    r=np.random.default_rng(seed); from matplotlib.path import Path; pp=Path(poly); lo,hi=poly.min(0),poly.max(0)
    c.save(); path(poly,True); c.clip(); col('#f6d9cf'); c.paint(); P=[]
    st=34; 
    for j,y in enumerate(np.arange(lo[1]-20,hi[1]+20,st*.86)):
        for x in np.arange(lo[0]-20+(j%2)*st/2,hi[0]+20,st): P.append((x+r.normal(0,3),y+r.normal(0,3)))
    for x,y in P: c.new_path(); c.arc(x,y,st*.455,0,7); col('#fdf3ee'); c.fill_preserve(); col('#e0a596'); c.set_line_width(2.4); c.stroke()
    c.restore()
ply=880
mid=spl([(330,ply),(300,640),(360,360),(520,215),(720,165),(930,215),(1080,370),(1135,640),(1100,ply)]); mid=np.vstack([mid,[(330,ply)]])
lf=np.array([(-30,ply),(-30,150),(180,130),(400,240),(335,350),(275,640),(300,ply)],float); rt=np.array([(1470,ply),(1470,150),(1250,130),(1050,240),(1110,360),(1165,640),(1130,ply)],float); top=np.array([(200,-30),(1240,-30),(1230,115),(1040,215),(930,185),(720,135),(520,185),(410,225),(200,110)],float)
col('#ead9b6'); c.rectangle(0,0,W,ply+14); c.fill(); [alv(p,0,k) for k,p in enumerate((lf,rt,top))]; c.save(); path(lf,True); col('#fbf4ee',.45); c.fill(); path(rt,True); col('#fbf4ee',.45); c.fill(); path(top,True); col('#fbf4ee',.45); c.fill(); c.restore(); alv(mid,0,9)
# pleura
col('#ead9b6'); c.rectangle(0,ply,W,34); c.fill(); stroke([(0,ply+38),(W,ply+38)],'#7fa9b0',9,smooth=False); 
# one acinus tinted
ac=spl([(470,470),(420,600),(450,740),(560,790),(650,700),(640,560),(570,480)],True); path(ac,True); col('#7fc97f',.30); c.fill_preserve(); col('#2f8f4a'); c.set_line_width(4); c.set_dash([14,9]); c.stroke(); c.set_dash([])
# airways and artery
E_,I_='#b86f5e','#fdf7f3'
def air(P,w): stroke(P,I_,w,E_,10)
br={'main':[(700,-10),(706,120),(716,250),(724,360)],'l':[(724,360),(650,430),(590,500),(560,560)],'r':[(724,360),(800,440),(860,520),(890,600)],'m':[(724,360),(735,470),(728,560),(730,650)],'l2':[(560,560),(520,620),(500,690)],'l3':[(560,560),(585,630),(580,710)],'r2':[(890,600),(960,650),(985,720)],'r3':[(890,600),(870,680),(880,760)],'r4':[(800,440),(890,440),(970,470)],'l4':[(650,430),(540,410),(460,430)]}
wd=dict(main=46,l=30,r=30,m=30,l2=17,l3=17,r2=17,r3=17,r4=22,l4=20)
of=lambda P,d:[(x+d[0],y+d[1]) for x,y in P]; AR='#4f74c4'
for k in br: stroke(of(br[k],(42 if k=='main' else 26,-4 if k!='main' else 0)),AR,{46:26,30:15}.get(wd[k],8))
for k in br:
    if k!='main': air(br[k],wd[k])
air(br['main'],46); 
for k in ('l','r','m','l2','l3','r2','r3','r4','l4'): path(spl(br[k])); col(I_); c.set_line_width(wd[k]); c.stroke()
# lymph vessels: beside the airway, in the septa and below the pleura
LY='#58a84a'
stroke(of(br['main'],(-42,0)),LY,8); stroke(of(br['l'],(-26,-14)),LY,6); stroke(of(br['r'][1:],(-27,20)),LY,6)
VE='#d2453d'
sl=[(312,ply+8),(283,640),(345,352),(505,200),(600,165),(650,60),(655,-10)]; sr=[(1118,ply+8),(1150,640),(1096,362),(935,198),(860,170),(810,60),(800,-10)]
stroke(sl,VE,15); stroke(sr,VE,15); stroke(of(sl[:5],(12,4)),LY,6); stroke(of(sr[:5],(-12,4)),LY,6)
stroke([(400,700),(350,680),(300,660)],VE,8); stroke([(1020,620),(1090,610),(1142,600)],VE,8)
stroke([(x,ply+18+6*np.sin(x/37)) for x in range(-10,W+20,12)],LY,7); [stroke([(x,ply+18),(x+30,ply+27),(x+60,ply+16)],LY,4) for x in range(20,W,150)]
P=[('Bronchiole of the lobule',716,250),('Branch of the pulmonary artery',760,200),('Terminal bronchiole',662,418),('Pulmonary acinus',470,700),('Interlobular septum',1126,770),('Pulmonary vein in the septum',1150,640),('Septal lymphatic vessel',1084,372),('Peribronchovascular lymphatic vessel',664,120),('Subpleural lymphatic plexus',930,ply+18),('Visceral pleura',560,ply+38),('Alveoli',1010,560)]
s.flush(); a=np.ndarray((H,W,4),np.uint8,s.get_data())[:,:,[2,1,0]]; Image.fromarray(a).save('/home/claude/r/h/lung-lobule.webp',quality=88); Image.fromarray(a).resize((900,625)).save('/tmp/lob.png')
import json; json.dump([[n,round(x/W*100,1),round(y/H*100,1)] for n,x,y in P],open('/home/claude/r/h/lob.json','w'))
