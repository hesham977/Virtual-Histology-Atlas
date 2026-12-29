import json,re,sys
P=json.load(open('p1.json'))
# corrected or shortened names by number
N={0:'Intervertebral disc',2:'Decalcified bone, cross section',6:'Human blood smear (63×)',7:'Human blood smear (86×)',3:'Human blood smear 1',4:'Human blood smear 2',5:'Human blood smear 3',8:'Vertebrae of a fetus of 7 months',9:'Knee joint of a fetus of 4.5 months',10:'Broken tibia',11:'Mesentery',12:'Aorta',13:'Medium-sized artery and its vein',14:'Medium-sized artery and its vein',15:'Mesentery',18:'Right heart wall',19:'Right heart wall',374:'Right heart wall',20:'Interventricular septum and valves',21:'Interventricular septum and valves',22:'Interventricular septum and valves',23:'Heart wall and aortic valve',24:'Heart wall and aortic valve',25:'Heart wall and aortic valve',26:'Left ventricle and aortic valve',27:'Artery and vein',28:'Femoral artery and vein',29:'Heart',30:'Trachea',31:'Trachea',35:'Fetal face, frontal section',36:'Fetal face, frontal section',37:'Embryonic face',38:'Knee of a sheep embryo',40:'Developing long bone (humerus)',41:'Humerus',42:'Ground compact bone, longitudinal section',43:'Ground compact bone, longitudinal section',44:'Ground compact bone, thin section',45:'Ground compact bone, cross section',46:'Ground compact bone, longitudinal section',373:'Ground compact bone, cross section',49:'Palate, sagittal section',50:'Palate, sagittal section',51:'Fetal face and jaw, frontal section',52:'Head of an embryo of 66 mm',53:'Trachea and oesophagus, cross section',56:'Cerebral cortex and white matter',57:'Cerebral cortex',61:'Astrocytes',62:'Hippocampal region',65:'Small intestine: loose connective tissue',66:'Mesentery with lymph nodes',67:'Skin: elastic fibres',68:'Aorta: elastic lamellae',69:'Thick skin of the sole',144:'Thick skin of the sole',239:'Thick skin of the sole',70:'Lip',71:'Lip',72:'Palate and lip',73:'Palate and lip',74:'Tongue: filiform and fungiform papillae',75:'Tongue: circumvallate papilla',76:'Tongue: circumvallate papilla',77:'Tongue: circumvallate papilla',78:'Tooth and gingiva',79:'Tooth and gingiva',80:'Tooth',376:'Tooth and gingiva',88:'Oral pharynx',89:'Oral pharynx',90:'Oesophagus',91:'Oesophagus and stomach',96:'Gastro-oesophageal junction',97:'Pylorus and duodenum',98:'Duodenum',99:'Pylorus, duodenum and pancreas',101:'Jejunum or ileum',102:'Jejunum or ileum',103:'Ileum with Paneth cells',104:'Small intestine: injected vessels',106:'Colon',107:'Rectoanal junction',108:'Rectoanal junction',109:'Rectoanal junction',115:'Pancreas: injected vessels',116:'Pancreas: islet cells',117:'Liver and gallbladder',118:'Liver and gallbladder',119:'Liver: reticular fibres',120:'Liver: bile canaliculi',121:'Cochlea',125:'Petrous temporal bone',126:'Thyroid and parathyroid glands',127:'Thyroid gland, normal activity',128:'Thyroid gland, high activity',129:'Thyroid gland, low activity',130:'Parathyroid gland',396:'Parathyroid gland',131:'Pituitary gland',132:'Pituitary gland',133:'Pituitary gland',134:'Pituitary gland',135:'Pituitary gland',136:'Pituitary gland',137:'Infundibular stalk and portal vessels',138:'Infundibular stalk and portal vessels',141:'Kidney',142:'Ureter, distended',242:'Ureter, distended',143:'Ureter, not distended',146:'Ureter',148:'Urinary bladder, not distended',149:'Posterior part of the eye with the retina',150:'Whole eyeball',151:'Whole eyeball',152:'Eyelid',158:'Uterine tube: infundibulum with fimbriae',159:'Uterine tube: ampulla',160:'Uterine tube: isthmus',161:'Uterine tube: uterine part',164:'Uterus, between proliferative and secretory phase',165:'Uterus, proliferative phase',166:'Uterus, secretory phase',167:'Uterus, menstrual phase',168:'Uterine cervix',170:'Uterine cervix',171:'Placenta, early',172:'Placenta, late',173:'Placenta, late',174:'Breast, inactive',175:'Breast in pregnancy',176:'Breast, lactating',178:'Lymph node: reticular fibres',179:'Palatine tonsil',180:'Palatine tonsil',181:'Palatine tonsil',182:'Thymus, young',187:'Thymus, adult',188:'Stomach: fundus',189:'Seminal vesicle with a parasympathetic ganglion',216:'Seminal vesicle with a parasympathetic ganglion',192:'Testis, immature',195:'Prostate with the urethra',196:'Prostate',199:'Penis, cross section',200:'Heart: ventricle',210:'Peripheral nerve, longitudinal section',211:'Peripheral nerve, cross section',212:'Skeletal muscle with a muscle spindle',213:'Skeletal muscle with a muscle spindle',214:'Muscle fibres with motor end plates',215:'Sympathetic ganglion',217:'Fetal face, horizontal section',218:'Posterior nasal cavity',219:'Fetal nasal cavity',399:'Fetal nasal cavity',220:'Larynx, sagittal section',223:'Trachea and oesophagus',233:'Thin skin',234:'Scalp with hair follicles',235:'Fetal finger with Pacinian corpuscles',236:'Perianal skin with apocrine glands',237:'Perianal skin with apocrine glands',238:'Axilla, subcutaneous tissue',240:'Nipple and areola',243:'Kidney: cortex',245:'Kidney: injected vessels',246:'Fetal kidney with lobes',247:'Kidney with the pelvis',248:'Urinary bladder',249:'Kidney',372:'Inferior vena cava',375:'Lip',377:'Sublingual gland',397:'Ovary',398:'Spleen',400:'Appendix',401:'Testis',402:'Fetal thorax',33:'Ear pinna',54:'Ear pinna',1:'Fetal leg, cross section',39:'Fetal leg, cross section',47:'Fetal finger',48:'Fetal finger',55:'Thoracic spinal cord',207:'Spinal cord with dorsal root ganglion',208:'Spinal cord with dorsal root ganglion',209:'Spinal cord with dorsal root ganglion',110:'Jejunum',111:'Jejunum',201:'Skeletal muscle, longitudinal section',204:'Skeletal muscle, longitudinal section'}
STN={100:'',373:'',44:'',372:'H&E',375:'Trichrome',376:'H&E',377:'H&E',396:'H&E',397:'Trichrome',398:'H&E',399:'H&E',400:'H&E',401:'',402:'H&E',36:'Trichrome',10:'Trichrome',12:'H&E',40:'H&E',106:'H&E',149:'H&E',141:'H&E',66:'H&E'}
SPN={376:'Monkey',397:'Human',398:'Human',375:'Human',3:'Human',4:'Human',5:'Human',6:'Human',7:'Human',141:'',249:'Monkey',246:'Human',38:'Sheep',28:'Dog',10:'Rat',80:'Pig'}
EMN={378:'Nuclear envelope, cross section',379:'Rough endoplasmic reticulum (pancreas)',380:'Golgi apparatus (pancreas)',381:'Loose connective tissue (tracheal mucosa)',382:'Muscle spindle, cross section',383:'Continuous capillary of the brain (blood–brain barrier)',384:'Filiform papilla of the tongue',385:'Taste bud',386:'Mucous acinus of a lingual gland',387:'Gastric pits and glands (fundus)',388:'Large intestine (colon)',389:'Interstitial tissue of the testis',390:'Epididymis: pseudostratified epithelium',391:'Human cornea',392:'Human iris',393:'Human ciliary process',394:'Human retina',395:'Organ of Corti',250:'Neurohypophysis'}
def h0(d): return d[:80]
def clean(h):
    t=[x.strip() for x in re.split(r',\s*',h)]
    t=[re.sub(r'\s*\[.*?\]','',x) for x in t if x and not re.search(r'H ?& ?E|stain|\d\d? ?X\b|Masson|trichrome|\bPAS\b|Mallory|silver|human$|monkey$|rabbit$|^homo|^rat$|guinea pig$|^pig$|canine$|gold',x,re.I)]
    return ', '.join(t).replace(' & ',' and ').strip(' .')
