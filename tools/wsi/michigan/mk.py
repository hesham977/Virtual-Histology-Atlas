import json,re,collections
o,m=json.load(open('lst.json')); C={r['img'].lower():r for r in json.load(open('chk.json'))}
EX={'drexel_virtual_slides/cardiovascular/mcp35_20x_crop.zif':'Artery and vein, 20X','histology/basic tissues/cartilage and bone/051_histo_40x.zif':'Ground section of compact bone, longitudinal section, 40X','histology/cardiovascular system/098he_histo_40x.zif':'Right heart wall, H&E, 40X','histology/digestive system/oral region/114tric_histo_40x.zif':'Fetal palate, Masson trichrome stain, 40X'}
out=[]
ST=[(r"H ?& ?E and silver",'H&E and silver'),(r"H ?& ?E",'H&E'),(r"aldehyde fuchsin and Masson",'Aldehyde fuchsin and Masson'),(r"aldehyde fuchsin",'Aldehyde fuchsin'),(r"Weigert[’']s aldehyde",'Weigert aldehyde'),(r"Masson",'Masson trichrome'),(r"Mallory",'Mallory'),(r"trichrome",'Trichrome'),(r"Verhoeff",'Verhoeff'),(r"Van Gieson",'Van Gieson'),(r"PAS ?& ?azure",'PAS and azure'),(r"PAS/Pb",'PAS and lead hematoxylin'),(r"\bPAS\b",'PAS'),(r"Luxol",'Luxol fast blue'),(r"Giemsa",'Giemsa'),(r"mucicarmine",'Mucicarmine'),(r"silver",'Silver'),(r"gold",'Gold'),(r"TB&E",'Toluidine blue and eosin'),(r"methylene blue",'Methylene blue'),(r"chrome alum",'Chrome alum hematoxylin and phloxine'),(r"injected|injection",'Vessels injected'),(r"stained blue",'Blue nerve cell stain')]
SP=[(r"\bhuman\b|\bhomo\b",'Human'),(r"monkey",'Monkey'),(r"rabbit",'Rabbit'),(r"\brat\b",'Rat'),(r"guinea pig",'Guinea pig'),(r"\bpig\b",'Pig'),(r"sheep",'Sheep'),(r"canine",'Dog')]
def ch(p,d):
    d=d.lower(); p=p.lower()
    T=[('organs_eye_ear',r'\beye|cochlea|inner ear|petrous|corti|cornea|iris|ciliary body|retina')]
    return p
for im,i,d in o+[(x,'','') for x in m]:
    k=im.replace('/images/',''); d=d or EX.get(k,''); em='emsmall' in k or 'emicrographs' in k
    h=re.split(r'\s*[(:]',d)[0]; par=re.search(r'\((.*)',d) ; s=par[1] if par and not em else ''
    st=next((v for r,v in ST if re.search(r,h+' '+k+(' ' if em else d[:0]),re.I)),''); sp=next((v for r,v in SP if re.search(r,h,re.I)),'')
    out.append([k,i,h,st,sp,s,int(em)])
json.dump(out,open('p1.json','w'),ensure_ascii=False)
U=collections.Counter(); 
for k,i,h,st,sp,s,em in out:
    if em: continue
    n=', '.join(x for x in re.split(r',\s*',h) if not re.search(r'H ?& ?E|stain|\d\d? ?X\b|Masson|trichrome|\bPAS\b|Mallory|silver|^H&E|human$|monkey$|rabbit$|^homo|^rat$|guinea pig$|^pig$|^\d|canine$|^40X',x.strip(),re.I) or x is None)
    U[n]+=1
print(len(U)); print(' ; '.join(f'{a}={b}' for a,b in U.items()))
