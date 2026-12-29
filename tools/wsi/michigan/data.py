import json,os
from PIL import Image
R='/home/claude/w/Virtual-Histology-Atlas/'; O=json.load(open('/home/claude/um/f2.json')); C={r['img'].lower():r for r in json.load(open('/home/claude/um/chk.json'))}
fix={250:('Erythroblast (nuclear extrusion)','أرومة حمراء (خروج النواة)','tissues_connective'),354:('Node of Ranvier (longitudinal section)',None,None),345:('Blood–thymus barrier',None,None),364:('Alveolus (blood–air barrier)',None,None),365:('Epidermis: details of the stratum spinosum',None,None),366:('Epidermis: details of the stratum granulosum and stratum corneum',None,None)}
W,H=150,112; G={}
for o in O:
    if o['i'] in fix:
        n,a,c=fix[o['i']]; o['n']=n; o['a']=a or o['a']; o['c']=c or o['c']
    if o['i'] in(43,46): o['s']='osteons / Haversian systems, lacunae for osteocytes, canaliculi, Volkmann canals'
    o['s']=o['s'].replace('canaliculus, Volkmann\'s / nutrient canals','canaliculi, Volkmann canals').replace('chorda tendinae','chordae tendineae').replace('chorda tendineae','chordae tendineae')
    G.setdefault(o['c'],[]).append(o)
out=[]; os.makedirs(R+'data-wsi/box',exist_ok=True)
for c,L in G.items():
    S=Image.new('RGB',(W*8,H*-(-len(L)//8)),(244,244,244))
    for q,o in enumerate(L):
        im=Image.open(f"/home/claude/um/th/{o['i']}.jpg").convert('RGB')
        if o['em']:
            w,h=im.size; im=im.crop((int(w*.16),int(h*.12),int(w*.84),int(h*.88)))
        im.thumbnail((W-6,H-6),Image.LANCZOS); S.paste(im,(q%8*W+(W-im.width)//2,q//8*H+(H-im.height)//2))
        u=C['/images/'+o['k']]['u']; out.append(dict(id=f"m{o['i']}",n=o['n'],a=o['a'],c=c,q=q,u=u,**{k:o[k] for k in('st','sp','s','x','em') if o[k]}))
    S.save(R+f'data-wsi/box/{c}.webp',quality=58,method=6)
SL=json.load(open(R+'data-wsi/index.json'))['slides']; S=Image.new('RGB',(W*8,H*-(-len(SL)//8)),(244,244,244))
for q,s in enumerate(SL):
    im=Image.open(R+f"data-wsi/{s['id']}.webp").convert('RGB'); im.thumbnail((W-6,H-6),Image.LANCZOS); S.paste(im,(q%8*W+(W-im.width)//2,q//8*H+(H-im.height)//2))
S.save(R+'data-wsi/box/gtex.webp',quality=60,method=6)
json.dump(dict(base='https://histologyslides.med.umich.edu/',slides=out),open(R+'data-wsi/michigan.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(out),sum(os.path.getsize(R+'data-wsi/box/'+f) for f in os.listdir(R+'data-wsi/box'))/1e6,os.path.getsize(R+'data-wsi/michigan.json'))
