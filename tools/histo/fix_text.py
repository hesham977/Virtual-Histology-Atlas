"""Corrections of descriptions and labels found while reading every VCU and Michigan text against the reference books.
Usage: python3 fix_text.py DATA_DIR   (run set_modality.py afterwards)"""
import json, re, sys
D = sys.argv[1]; IDX = json.load(open(f'{D}/index.json'))
R = '''h648|though the tissue|through the tissue
h648|though the section|through the section
h1235|called are neutrophils|called neutrophils
h1807|folds call cristae|folds called cristae
h1801|mitochondria DNA|mitochondrial DNA
h1681|the the granule|the granule
h1584|resulting is a lightly|resulting in a lightly
h1438|or inserted into|or are inserted into
h1126|These fold are|These folds are
h4543|surrounded by secretory they units|surrounded by secretory units
h4563|into lobules Draining|into lobules. Draining
h4320|they gland secrete|the glands secrete
h4326|sections though the|sections through the
h3955|surface of ciliated cell in|surface of ciliated cells in
h27042|various cells types|various cell types
h6063|Basophils are the least numerous of the granulocytes. Basophils are the least numerous of the blood cells and, while|Basophils are the least numerous of the leukocytes (less than 1%) and, while
h6063|leucocyte|leukocyte
h6055|leucocytes|leukocytes
h6063|as well developmental|as well as different developmental
h6683|in polyploidy nuclei|in polyploid nuclei
h9672|visible in this image, each|visible in this image; each
h10625|The epiphyseal plate, is|The epiphyseal plate is
h10631|Two zone of|Two zones of
h10643|section though a|section through a
h10512|cartilagenous|cartilaginous
h11568|compare connective proper|compare connective tissue proper
h11969|The anatomical basis is for|The anatomical basis for
h16811|predominate cell|predominant cell
h16825|cells that a present|cells that are present
h16825|Masts cells|Mast cells
h2180|While chromosomal events producing sperm (spermatogenesis) and ova (oogenesis) have similar cytoplasmic stages, the timing of divisions and the number of gametes formed is different|While the chromosomal events producing sperm (spermatogenesis) and ova (oogenesis) are similar, the timing of the divisions, the division of the cytoplasm and the number of gametes formed are different
h2328|are drawn toward opposite poles of the cell by the pushing action of the polar microtubules. This movement is also facilitated by the shortening of the kinetochore tubules.|are drawn toward opposite poles of the cell by the shortening of the kinetochore microtubules. The polar microtubules slide past each other and push the two poles farther apart.
h1021|small supporting cells (Schwann cells)|small supporting cells (satellite cells)
h2079|consists of triglycerides and cholesterol esters|consists mainly of triglycerides, with small amounts of cholesterol esters
h4246|Apocrine secretion occurs only in mammary glands.|The release of milk lipid is the best-studied example of apocrine secretion.
h4250|cells either rupture their contents, sebum, or are shed|cells either rupture and release their contents, sebum, or are shed
h3949|greater than 1 micron in height|about 5-10 microns long
h3951|greater than one micron in height|about 5-10 microns long
h4151|Cilia are 10 microns|Cilia are 5-10 microns
h3939|(less than one micron)|(about one micron)
h3945|long (greater than one micron)|long (many times longer than microvilli)
h3860|Both are lined by a stratified cuboidal epithelium.|The duct is lined by a stratified cuboidal epithelium (two cell layers). The secretory portion is a simple cuboidal epithelium surrounded by myoepithelial cells, although it can look layered in section.
h9688|from 8 to 16 sets|from 8 to 64 sets
h30032|the drawing of the humerus below illustrate|the simplified drawing of a long bone below (marked "Ulna" by the source) illustrate
h4242|Pancreas 1000x (R), Sublingual salivary gland 600x (L)|Pancreas 1000x (left), sublingual salivary gland 600x (right)
h16849|repeating 64 nm|repeating 67 nm
h16885|as wells as|as well as
h16889|based the arrangement|based on the arrangement
h16919|is found in infants and hibernating animals|is found mainly in infants and hibernating animals, with small amounts in adults
h232|The three layers and are|The three layers are
h2568|in the one of fibers|in one of the fibers
h2801|the nucleus 1000x|the nucleus. 1000x
h2705|comprise the myocardium of the heart and extends|make up the myocardium of the heart and extend
h2711|of intercalated disc cannot|of the intercalated disc cannot
h2717|nucleus of this cardiac muscle fiber is are|nucleus of this cardiac muscle fiber is
h2811|of smooth cell fibers|of smooth muscle fibers
h2967|Neuron communicate|Neurons communicate
h2967|central nervous system and is composed|central nervous system. It is composed
h2993|satellite Schwann cells|satellite cells
h2995|satellite Schwann cells which|satellite cells, which
h3018|One variety of glial cells is the satellite Schwann cell, which surround|One variety of glial cell is the satellite cell; satellite cells surround
h3018|numerous satellite Schwann cells|numerous satellite cells
h3018|Satellite Schwann cells also|Satellite cells also
h3020|A second category of Schwann cells surrounds axons in peripheral nerves and consists|Schwann cells surround the axons in peripheral nerves and consist
h3076|dense irregular connective and a|dense irregular connective tissue and a
h3015|Note the transmitter vesicles and the well-developed post-synaptic density in the bouton.|Note the transmitter vesicles in the bouton and the well-developed post-synaptic density in the spine.
h3036|are slender and more numerous than those of protoplasmic astrocytes (right)|are long, slender and less branched; those of protoplasmic astrocytes (right) are shorter, thicker and highly branched
h11845|steroids hormones|steroid hormones
h5250|predominate layer|predominant layer
h5250|separate the tunica media from and the|separates the tunica media from the
h5250|more spherical in section|rounder in section
h5264|which supply the thick tunica adventitia|which supply the tunica adventitia and the outer part of the tunica media
h5264|vessels are are|vessels are
h5266|in the tunica media of larger blood vessels|in the walls of larger blood vessels
h5304|Capillaries consists of|Capillaries consist of
h5312|each these|each of these
h5342|Like venules, veins also possess valves.|Small veins may also possess valves.
h5380|thickening of connecting tissue|thickening of connective tissue
h5380|as well anchorage|as well as anchorage
h6791|exists the lobule|exits the lobule
h28140|dentogingival junction, comprises|dentogingival junction, which comprises
h6765|by sensory neurons of the facial nerve (cranial nerve VII)|by sensory neurons of the glossopharyngeal nerve (cranial nerve IX); the facial nerve (VII) supplies the taste buds of the anterior two-thirds of the tongue
h6779|dentinal tubules composed of dentin matrix|dentinal tubules, which run through the dentin matrix
h29425|During the crown the hard|During the crown stage, the hard
h29092|alveolar bone and grouped|alveolar bone and are grouped
h6850|secreting pepsin to aid|secreting pepsinogen, which becomes pepsin in acid, to aid
h28434|The small intestine, is|The small intestine is
h28511|transport dietary|transport of dietary
h28190|by it overall|by its overall
h8472|muscularis external shows|muscularis externa shows
h6990|the largest organ in the body|the largest internal organ in the body
h14278|through the incus and malleus to the stapes|through the malleus and incus to the stapes
h14278|hair cell receptors embedded in the tectorial membrane|the hair cells, whose stereocilia contact the tectorial membrane
h20014|Vibrations of the vestibular membrane|Vibrations of the tympanic membrane
h14064|one end of the third canal opens into another duct|one end of the third duct opens into another duct
h4778|1000x”|1000x
h4782|small intestines|small intestine
h4850|influence norepinephrine synthesis|promote the conversion of norepinephrine to epinephrine
h4790|of the brain, form a|of the brain, forms a
h28296|e.g., the digestive system (shown above),|e.g., the digestive system (shown here),
h28296|a components|components
h28218| For a more detailed description of these cell types, link to: Cells of Connective Tissues Proper.|
h8571|within in the|within the
h8595|other cells types|other cell types
h19740|While chromosomal events producing sperm (spermatogenesis) and ova (oogenesis) have similar cytoplasmic stages, the timing of divisions and the number of gametes formed is different|While the chromosomal events producing sperm (spermatogenesis) and ova (oogenesis) are similar, the timing of the divisions, the division of the cytoplasm and the number of gametes formed are different
h15713|While chromosomal events producing sperm (spermatogenesis) and ova (oogenesis) have similar cytoplasmic stages, the timing of divisions and the number of gametes formed is different|While the chromosomal events producing sperm (spermatogenesis) and ova (oogenesis) are similar, the timing of the divisions, the division of the cytoplasm and the number of gametes formed are different
h12645|possesses fimbria|possesses fimbriae
h12653|ampulla demonstrate the|ampulla demonstrates the
h13109|Fetal blood in carried|Fetal blood is carried
h12749|images were show|images show
h15773|which is layer|which is a layer
h15779|layer of smooth increases|layer of smooth muscle increases
h15809|benign prostatic hypertrophy|benign prostatic hyperplasia, also called benign prostatic hypertrophy
h15717|The processes vaginalis|The processus vaginalis
h31537|This image show a|This image shows a
h31537|of large bronchus|of a large bronchus
h17833|These airways consists|These airways consist
h17837|an elastic fibers|an elastic fiber
h17862|false focal folds|false vocal folds
h18766|can be can also be|can also be
h17894|As bronchi branches|As bronchi branch
h17904|a features|features
h31344|alveolar duct, seen here at higher magnification, consist|alveolar duct, seen here at higher magnification, consists
h6089|hemisdesmosomes|hemidesmosomes
h6166|hair shaft in follicle|hair shaft in the follicle
h10819|connective tubules|connecting tubules
h10803|capillaries lack the|capillaries lacks the
h20828|The underlying lamina is|The underlying lamina propria is
h10825|proximal tubule is also referred|proximal tubule are also referred
h9186|Meibomium|Meibomian
h9188|Meibomium|Meibomian'''
LAB = {'h2993': {'Schwann cells': 'Satellite cells'}, 'h2995': {'Schwann cell nuclei': 'Satellite cell nuclei'}, 'h3018': {'Satellite Schwann cell nuclei': 'Satellite cell nuclei'},
 'h1021': {'Supporting cells': 'Satellite cells'}, 'h508': {'Bronchiolar vessels': 'Bronchial vessels'}, 'h18920': {'Bronchiolar vessels': 'Bronchial vessels'},
 'h6811': {'Mucus tubules': 'Mucous tubules'}, 'h12124': {'Auricle and': 'Auricle'}, 'h6055': {'Leucocytes': 'Leukocytes'}, 'h13088': {'Plica palmatae': 'Plicae palmatae'}, 'h8573': {'Red Pulp': 'Red pulp'}}
