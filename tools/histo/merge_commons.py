"""Append curated Wikimedia Commons micrographs (no labels) to the histology chapters.
Usage: python3 merge_commons.py FINAL_JSON SRC_IMG_DIR DATA_DIR"""
import json, re, sys, shutil, urllib.parse
from PIL import Image
F, SRC, D = sys.argv[1:4]
X = json.load(open(F)); IDX = json.load(open(f'{D}/index.json')); T = IDX['thumb']; TW, TH, COLS = T['w'], T['h'], T['cols']
DROP = {112, 113, 114, 8, 1071, 990, 2326, 2322, 2329, 2333, 2334}
RET = {1436: 'Retina and optic nerve head'}
DESC = {
 165: '1 keratinized stratified squamous epithelium; 2 loose connective tissue; 3 dense connective tissue; 4 sebaceous gland; 5 thick type I collagen fiber; 6 blood vessel.',
 166: '1 unilocular adipocyte; 2 blood vessel; 3 loose connective tissue; 4 venule; 5 arteriole, cross section.',
 167: '1 adipocyte; 2 nucleus of the adipocyte; 3 loose connective tissue; 4 venule; 5 red blood cells.',
 168: '1 keratinized stratified squamous epithelium; 2 hair follicle; 3 dermis; 3.1 papillary layer (loose connective tissue); 3.2 reticular layer (type I collagen and elastic fibers); 4 hair; 5 sebaceous gland; 6 blood vessel; 7 thick type I collagen fiber; 8 adipose tissue.',
 169: '1 stratum spinosum; 2 stratum granulosum; 3 stratum corneum; 4 keratinocyte.',
 170: '1 epidermis; 1.1 stratum basale; 2 loose connective tissue; 3 dense connective tissue; 4 type I collagen fiber; 5 blood vessel.',
 171: '1 keratinized stratified squamous epithelium; 2 loose connective tissue; 3 dense connective tissue; 4 cuboidal epithelial cell; 5 fibroblast; 6 type I collagen fiber.',
 1014: '1 ciliated pseudostratified epithelium; 2 ciliated columnar cell; 3 cilia; 4 lamina propria.',
 1254: '1 follicles; 2 follicular epithelial cells; 3 endothelial cells.',
 1261: '1 colloid; 2 follicular epithelium; arrow: C cell.',
 1391: '1 arteriole; 2 venule with a capillary opening into it. Resin section, cresyl violet.',
 1436: 'Arrow: retina; D: optic disc; N: optic nerve.',
 2393: 'VC: Volkmann canal; HC: Haversian canal; C: canaliculus.',
 89: '1 lumen of the seminiferous tubule; 2 spermatids; 3 spermatocytes; 4 spermatogonia; 5 Sertoli cells; 6 myofibroblasts; 7 Leydig cells; 8 capillary.',
 335: 'C: capsule; S: septum; K: vessels; H: chief cells; O: oxyphil cells; T: fat cells.',
 1395: 'Papillary muscle. Scale bar 1 µm.', 2606: 'Bristly clathrin coat on the membrane pits. Scale bar 200 nm.',
 2418: 'A: medullary sinus of a lymph node (SEM); B: brain, tight junctions TJ (TEM); C: arteries (SEM); D: veins (SEM); E: capillary of the dermis (TEM).',
 2419: 'A: kidney glomerulus (SEM); B: kidney glomerulus (TEM); C: adrenal capillary with fenestral diaphragms FD (TEM); D: liver sinusoid (SEM).'}
U = {'CC0': 'publicdomain/zero/1.0/', 'Public domain': ''}
def lic(l):
    if l in U: return 'https://creativecommons.org/' + U[l] if U[l] else ''
    a, v = l[3:].rsplit(' ', 1); return f'https://creativecommons.org/licenses/{a.lower()}/{v}/'
X = [x for x in X if x['k'] not in DROP]
for c in IDX['chapters']:
    new = [x for x in X if x['ch'] == c['id']]
    if not new: continue
    p = f'{D}/{c["id"]}.json'; C = json.load(open(p)); old = C['items']
    have = {i['id'] for i in old}; new = [x for x in new if f'c{x["k"]:04d}' not in have]
    if not new: continue
    # a later batch joins the topics of the earlier ones; numbering continues
    prev = {}
    for i in old:
        if i['src'] == 'commons':
            m = re.fullmatch(r'(.*?)(?: (\d+))?', i['t']); prev[m[1]] = max(prev.get(m[1], 0), int(m[2] or 1))
    items = old[:]; sheet0 = Image.open(f'{D}/thumb/{c["id"]}.webp').convert('RGB')
    N = len(old) + len(new); sheet = Image.new('RGB', (COLS * TW, (N + COLS - 1) // COLS * TH), (16, 17, 20)); sheet.paste(sheet0, (0, 0))
    seen = {}
    for x in new: seen[x['title']] = seen.get(x['title'], 0) + 1
    cnt = {}
    for n, x in enumerate(new, len(old)):
        ti = x['title']; t = RET.get(x['k'], ti)
        if seen[ti] > 1 or ti in prev: cnt[ti] = cnt.get(ti, prev.get(ti, 0)) + 1; t = f'{ti} {cnt[ti]}'
        fid = f'c{x["k"]:04d}'; shutil.copy(f'{SRC}/{x["k"]}.webp', f'{D}/img/{fid}.webp')
        art = ' '.join(x['art'].replace('Unknown authorUnknown author', 'Unknown author').split()) or 'Author: see the source page'
        items.append({'id': fid, 't': t, 'topic': 'More micrographs: ' + x['topic'].replace('More micrographs', c['name']), 'sub': '', 'desc': DESC.get(x['k'], t + '.'), 'src': 'commons',
                      'link': 'https://commons.wikimedia.org/wiki/' + urllib.parse.quote(x['t'].replace(' ', '_'), safe=':,()'), 'by': art, 'lic': x['lic'], 'lu': lic(x['lic']), 'w': x['w'], 'h': x['h'], 'labels': []})
        im = Image.open(f'{SRC}/{x["k"]}.webp').convert('RGB'); s = max(TW / im.width, TH / im.height)
        im = im.resize((max(TW, round(im.width * s)), max(TH, round(im.height * s))), Image.LANCZOS); l, u = (im.width - TW) // 2, (im.height - TH) // 2
        sheet.paste(im.crop((l, u, l + TW, u + TH)), (n % COLS * TW, n // COLS * TH))
    sheet.save(f'{D}/thumb/{c["id"]}.webp', 'WEBP', quality=72, method=5)
    json.dump({'id': c['id'], 'items': items}, open(p, 'w'), separators=(',', ':'), ensure_ascii=False)
    for n in range(len(old), N):
        i = items[n]
        tp = next((q for q in c['topics'] if q['name'] == i['topic']), None)
        if not tp: tp = {'name': i['topic'], 'items': []}; c['topics'].append(tp)
        tp['items'].append(n); c['titles'].append(i['t']); c['subs'].append(''); c['words'].append(f'{i["t"]} {i["topic"]} {i["desc"]}'.lower())
    c['n'] = N
json.dump(IDX, open(f'{D}/index.json', 'w'), separators=(',', ':'), ensure_ascii=False)
print(len(X), sum(c['n'] for c in IDX['chapters']))