def chap(i,k,n,em):
    k=k.lower(); s=(k.split('/')[-1]+' '+n).lower()
    R=[('organs_eye',r'eye|cornea|iris|ciliary p|retina'),('organs_ear',r'cochlea|inner ear|petrous|organ of corti'),
     ('tissues_connective',r'blood smear|blood_|neutrophil|monocyte|lymphocyte|eosinophil|basophil|erythro|platelet|diapedesis|cartilag|chondro|bone|ossific|osteo|haversian|ear pinna|epiglottis|vertebrae|knee|tibia|fetal leg|fetal finger$|humerus|intervertebral|connective|collagen|elastic (conn|tissue)|fibroblast|fat cell|mast cell|plasma cell|macrophage|tendon|mesentery$|fetal face, frontal|embryonic face|fetal face and jaw|head of an'),
     ('cells_structures',r'nuclear envelope|rer_|golgi|centriole|desmosome|cilia_|brush border|microvilli|secretory pathway'),
     ('organs_cardiovascular',r'arter|vein|venule|capillar|aorta|heart|ventric|vena cava|chorda'),
     ('tissues_muscle',r'muscle|spindle|myoneural|neuromuscular'),('tissues_nervous',r'nerve|spinal|cereb|astrocyt|hippoc|ganglion$|neuron|white matter|ranvier|schwann|celiac'),
     ('organs_lymphoid',r'lymph node|spleen|thymus|tonsil'),('organs_endocrine',r'thyroid|pituitary|hypophysis|infundibular stalk|adrenal'),
     ('organs_skin',r'skin|epiderm|scalp|axilla|fingertip|pacinian|keratinizing ep'),('organs_reproductive',r'ovary|uter(us|ine)|vagina|placent|mammary|breast|nipple|testis|semin|prostat|sperm|penis|epididy|oviduct|leydig'),
     ('organs_urinary',r'kidney|ureter|bladder|glomerul|henle|collecting duct'),
     ('organs_respiratory',r'trachea|lung|larynx|nasal|alveol|bronch|olfactory|respiratory'),
     ('organs_digestive',r'.')]
    if i in(142,143,146,242): return 'organs_urinary'
    if em and re.search('gall bladder',s): return 'organs_digestive'
    if em and 'simple squamous' in s: return 'tissues_epithelium'
    if i in(189,216): return 'organs_reproductive'
    if i==217: return 'organs_respiratory'
    if em and re.search('central vein|squamous non',s): return 'organs_digestive'
    if em and 'high endothelial' in s: return 'organs_lymphoid'
    if em and 'blood-thymus' in s: return 'organs_lymphoid'
    if i==402: return 'organs_respiratory'
    for c,r in R:
        if re.search(r,s): 
            if c=='organs_cardiovascular' and i in(120,): continue
            if n.startswith(('Small intestine: inj','Pancreas','Kidney: inj','Liver')): return 'organs_urinary' if 'Kidney' in n else 'organs_digestive'
            return c
