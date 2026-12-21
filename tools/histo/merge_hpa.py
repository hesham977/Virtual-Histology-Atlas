"""Append Human Protein Atlas dictionary images (labelled) to the chapters.  Usage: python3 merge_hpa.py HPA_OUT DATA_DIR"""
import json, sys, re, shutil, urllib.parse, os
from PIL import Image
S, D = sys.argv[1:3]; X = json.load(open(f'{S}/items.json'))
IDX = json.load(open(f'{D}/index.json')); T = IDX['thumb']; TW, TH, COLS = T['w'], T['h'], T['cols']
DROP = {131, 132, 137, 139, 141, 142, 151, 157, 175, 180, 188, 191, 202, 306, 308, 377, 418}
DARK = {2311, 2335, 2332, 2333, 2314, 2330, 2331, 2312} | set(range(2315, 2330)) | set(range(2336, 2344))
CH = {'organs_respiratory': 'nasopharynx,bronchus,lung', 'organs_digestive': 'oral mucosa,salivary gland,esophagus,stomach,duodenum,small intestine,colon,rectum,liver,gallbladder,pancreas',
      'organs_lymphoid': 'lymph node,tonsil,spleen,appendix', 'organs_urinary': 'kidney,urinary bladder', 'tissues_connective': 'adipose tissue,bone marrow', 'tissues_nervous': 'cerebral cortex,hippocampus,caudate,cerebellum',
      'organs_endocrine': 'thyroid gland,parathyroid gland,adrenal gland', 'organs_reproductive': 'testis,epididymis,seminal vesicle,prostate,ovary,fallopian tube,endometrium,cervix,vagina,placenta,breast',
      'tissues_muscle': 'heart muscle,skeletal muscle,smooth muscle', 'organs_skin': 'skin'}
GR = [('Nucleus', 'nucleoplasm,nuclear membrane,nucleoli,nucleoli fibrillar center,nucleoli rim,nuclear speckles,nuclear bodies'),
      ('Organelles and cytosol', 'mitochondria,endoplasmic reticulum,golgi apparatus,lysosomes,endosomes,peroxisomes,vesicles,lipid droplets,cytosol,cytoplasmic bodies,aggresome,rods & rings'),
      ('Cytoskeleton, membrane and junctions', 'microtubules,microtubule ends,actin filaments,intermediate filaments,focal adhesion sites,plasma membrane,cell junctions,centrosome,centriolar satellite'),
      ('Cell division', 'mitotic chromosome,mitotic spindle,kinetochore,cleavage furrow,cytokinetic bridge,midbody,midbody ring')]
def lab(i):
    if i['id'].endswith('_203'): i['labels'] = [l for l in i['labels'] if l['t'] != 'Capsule']
    return i
new = {}
for cid, ts in CH.items():
    for t in ts.split(','):
        for i in [lab(x) for x in X if x.get('tissue') == t and int(x['id'][-3:]) not in DROP]:
            o = t.capitalize(); nm = i['name'].replace('Seminiferous duct ', 'Seminiferous tubule ').replace('Seminiferous ducts', 'Seminiferous tubules').replace('Bowmans', "Bowman's").replace('Glomeruli elements', 'Glomerulus elements').replace('Secrete', 'Secretion'); sl = i['slide'].replace('Normal ', '')
            low = nm.lower(); big = low.split(',')[0] in (t, t.split()[0], sl.lower()) or nm in ('Heart muscle', 'Uterine smooth muscle', 'Stomach smooth muscle', 'Anal skin', 'Caudate')
            ph = ' (secretory)' if 'secretory' in sl else ' (proliferative)' if 'proliferative' in sl else ' (stomach)' if sl.endswith('stomach') else ' (uterus)' if sl.endswith('uterus') else ' (anal)' if 'anal' in sl else ''
            title = f'{o}{ph}, overview' if big else f'{o}{ph}: {nm[0].lower() + nm[1:] if not re.match(r"[A-Z]{2}|Peyer|Brunner|Paneth|Purkinje|Bowman|Henle|Hofbauer|B-cell|CA1", nm) else nm}'
            new.setdefault(cid, []).append((i, title, f'Labelled slides: {o}', f'Human {t}, H&E.', f'https://www.proteinatlas.org/learn/dictionary/normal/{urllib.parse.quote_plus(t)}'))
