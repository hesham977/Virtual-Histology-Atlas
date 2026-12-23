"""Corrections found in the image-by-image comparison of all texts and names with the reference books (ui37).
Usage: python3 fix_book.py DATA_DIR"""
import json, sys
D=sys.argv[1]; IP=f'{D}/index.json'; IDX=json.load(open(IP))
T='''h1898|microfilaments (4-6 nm)|microfilaments (5-9 nm)
h1906|intermediate filaments also stabilize adherent junctions between cells and attachment junctions between cells and the extracellular matrix|intermediate filaments also anchor the desmosomes between cells and the hemidesmosomes between cells and the extracellular matrix
h145|basal regions contains|basal regions contain
h2322|an initial a period|an initial period
h2085|Lipids droplets|Lipid droplets
h2132|a second period growth|a second period of growth
h1263|primary transcripts of RNA genes|primary transcripts of the ribosomal RNA genes
h1265|primary transcripts of RNA genes|primary transcripts of the ribosomal RNA genes
h1261|and the pars granulosa containing maturing|and the pars granulosa contains maturing
h3959|but consists of disk-like|but consist of disk-like
h29878|that lines all bone surfaces|that lines all internal bone surfaces
h10318|shows how growth in width occurs because of bone deposition on the inner and outer bony surfaces.|shows bone deposition on its inner and outer surfaces. Deposition under the periosteum makes the bone wider; deposition by the endosteum thickens its wall from within.
h10326|Inner and outer circumferential lamellae increase the diameter of the diaphysis to accommodate increasing body mass.|Outer circumferential lamellae increase the diameter of the diaphysis to accommodate increasing body mass; inner circumferential lamellae line the marrow cavity.
h4804|adenocorticotropes|adrenocorticotropes
h12645|fimbriaee|fimbriae
h12645|that envelope the ovary|that envelop the ovary
h6799|Intercalated ducts are initially lined by simple squamous epithelium which quickly becomes simple cuboidal.|Intercalated ducts are lined by a low simple cuboidal epithelium.
h31344|consistss|consists
h15809|also called benign prostatic hyperplasia, also called benign prostatic hypertrophy|also called benign prostatic hypertrophy
uzd15|They carry absorbed food to the liver.|They carry absorbed sugars and amino acids to the liver.
*0558211|enhanced by prolactin, while Sertoli cells provide negative feedback|enhanced by prolactin; testosterone itself inhibits LH release (negative feedback)
p2153_389|Appendix: mucus gland elements|Appendix: intestinal gland elements'''
L='''h1811|Inner mitochondria membrane|Inner mitochondrial membrane
p2065_177|Plasma cell-rich GC|Germinal center cells
p2065_181|Plasma cell-rich GC|Germinal center cells
p2065_182|Plasma cell-rich GC|Germinal center cells
p2065_181|B-cell-rich non-GC|Small lymphocytes of the mantle zone
p2065_182|B-cell-rich non-GC|Small lymphocytes of the mantle zone
p2153_385|Mucus gland|Intestinal gland
p2153_389|Mucus gland|Intestinal gland
p2079_316|Hofbauer cell|
p2153_389|Goblet cell|'''
where={}; data={}
for c in IDX['chapters']:
    data[c['id']]=json.load(open(f"{D}/{c['id']}.json"))
    for n,i in enumerate(data[c['id']]['items']): where[i['id']]=(c,n,i)
def find(k): return [k] if k[0]!='*' else [x for x in where if x.endswith(k[1:])]
touched=set()
def words(c,n,a,b):
    w=c['words'][n]
    if a.lower() in w: c['words'][n]=w.replace(a.lower(),b.lower()); return True
for l in T.split('\n'):
    k,a,b=l.split('|'); ids=find(k); assert len(ids)==1,(k,ids)
    c,n,i=where[ids[0]]; hit=0
    for f in ('desc','t'):
        if a in i[f]: i[f]=i[f].replace(a,b); hit+=1
        if f=='t': c['titles'][n]=i['t']
    print(k,'hit',hit,'words',words(c,n,a,b)); assert hit; touched.add(c['id'])
for l in L.split('\n'):
    k,a,b=l.split('|'); c,n,i=where[k]; m=[x for x in i['labels'] if x['t']==a]; assert m,(k,a)
    if b:
        for x in m: x['t']=b
    else: i['labels']=[x for x in i['labels'] if x['t']!=a]
    print(k,a,'->',b or '(removed)','words',words(c,n,a,b)); touched.add(c['id'])
for x in touched: json.dump(data[x],open(f'{D}/{x}.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(IDX,open(IP,'w'),ensure_ascii=False,separators=(',',':'))
