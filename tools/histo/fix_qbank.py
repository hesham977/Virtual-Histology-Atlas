"""Corrections to the Question Bank and Clinical Cases after the full review (December 2026)."""
import json,sys,os
D=sys.argv[1]
Q={
'H-conn-08':{'explanation':'Monocytes leave the blood and become macrophages, and fuse to form osteoclasts. Many resident macrophages, such as microglia, Langerhans cells and most Kupffer cells, are seeded before birth from yolk-sac and fetal precursors. All belong to the mononuclear phagocyte system.','stem':'The macrophages that gather in inflamed connective tissue derive from:'},
'H-nerve-16':{'stem':'In retinal detachment, which layers separate from each other?','options':['The ganglion cell layer and the inner plexiform layer','The neural retina and the retinal pigment epithelium','The choroid and the sclera','The retinal pigment epithelium and Bruch membrane','The inner limiting membrane and the vitreous body']},
'H-blood-01':{'explanation':'Neutrophils make up about 50 to 70 percent of leucocytes, followed by lymphocytes (20 to 40 percent).'},
'H-lymph-03':{'explanation':'The paracortex is the T-cell zone with high endothelial venules; it is poorly developed in DiGeorge syndrome, where the thymus fails to form.'},
'H-urinary-13':{'explanation':'The mucosa of the trigone is firmly attached to the muscle beneath it, so it does not fold when the bladder empties. The region is classically traced to the mesonephric ducts taken into the bladder wall; its lining is later replaced by endodermal epithelium.'},
'H-repro-09':{'explanation':'It is secreted around the growing oocyte. Its ZP glycoproteins (ZP3 in the classical description) bind sperm and take part in triggering the acrosome reaction.'},
'H-skin-04':{'explanation':'They arise mainly from yolk-sac and fetal liver precursors that settle in the epidermis before birth. They sit in the stratum spinosum and carry antigens to lymph nodes.'},
'H-resp-04':{'explanation':'Adequate surfactant is usually present only from about 34 to 35 weeks; antenatal corticosteroids speed lung maturation.'},
}
C={'C06':{'title':'Smoker with a chronic cough','scenario':('has a cough.','has had a cough for months.')},
'C16':{'key':'Peripheral axons regenerate slowly, at about 1 to 3 mm a day, guided by Schwann cells; CNS axons regenerate poorly.'}}
CQ={'C17a':{'explanation':'Sickle cell disease: valine replaces glutamic acid at position 6 of beta-globin, and HbS polymerises when deoxygenated.'},
'C17c':{'stem':'Which infections is this child at particular risk of?'},
'C32a':{'explanation':'This is cirrhosis: bands of fibrous tissue replace the normal lobular pattern and enclose nodules of regenerating hepatocytes.'},
'C37a':{'explanation':'In Graves disease, thyroid-stimulating antibodies act on the TSH receptor as TSH itself would.'},
'C38a':{'explanation':'A phaeochromocytoma is a tumour of the chromaffin cells of the adrenal medulla, which secrete adrenaline and noradrenaline.'}}
ix=json.load(open(f'{D}/index.json'));n=0
def dump(o,p): json.dump(o,open(p,'w'),ensure_ascii=False,separators=(',',':'))
for s in ix['sets']:
    p=f"{D}/{s['file']}"; p=p if os.path.exists(p) else p+'.json'
    d=json.load(open(p));hit=0
    for q in d['questions']:
        if q['id'] in Q: q.update(Q[q['id']]);hit=1;n+=1
    if hit: dump(d,p)
p=f'{D}/cases.json';d=json.load(open(p))
for c in d['cases']:
    for k,v in C.get(c['id'],{}).items():
        c[k]=c[k].replace(*v) if isinstance(v,tuple) else v
    if c['id'] in C:n+=1
    for q in c['questions']:
        if q['id'] in CQ: q.update(CQ[q['id']]);n+=1
dump(d,p);print(n,'of',len(Q)+len(C)+len(CQ))
