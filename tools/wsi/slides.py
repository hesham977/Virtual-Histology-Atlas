import gt,json,io,struct,numpy as np,pydicom,gzip,os,sys
from concurrent.futures import ThreadPoolExecutor
C=json.load(open('cand.json')); by={(a,i):u for a,i,u in C}; R={r['u']:r for r in json.load(open('gt.json')) if 'an' in r}
P=[('adipose','Adipose tissue',2),('adrenal','Adrenal gland',5),('aorta','Aorta',2),('atrium','Auricular appendage',3),('breast','Breast',0),('cerebellum','Cerebellum',3),('cortex','Cerebral cortex',4),('coronary','Coronary artery',0),('endocervix','Endocervix',4),('ectocervix','Exocervix',0),('esomuc','Esophageal mucous membrane',0),('esomus','Esophageal muscle',1),('tube','Fallopian tube',4),('ventricle','Heart',0),('ileum','Ileum',5),('ileum2','Ileum',4),('liver','Liver',2),('lung','Lung',0),('bronchus','Lung',2),('salivary','Minor salivary gland',3),('ovary','Ovary',0),('ovary2','Ovary',4),('pancreas','Pancreas',3),('pituitary','Pituitary',2),('prostate','Prostate',0),('kidcortex','Renal cortex',1),('kidmedulla','Renal medulla',3),('sigmoid','Sigmoid colon',1),('muscle','Skeletal muscle',5),('skinleg','Skin of lower leg',2),('skinhair','Skin of suprapubic region',3),('spleen','Spleen',1),('stomach','Stomach',4),('stomach2','Stomach',1),('testis','Testis',0),('thyroid','Thyroid',4),('artery','Tibial artery',3),('nerve','Tibial nerve',4),('colon','Transverse colon',5),('bladder','Urinary bladder',3),('uterus','Uterus',0),('uterus2','Uterus',4),('vagina','Vagina',2)]
def level(k):
    n=700000
    while True:
        b=gt.S.get(gt.B+k,headers={'Range':f'bytes=0-{n}'},timeout=120).content
        i=b.find(b'\xe0\x7f\x10\x00OB\x00\x00\xff\xff\xff\xff')
        if i<0: i=b.find(b'\xe0\x7f\x10\x00OW\x00\x00\xff\xff\xff\xff')
        if i>=0 and len(b)>i+20:
            bl=struct.unpack('<I',b[i+16:i+20])[0]
            if len(b)>i+20+bl+8: break
        if n>12e6: raise Exception('no pixel data '+k)
        n*=3
    d=pydicom.filereader.read_partial(io.BytesIO(b),stop_when=lambda t,v,l:t>=0x7FE00000)
    s0=i+20+bl; N=int(d.NumberOfFrames); eot=b.find(b'\xe0\x7f\x01\x00OV',0,i)
    if bl: off=np.frombuffer(b[i+20:i+20+bl],'<u4').astype(np.int64)
    elif eot>=0: L=struct.unpack('<I',b[eot+8:eot+12])[0]; off=np.frombuffer(b[eot+12:eot+12+L],'<u8').astype(np.int64)
    else: off=None
    pm=float(d.SharedFunctionalGroupsSequence[0].PixelMeasuresSequence[0].PixelSpacing[0])*1000
    return dict(k=k,w=int(d.TotalPixelMatrixColumns),h=int(d.TotalPixelMatrixRows),tw=int(d.Columns),th=int(d.Rows),n=N,mpp=pm,s0=s0,off=off,type=list(d.ImageType),org=str(d.get('DimensionOrganizationType')),pi=str(d.PhotometricInterpretation))
def slide(x):
    n,a,i=x; r=R[by[(a,i)]]; out=[]
    for k,s in sorted(r['L'],key=lambda q:-q[1]):
        try: l=level(k)
        except Exception as e: print(n,k[-14:],str(e)[:80]); continue
        l['size']=s
        if 'VOLUME' in l['type']: out.append(l)
    return n,r,sorted(out,key=lambda l:l['mpp'])
if __name__=='__main__':
    with ThreadPoolExecutor(10) as ex: Z=list(ex.map(slide,P))
    import pickle; pickle.dump(Z,open('slides.pkl','wb'))
    for n,r,L in Z: print(n,r['id'],[(l['w'],l['h'],l['tw'],l['n'],round(l['mpp'],3),None if l['off'] is None else len(l['off']),l['org'][:10],l['pi']) for l in L][:5])
