import json,lv,os,gzip,numpy as np,sys
from points import PT
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
R='/home/claude/w/Virtual-Histology-Atlas/'
MOVE={'coronary0':(-45,45),'coronary2':(-60,10),'endocervix0':(-75,0),'ileum0':(-95,0),'ileum23':(-20,60),'kidcortex1':(140,-55),'kidcortex3':(-30,0),'skinleg2':0,'testis2':(-105,0),'thyroid4':(35,45),'nerve1':(70,-35),'colon5':(70,0),'colon6':(100,60),'vagina4':(110,0),'spleen5':(-14,0),'sigmoid4':(-45,40),'tube3':0,'skinhair6':0,'bronchus1':0,'endocervix2':0,'coronary3':(-40,0)}
NEWXY={'skinleg2':(1340,130),'tube3':(705,172),'skinhair6':(1640,172),'bronchus1':(1590,800),'endocervix2':(330,920)}
NAME={'endocervix2':'Endocervical glands lined by tall mucous cells','ovary4':'Corpus albicans beside a small vessel','testis4':'Tubule surrounded by connective tissue','thyroid2':'Media of an artery beside the gland','bladder4':'Surface of the urothelium','uterus2':'Deep part of the endometrium','uterus23':'Muscle bundles of the inner myometrium','cortex3':'Pia mater, lifted from the surface','spleen5':'Thin capsule at the surface','esomus2':'Nerve bundles beside the muscle','thyroid4':'Follicular epithelium','bronchus1':'Hyaline cartilage of the bronchial wall','skinhair6':'Epidermis','pancreas1':'Islet of Langerhans in a lobule','stomach2':'Gastric glands in cross section'}
DROP={'endocervix4','ovary22','prostate4'}
# id: (name, chapter, organ, tissue text)
SL={
'adipose':('Subcutaneous adipose tissue','tissues_connective','White adipose tissue with connective tissue septa that carry small arteries, venules and capillaries.'),
'adrenal':('Adrenal gland','organs_endocrine','Capsule, the three zones of the cortex and the pale medulla in one section.'),
'aorta':('Aorta','organs_cardiovascular','Elastic artery: a thin intima, a thick media of elastic lamellae and smooth muscle, and an adventitia with its own small vessels.'),
'atrium':('Heart: atrial appendage','organs_cardiovascular','Atrial cardiac muscle that forms pectinate muscles, with blood in the spaces between them and fat under the epicardium.'),
'breast':('Breast','organs_reproductive','Lobules and ducts in dense connective tissue, with areas of adipose tissue.'),
'cerebellum':('Cerebellum','tissues_nervous','Molecular layer, a single row of Purkinje cells, granular layer and white matter.'),
'cortex':('Cerebral cortex','tissues_nervous','Neurons and glial cells of the cortex, with the molecular layer below the pia mater.'),
'coronary':('Coronary artery','organs_cardiovascular','Two rings of a muscular artery cut across: intima, media and adventitia.'),
'endocervix':('Uterine cervix: endocervix','organs_reproductive','Branched glands (crypts) lined by tall mucous cells, in a fibromuscular stroma.'),
'ectocervix':('Uterine cervix: ectocervix','organs_reproductive','Nonkeratinized stratified squamous epithelium on a dense fibrous stroma.'),
'esomuc':('Oesophagus: mucosa and submucosa','organs_digestive','Nonkeratinized stratified squamous epithelium, lamina propria, a thick muscularis mucosae and the submucosa.'),
'esomus':('Oesophagus: muscularis externa','organs_digestive','Two layers of smooth muscle with the myenteric plexus between them.'),
'tube':('Uterine tube','organs_reproductive','Two levels of the tube: a wide ampulla full of branched folds, and a narrow part with a small lumen and a thick muscularis.'),
'ventricle':('Heart: left ventricle','organs_cardiovascular','Cardiac muscle cut along and across the fibres, with the endocardium and branches of the coronary vessels.'),
'ileum':('Ileum: mucosa','organs_digestive','Villi with goblet cells, crypts, muscularis mucosae and lymphoid nodules.'),
'ileum2':('Ileum: full thickness','organs_digestive','Aggregated lymphoid nodules, submucosa, both layers of the muscularis externa and the myenteric plexus. The tips of many villi are lost.'),
'liver':('Liver','organs_digestive','Plates of hepatocytes with sinusoids, central veins, portal areas and the capsule.'),
'lung':('Lung: bronchioles and vessels','organs_respiratory','Alveoli, a bronchiole and branches of the pulmonary artery. The tissue was not inflated, so many alveoli are partly collapsed.'),
'bronchus':('Lung: bronchus with cartilage','organs_respiratory','A small bronchus with folded epithelium and cartilage, a large pulmonary artery and alveoli.'),
'salivary':('Minor salivary gland','organs_digestive','Mainly mucous acini, small ducts and thin septa between the lobules.'),
'ovary':('Ovary: antral follicles','organs_reproductive','Large antral follicles with granulosa and theca layers, cortical stroma, a corpus albicans and the medulla.'),
'ovary2':('Ovary: stroma and corpus albicans','organs_reproductive','Dense cortical stroma, the tunica albuginea and a corpus albicans.'),
'pancreas':('Pancreas','organs_digestive','Serous acini in lobules, islets of Langerhans, ducts and vessels.'),
'pituitary':('Pituitary gland: anterior lobe','organs_endocrine','Cords of acidophils, basophils and chromophobes with sinusoids between them.'),
'prostate':('Prostate','organs_reproductive','Tubuloalveolar glands with folded epithelium in a fibromuscular stroma.'),
'kidcortex':('Kidney: cortex','organs_urinary','Renal corpuscles, convoluted tubules, medullary rays, interlobular arteries and the capsule.'),
'kidmedulla':('Kidney: medulla and corticomedullary junction','organs_urinary','Medullary tubules cut across and along, with a few juxtamedullary corpuscles. Some tubular epithelium has shrunk from its basement membrane.'),
'sigmoid':('Sigmoid colon: muscularis externa','organs_digestive','Two layers of smooth muscle with ganglia of the myenteric plexus.'),
'muscle':('Skeletal muscle','tissues_muscle','Skeletal muscle fibres cut across and along, with nuclei at the edge of the fibres and perimysium between the fascicles.'),
'skinleg':('Skin of the lower leg','organs_skin','Thin skin: epidermis, papillary and reticular dermis, and eccrine sweat glands.'),
'skinhair':('Skin with hair follicles','organs_skin','Hair follicles at several levels, sebaceous glands, sweat glands and the epidermis.'),
'spleen':('Spleen','organs_lymphoid','White pulp nodules with central arterioles, red pulp, trabeculae and a thin capsule.'),
'stomach':('Stomach: full thickness','organs_digestive','Gastric pits and glands, muscularis mucosae, submucosa, muscularis externa and the myenteric plexus.'),
'stomach2':('Stomach: mucosa','organs_digestive','Short gastric pits above long fundic glands with parietal and chief cells.'),
'testis':('Testis','organs_reproductive','Seminiferous tubules with germ cells at several stages and interstitial tissue between them.'),
'thyroid':('Thyroid gland','organs_endocrine','Follicles of many sizes filled with colloid, and the capsule.'),
'artery':('Tibial artery','organs_cardiovascular','Muscular artery with a wavy internal elastic lamina, a thick media and a wide adventitia.'),
'nerve':('Tibial nerve','tissues_nervous','Nerve fascicles with their perineurium in an epineurium that carries fat and small vessels.'),
'colon':('Transverse colon','organs_digestive','Straight crypts rich in goblet cells, submucosa, both muscle layers and the myenteric plexus.'),
'bladder':('Urinary bladder','organs_urinary','Urothelium, lamina propria and bundles of the detrusor muscle.'),
'uterus':('Uterus: endometrium and myometrium','organs_reproductive','Endometrium with glands of the proliferative type above the myometrium.'),
'uterus2':('Uterus: myometrium with large vessels','organs_reproductive','Endometrial stroma with small glands, and myometrium with thick-walled vessels.'),
'vagina':('Vagina','organs_reproductive','Nonkeratinized stratified squamous epithelium rich in glycogen, lamina propria and bundles of smooth muscle.')}
if __name__=='__main__':
    assert set(SL)==set(PT)==set(lv.Z),set(PT)^set(lv.Z)
    pos=json.load(open('sh/pos.json')); os.makedirs(R+'data-wsi',exist_ok=True); out=[]; F=[]
    for n in SL:
        r,L=lv.Z[n]; L=L[:3]; W,H=L[0]['w'],L[0]['h']; f1=W/L[1]['w']; P=[]
        for i,(sx,sy,t) in enumerate(PT[n]):
            key=f'{n}{i}'
            if key in DROP: continue
            sx,sy=NEWXY.get(key,(sx,sy)); k=sy//390*4+sx//520; X,Y=pos[n][k]
            m=MOVE.get(key) or (0,0); x=X+(sx%520)/516*812+m[0]*.55; y=Y+(sy%390)/386*608+m[1]*.55
            P.append([round(x*f1),round(y*f1),NAME.get(key,t)])
            for z,(k2,ds,tag) in enumerate([(1,1,'a'),(0,2,'b'),(0,1,'c')]): F.append((n,i,tag,x*f1,y*f1,k2,ds,NAME.get(key,t)))
        d=[]
        for l in L:
            o=np.append(l['off'],l['off'][-1]+min(131000,l['size']-l['s0']-int(l['off'][-1]))); q=np.diff(o); assert (q%2==0).all() and q.max()<131072,(n,q.max()); d.append((q//2).astype('<u2').tobytes())
        open(R+f'data-wsi/{n}.idx.gz','wb').write(gzip.compress(b''.join(d),9,mtime=0))
        lo=[q for q in lv.Z[n][1] if q['w']<=4300][0]; k=lv.Z[n][1].index(lo); im=lv.crop(n,k,0,0,lo['w'],lo['h']); s=2000/im.width
        if s<1: im=im.resize((2000,round(im.height*s)),Image.LANCZOS)
        im.save(R+f'data-wsi/{n}.webp',quality=62,method=6)
        nm,ch,tx=SL[n]
        out.append(dict(id=n,name=nm,ch=ch,text=tx,gtex=r['id'],age=r['age'],sex=r['sex'],mpp=round(L[0]['mpp'],5),w=W,h=H,lv=[dict(k=l['k'],w=l['w'],h=l['h'],n=l['n'],s=l['s0']) for l in L],pts=P))
    json.dump(dict(tile=240,slides=out),open(R+'data-wsi/index.json','w'),separators=(',',':'))
    def fld(q):
        n,i,tag,cx,cy,k,ds,t=q; l=lv.Z[n][1][k]; f=lv.Z[n][1][0]['w']/l['w']; w,h=800*ds,600*ds
        x=min(max(int(cx/f)-w//2,0),max(0,l['w']-w)); y=min(max(int(cy/f)-h//2,0),max(0,l['h']-h)); im=lv.crop(n,k,x,y,w,h)
        if ds>1: im=im.resize((800,600),Image.LANCZOS)
        p=f'{R}data-histo/img/g_{n}{i}{tag}.webp'; im.save(p,quality=46,method=6); return dict(id=f'g_{n}{i}{tag}',s=n,z=tag,t=t,mpp=round(l['mpp']*ds,4),a=float(np.asarray(im.convert('L'),float).mean()),v=float(np.asarray(im.convert('L'),float).std()))
    with ThreadPoolExecutor(6) as ex: G=list(ex.map(fld,F))
    json.dump(G,open('fields.json','w')); print(len(G),sum(os.path.getsize(f"{R}data-histo/img/{g['id']}.webp") for g in G)/1e6)
