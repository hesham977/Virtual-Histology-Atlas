"""Updates to electron micrograph texts and related items after a check against current references (December 2026).
Usage: python3 fix_em.py DATA_DIR OUT_DECISIONS_DIR ; then run apply_labels.py OUT_DECISIONS_DIR DATA_DIR and set_modality.py"""
import json,glob,sys,os
D,O=sys.argv[1:3];os.makedirs(O,exist_ok=True)
I={i['id']:i for f in glob.glob(D+'/*_*.json') for i in json.load(open(f))['items']}
E={
'h5320':[('they are spanned by diaphragms derived from the glycocalyx.','they are spanned by thin diaphragms made of radially arranged fibrils.')],
'h5324':[('The diaphragm is derived from the glycocalyx and is thinner','The diaphragm is made of radially arranged fibrils and is thinner')],
'h6110':[('a dendritic macrophage functioning in local immune responses','a dendritic, antigen-presenting cell of the epidermis')],
'h6112':[('Langerhans cells are migratory macrophages that are involved','Langerhans cells are dendritic, antigen-presenting cells of the macrophage family. They arise mainly from precursors that settle in the epidermis before birth, and are involved'),('tendril-like dendritic processes.','tendril-like dendritic processes. Their specific organelle, the rod-shaped Birbeck granule, is seen only at higher magnification.')],
'h10803':[('that are spanned by a membrane that also regulates filtration','that are spanned by the slit diaphragm, which contains the protein nephrin and also regulates filtration')],
'h9242':[('These discs are formed continuously by repetitive in-folding of the plasma membrane of the rods and by synthesis','New discs form continuously at the base of the outer segment, classically described as in-folding of the plasma membrane, together with synthesis')],
'h16821':[('They are derived from blood-borne monocytes (upper left) that migrate','Many are derived from blood-borne monocytes (upper left) that migrate'),('(two lower left panels).','(two lower left panels); others settle in the tissues before birth and renew themselves there.')],
'h6065':[('such as macrophages, osteoclasts and Kupffer cells.','such as macrophages and osteoclasts. Many resident macrophages, including most Kupffer cells, instead arise from precursors that settle before birth.')],
'c2603':[('Parallel rough','A club cell is dome-shaped and has dense secretory granules at its apex; these are not in this field. Parallel rough')],
}
for k,v in E.items():
    d=I[k]['desc']
    for a,b in v:
        if b in d: continue
        assert a in d,(k,a); d=d.replace(a,b)
    json.dump({'status':'approved','title':I[k]['t'],'desc':d},open(f'{O}/{k}.json','w'),ensure_ascii=False)
print(len(E))