WORD = [('Meibomium', 'Meibomian'), ('Langherhans', 'Langerhans')]
# labels that point to another page of the source site, not to a structure
NOTE = re.compile(r'^(next images?( seen by .*)?|(area|region) show[n]? in (the )?next image.*|begin again|illustration removed|graphic: .*)$', re.I)
fix = {}
for l in R.split('\n'):
    k, a, b = l.split('|'); fix.setdefault(k, []).append((a, b))
n = drop = 0; miss = {(k, a) for k in fix for a, _ in fix[k]}; missl = {(k, a) for k in LAB for a in LAB[k]}
for c in IDX['chapters']:
    p = f'{D}/{c["id"]}.json'; C = json.load(open(p)); ch = False
    for x, i in enumerate(C['items']):
        if i['src'] not in ('vcu', 'michigan'): continue
        s = json.dumps(i)
        for a, b in fix.get(i['id'], []):
            if a in i['desc']: i['desc'] = i['desc'].replace(a, b); miss.discard((i['id'], a))
        for l in i['labels']:
            t = l['t'].strip()
            if t in LAB.get(i['id'], {}): l['t'] = LAB[i['id']][t]; missl.discard((i['id'], t))
            for a, b in WORD: l['t'] = l['t'].replace(a, b)
        k = [l for l in i['labels'] if not NOTE.match(l['t'].strip())]; drop += len(i['labels']) - len(k); i['labels'] = k
        if json.dumps(i) != s:
            ch = True; n += 1; c['words'][x] = ' '.join([i['t'], i['topic'], i['desc'], *[l['t'] for l in i['labels']]]).lower()
    if ch: json.dump(C, open(p, 'w'), separators=(',', ':'), ensure_ascii=False)
json.dump(IDX, open(f'{D}/index.json', 'w'), separators=(',', ':'), ensure_ascii=False)
print('items changed', n, 'notes dropped', drop, 'not found', sorted(miss), sorted(missl))
