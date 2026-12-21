"""Build SecondLook items: clean image (first frame), step overlays (RGBA sprite), cleaned OCR text.
Usage: python3 build_sl.py META MEDIA OUT_DIR  -> OUT_DIR/img, OUT_DIR/lab, OUT_DIR/sl_items.json"""
import json,re,sys,os,numpy as np,cv2
from PIL import Image
from wordfreq import zipf_frequency as zf
from rapidfuzz import process, distance
META,MED,OUT=sys.argv[1:4]
R=json.load(open(META)); OC=json.load(open(sys.argv[4]))
import difflib
os.makedirs(f'{OUT}/img',exist_ok=True); os.makedirs(f'{OUT}/lab',exist_ok=True)
# vocabulary: Digital Histology text + search terms of every note
voc=set()
for f in os.listdir('/home/claude/histo-site/data-histo'):
    if f.endswith('.json') and f!='index.json':
        for it in json.load(open('/home/claude/histo-site/data-histo/'+f))['items']:
            for s in [it['t'],it['desc']]+[l['t'] for l in it['labels']]:
                voc.update(w.lower() for w in re.findall(r"[A-Za-zÀ-ÿ'-]{3,}",s))
for r in R: voc.update(w.strip().lower() for w in r['terms'].split(','))
voc={w for w in voc if w}
vl=sorted(voc)
FIX={'Gl':'GI','Lieberkiihn':'Lieberkühn','Lieberkihn':'Lieberkühn','Lieberkuhn':'Lieberkühn'}
def fixword(w):
    if w in FIX: return FIX[w]
    core=re.sub(r"^[^A-Za-z]+|[^A-Za-z]+$","",w)
    if len(core)<4: return w
    lo=core.lower()
    if lo in voc or zf(lo,'en')>2.0: return w
    if len(lo)>9 and core.isalpha():
        for i in range(4,len(lo)-3):
            if (lo[:i] in voc or zf(lo[:i],'en')>3) and (lo[i:] in voc or zf(lo[i:],'en')>3) and len(lo[i:])>=4:
                return w.replace(core,core[:i]+'/'+core[i:])
    m=process.extractOne(lo,vl,scorer=distance.Levenshtein.distance,score_cutoff=2 if len(lo)>6 else 1)
    if m:
        rep=m[0]
        if core[0].isupper(): rep=rep[0].upper()+rep[1:]
        return w.replace(core,rep)
    return w
def clean(t):
    out=[]
    for ln in t.split('\n'):
        ln=re.sub(r'[|_«»©®“”~=+*<>{}\[\]\\]',' ',ln)
        ln=re.sub(r'^[\s\-—–.,;:\'`"]+','',ln); ln=re.sub(r'\s+',' ',ln).strip()
        letters=sum(ch.isalpha() for ch in ln)
        if letters<3 or letters<0.5*len(ln.replace(' ','')): 
            if re.fullmatch(r'\d{1,3}',ln): out.append(ln)
            continue
        # drop short garbage words at line edges
        ws=ln.split(' ')
        while ws and len(ws[0])<=2 and not ws[0].isdigit() and ws[0].lower() not in ('a','i','an','of','in','is','to','or','on','at','by','as','it','no','we','be') : ws=ws[1:]
        while ws and len(ws[-1])<=1 and ws[-1].lower() not in ('a','i') and not ws[-1].isdigit(): ws=ws[:-1]
        if ws:
            real=[w for w in (re.sub(r'[^A-Za-z]','',x).lower() for x in ws) if len(w)>=3]
            good=sum(1 for w in real if w in voc or zf(w,'en')>2.5)
            if real and good<0.7*len(real): continue
            out.append(' '.join(fixword(w) for w in ws))
    s=' '.join(out)
    s=re.sub(r'(\w)- (\w)',r'\1\2',s)          # hyphenated line breaks
    s=re.sub(r'\s+([?.,;:)])',r'\1',s); s=re.sub(r'\(\s+','(',s)
    return s.strip()
def sentences(s): return [x.strip() for x in re.split(r'(?<=[?.])\s+',s) if x.strip()]
BAD=re.compile(r'courtesy|copyright|rhodin|©\s*(?:the\s+)?u|university of california|ucl ear|university of delaware',re.I)
items=[]; skip={'gray':0,'credit':0}
for r in R:
    raw=r['q']+' '+r['full']+' '.join(r['steps'])
    if BAD.search(raw): skip['credit']+=1; continue
    if r['chroma']<12: skip['gray']+=1; continue
    sid=f"s{r['nid']}"
    A=[np.array(Image.open(MED+x).convert('RGB')) for x in r['frames']]
    Image.fromarray(A[0]).save(f'{OUT}/img/{sid}.webp','WEBP',quality=70,method=5)
    fo=[clean(t) for t in OC[str(r['nid'])]]
    q=fo[0] or clean(r['q']); full=fo[-1] or clean(r['full'])
    tl=sentences(q)
    title=(tl[0] if tl else '') or r['deck'][3:]
    if len(title)>95: title=title[:92].rsplit(' ',1)[0]+'…'
    labs=[]; tiles=[]
    for k in range(1,len(A)):
        d=np.abs(A[k].astype(int)-A[k-1].astype(int)).sum(2)>36
        if d.sum()<20: continue
        d=cv2.dilate(d.astype('uint8'),np.ones((3,3),np.uint8))>0
        ys,xs=np.where(d); x0,y0,x1,y1=xs.min(),ys.min(),xs.max()+1,ys.max()+1
        rgba=np.dstack([A[k][y0:y1,x0:x1],(d[y0:y1,x0:x1]*255).astype('uint8')])
        a,b=fo[k-1].split(),fo[k].split(); sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
        txt=' '.join(' '.join(b[j1:j2]) for op,i1,i2,j1,j2 in sm.get_opcodes() if op in('insert','replace') and j2-j1>0)
        txt=re.sub(r"[‘’'`]",'',txt) if txt.startswith(('‘','’',"'",'`')) else txt
        tk=txt.split()
        for j in range(min(3,len(tk))):
            if tk[j][:1].isupper() or tk[j][:1].isdigit() or tk[j][:1]=='(':
                tk=tk[j:]; break
        txt=' '.join(tk).strip(' .,;:') or f'Step {len(labs)+1}'
        if len(txt)>140: txt=txt[:137].rsplit(' ',1)[0]+'…'
        labs.append({'t':txt,'l':0,'x':int(x0),'y':int(y0),'w':int(x1-x0),'h':int(y1-y0)}); tiles.append(rgba)
    if not labs: continue
    # pack tiles vertically into a sprite (max width = image width)
    W=max(t.shape[1] for t in tiles); H=sum(t.shape[0] for t in tiles)
    sp=np.zeros((H,W,4),np.uint8); y=0
    for L,t in zip(labs,tiles):
        sp[y:y+t.shape[0],:t.shape[1]]=t; L.update(sx=0,sy=y,sw=t.shape[1],sh=t.shape[0]); y+=t.shape[0]
    Image.fromarray(sp,'RGBA').save(f'{OUT}/lab/{sid}.webp','WEBP',quality=72,alpha_quality=70,method=5)
    items.append({'id':sid,'deck':r['deck'],'due':r['due'],'t':title,'desc':full,'w':int(r['w']),'h':int(r['h']),'labels':labs,'mic':r['mic']})
json.dump(items,open(f'{OUT}/sl_items.json','w'))
print(len(items),skip)