for g, es in GR:
    for e in es.split(','):
        for i in X:
            if i['kind'] != 'cell' or int(i['id'][1:]) in DARK or urllib.parse.unquote_plus(i['cell']).replace('%26', '&') != e: continue
            n = i['name'].replace('centriolat', 'centriolar').replace('cleavge', 'cleavage'); gene = n.split()[0]
            if len(n.split()) == 1: n = f'{n}, {e}'
            new.setdefault('cells_structures', []).append((i, n, f'Fluorescence: {g}', f'{e.capitalize()}. Immunofluorescence of cultured cells: {gene} in green, microtubules in red, nuclei in blue.', f'https://www.proteinatlas.org/learn/dictionary/cell/{urllib.parse.quote_plus(e)}'))
tot = 0
for c in IDX['chapters']:
    N = new.get(c['id'])
    if not N: continue
    p = f'{D}/{c["id"]}.json'; C = json.load(open(p)); items = C['items']
    if any(i['src'] == 'hpa' for i in items): raise SystemExit('already merged')
    s0 = Image.open(f'{D}/thumb/{c["id"]}.webp').convert('RGB'); L0 = len(items); L1 = L0 + len(N); sheet = Image.new('RGB', (COLS * TW, (L1 + COLS - 1) // COLS * TH), (16, 17, 20)); sheet.paste(s0, (0, 0))
    seen = {}; cnt = {}
    for x in N: seen[x[1]] = seen.get(x[1], 0) + 1
    for n, (i, t, topic, desc, link) in enumerate(N, L0):
        if seen[t] > 1: cnt[t] = cnt.get(t, 0) + 1; t = f'{t} {cnt[t]}'
        shutil.copy(f'{S}/img/{i["id"]}.webp', f'{D}/img/')
        if i['labels']: shutil.copy(f'{S}/lab/{i["id"]}.webp', f'{D}/lab/')
        items.append({'id': i['id'], 't': t, 'topic': topic, 'sub': '', 'desc': desc, 'src': 'hpa', 'link': link, 'by': 'Human Protein Atlas', 'lic': 'CC BY 4.0', 'lu': 'https://creativecommons.org/licenses/by/4.0/', 'w': i['w'], 'h': i['h'], 'labels': i['labels']})
        im = Image.open(f'{S}/img/{i["id"]}.webp').convert('RGB'); s = max(TW / im.width, TH / im.height); im = im.resize((max(TW, round(im.width * s)), max(TH, round(im.height * s))), Image.LANCZOS); l, u = (im.width - TW) // 2, (im.height - TH) // 2
        sheet.paste(im.crop((l, u, l + TW, u + TH)), (n % COLS * TW, n // COLS * TH))
        if c['topics'][-1]['name'] != topic: c['topics'].append({'name': topic, 'items': []})
        c['topics'][-1]['items'].append(n); c['titles'].append(t); c['subs'].append(''); c['words'].append(' '.join([t, topic, desc] + [q['t'] for q in i['labels']]).lower())
    sheet.save(f'{D}/thumb/{c["id"]}.webp', 'WEBP', quality=72, method=5); json.dump({'id': c['id'], 'items': items}, open(p, 'w'), separators=(',', ':'), ensure_ascii=False); c['n'] = L1; tot += len(N)
json.dump(IDX, open(f'{D}/index.json', 'w'), separators=(',', ':'), ensure_ascii=False); print('added', tot, 'total', sum(c['n'] for c in IDX['chapters']))
