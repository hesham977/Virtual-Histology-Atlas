import sys,lv,numpy as np,json,os
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ProcessPoolExecutor
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20)
Image.MAX_IMAGE_PIXELS=None
def l1(n):
    p=f'l1/{n}.jpg'
    if not os.path.exists(p):
        L=lv.Z[n][1][1]; lv.crop(n,1,0,0,L['w'],L['h']).save(p,quality=88)
    return Image.open(p).convert('RGB')
def run(n,N=12,fw=812,fh=608):
    im=l1(n); W,H=im.size; s=16; a=np.asarray(im.resize((W//s,H//s),Image.BOX)).astype(float); sat=(a.max(2)-a.min(2))>18
    c=[]; w,h=fw//s,fh//s
    for y in range(0,H//s-h,h//2):
        for x in range(0,W//s-w,w//2):
            b=a[y:y+h,x:x+w]; t=sat[y:y+h,x:x+w].mean()
            if t<.6: continue
            g=b.reshape(-1,3); blk=b[:h//4*4,:w//4*4].reshape(4,h//4,4,w//4,3).mean((1,3)).reshape(16,3)
            c.append((x*s,y*s,np.r_[g.mean(0)/20,g.std(0)/12,np.sort(blk[:,0])/40,np.sort(blk[:,2])/40,t*3]))
    if len(c)<N:
        for y in range(0,H//s-h,h//2):
            for x in range(0,W//s-w,w//2):
                t=sat[y:y+h,x:x+w].mean()
                if .25<t<.6:
                    b=a[y:y+h,x:x+w]; g=b.reshape(-1,3); blk=b[:h//4*4,:w//4*4].reshape(4,h//4,4,w//4,3).mean((1,3)).reshape(16,3); c.append((x*s,y*s,np.r_[g.mean(0)/20,g.std(0)/12,np.sort(blk[:,0])/40,np.sort(blk[:,2])/40,t*3]))
    X=np.array([q[2] for q in c]); m=X.mean(0); sel=[int(((X-m)**2).sum(1).argmin())]
    while len(sel)<min(N,len(c)):
        d=((X[:,None]-X[sel][None])**2).sum(2).min(1)
        for i in np.argsort(-d):
            if all(abs(c[i][0]-c[j][0])>fw*.6 or abs(c[i][1]-c[j][1])>fh*.6 for j in sel): sel.append(int(i)); break
        else: break
    S=Image.new('RGB',(4*520,3*390),'black'); d=ImageDraw.Draw(S); P=[]
    for k,i in enumerate(sel):
        x,y=c[i][:2]; P.append((x,y)); q=im.crop((x,y,x+fw,y+fh)).resize((516,386),Image.LANCZOS); px,py=k%4*520,k//4*390; S.paste(q,(px,py))
        d.rectangle((px,py,px+34,py+24),fill='black'); d.text((px+4,py),str(k),fill='yellow',font=F)
        for g in range(1,4): d.line((px+g*129,py,px+g*129,py+7),fill='blue',width=2); d.line((px,py+g*96,px+7,py+g*96),fill='blue',width=2)
    S.save(f'sh/{n}.jpg',quality=84); return n,P
if __name__=='__main__':
    ns=sys.argv[1:] or list(lv.Z)
    with ProcessPoolExecutor(4) as ex: R=dict(ex.map(run,ns))
    o=json.load(open('sh/pos.json')) if os.path.exists('sh/pos.json') else {}; o.update(R); json.dump(o,open('sh/pos.json','w'))