FULL={a.replace('/images/',''):re.sub(r'\s+',' ',(d.split(':')[0] if ':' in d[:110] else h0(d)).strip(' .')) for a,_,d in json.load(open('lst.json'))[0]}
OUT=[]
for i,(k,no,h,st,sp,s,em) in enumerate(P):
    n=EMN.get(i) or (FULL.get(k,h) if em else N.get(i) or clean(h)); n=re.sub(r'\s+',' ',n).replace('–','–')
    st='' if em else STN.get(i,st); sp=SPN.get(i,sp) if not em else ('Human' if n.startswith('Human ') else '')
    s=re.sub(r'\[\d[\d x,]*\]','',s); s=s.split(')')[0] if s.count('(')==0 else s; s=re.sub(r'\s+',' ',s).strip(' .)')
    if re.search(r'see also|other example|another ex|detail of|nice|good for|Note|not |previous|banding|LIVER|ESOPH|RECTUM|try|this slide',s): s=''
    if s and s.count('[')!=s.count(']'): s=s[:s.rfind('[')]
    s=re.sub(r'\s*\[[^\]]*\]','',s).strip(' ,;.'); 
    if len(s)>190: s=s[:190].rsplit(',',1)[0]
    m=re.search(r'_(\d\d)x',k); OUT.append(dict(i=i,k=k,n=n,st=st,sp=sp,s=s,x=int(m[1]) if m and not em else 0,c=chap(i,k,n,em),em=em))
json.dump(OUT,open('f1.json','w'),ensure_ascii=False)
if __name__=='__main__':
    import collections
    print(collections.Counter(o['c'] for o in OUT)); 
    print(' ; '.join(f"{o['i']} {o['n']}" for o in OUT if o['em']))
    sys.exit()
    G=collections.defaultdict(list)
    for o in OUT: G[o['c']].append(('*' if o['em'] else '')+o['n'])
    for c,L in G.items(): print('##',c,'|',' ; '.join(dict.fromkeys(L)))
    print(len({o['n'] for o in OUT})); print([ (o['i'],o['s']) for o in OUT if o['s']][:200:9])
