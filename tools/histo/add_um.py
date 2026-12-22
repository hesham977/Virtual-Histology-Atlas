"""Add images of the Michigan Histology and Virtual Microscopy Learning Resources (CC BY-NC-SA 4.0, permission of Dr. M. Hortsch, 22 Dec 2026).
Texts: um/t*.txt (laboratory manual), um/e1.txt (electron micrographs, J. A. G. Rhodin), um/l1.txt (whole slides). Usage: python3 add_um.py DOWNLOAD_DIR DATA_DIR"""
import json, sys, os, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
W, D = sys.argv[1:3]; HERE = os.path.dirname(os.path.abspath(__file__)); Image.MAX_IMAGE_PIXELS = None
CH = dict(cs='cells_structures', ep='tissues_epithelium', ct='tissues_connective', mu='tissues_muscle', ne='tissues_nervous', cv='organs_cardiovascular', di='organs_digestive', ea='organs_ear', en='organs_endocrine',
          ey='organs_eye', ly='organs_lymphoid', re='organs_reproductive', rs='organs_respiratory', sk='organs_skin', ur='organs_urinary')
ROS = 'S. Rosen, University of California, San Francisco (UCSF)'
KIND = {'t': ('Michigan manual: light micrographs', 'M. Hortsch, University of Michigan Histology'), 'e': ('Michigan electron micrographs (Rhodin)', 'J. A. G. Rhodin, University of Michigan'), 'l': ('Michigan slides: whole sections', 'University of Michigan Virtual Slide Collection')}
ELM = {82, 93, 128, 134, 137, 138}
man = [u for u in json.load(open(f'{W}/links.json')) if 'Manual_slides' in u]; mo, eo, lo = (json.load(open(f'{W}/{x}_order.json')) for x in ('man', 'em', 'lm'))
def crop(im):
    """cut empty glass around the section of a whole slide"""
    s = im.copy(); s.thumbnail((500, 500)); a = np.asarray(s, int); m = ((a.max(2) - a.min(2)) > 24)
    r, c = np.where(m.mean(1) > .015)[0], np.where(m.mean(0) > .015)[0]
    if len(r) < 20 or len(c) < 20: return im
    f = im.width / s.width; p = 10; return im.crop((max(0, int((c[0] - p) * f)), max(0, int((r[0] - p) * f)), min(im.width, int((c[-1] + p) * f)), min(im.height, int((r[-1] + p) * f))))
def make(j):
    k, n, p, iid = j; im = Image.open(p).convert('RGB')
    if k == 'l' and n not in (14, 16, 18, 19, 32, 96): im = crop(im)
    if k == 'l' and n in (14, 16, 18, 19): w, h = im.size; im = im.crop((0, 0, int(w * .985), h))
    im.thumbnail((1500, 1500) if k == 'e' else (1400, 1400), Image.LANCZOS); im.save(f'{D}/img/{iid}.webp', 'WEBP', quality=72 if k == 'e' else 76, method=6); w, h = im.size
    if k == 'e' and n not in (68, 135): im = im.crop((int(w * .24), int(h * .2), int(w * .74), int(h * .84)))
    TW, TH = 168, 112; s = max(TW / im.width, TH / im.height); im = im.resize((max(TW, round(im.width * s)), max(TH, round(im.height * s))), Image.LANCZOS); l, t = (im.width - TW) // 2, (im.height - TH) // 2
    return iid, (w, h), im.crop((l, t, l + TW, t + TH))
if __name__ == '__main__':
    jobs = []; new = {}; M = json.load(open(f'{HERE}/modality.json')); mod = {i: k for k, v in M.items() for i in v}
    for f in ('t1', 't2', 't3', 'e1', 'l1'):
        k = f[0]
        for s in open(f'{HERE}/um/{f}.txt'):
            q = s.rstrip('\n').split('|'); n = int(q[0]); p = f'{W}/man/{mo[n]}' if k == 't' else f'{W}/{(eo if k == "e" else lo)[n]}'
            link = man[n] if k == 't' else json.load(open(p + '.json'))['u']; iid = f'u{k}{n}'; tp, by = KIND[k]
            if len(q) > 4: by = ROS
            assert q[1] in CH and q[3].strip().endswith('.'), s
            new.setdefault(CH[q[1]], []).append({'id': iid, 't': q[2], 'topic': tp, 'sub': '', 'desc': q[3], 'src': 'um', 'by': by, 'link': link.replace(' ', '%20'), 'labels': []}); jobs.append((k, n, p, iid))
            m = 'e' if k == 'e' and n not in ELM else 'l'
            if k == 'e' and n == 135: m = 'b'
            if k == 't' and n == 66: m = 'd'
            if m != 'l': mod[iid] = m
    R = {i: (wh, th) for i, wh, th in ProcessPoolExecutor(2).map(make, jobs, chunksize=8)}
    M2 = {}
    for i, k in mod.items(): M2.setdefault(k, []).append(i)
    json.dump(M2, open(f'{HERE}/modality.json', 'w'))
    IDX = json.load(open(f'{D}/index.json')); TW, TH, COLS = (IDX['thumb'][x] for x in ('w', 'h', 'cols'))
    for c in IDX['chapters']:
        if c['id'] not in new: continue
        p = f'{D}/{c["id"]}.json'; C = json.load(open(p)); old = C['items']; cov = old[c['cover']]['id']; add = new[c['id']]; assert not {i['id'] for i in old} & {i['id'] for i in add}
        sheet = Image.open(f'{D}/thumb/{c["id"]}.webp').convert('RGB'); tile = {}
        for n, i in enumerate(old): x, y = n % COLS * TW, n // COLS * TH; tile[i['id']] = sheet.crop((x, y, x + TW, y + TH))
        for i in add: i['w'], i['h'] = R[i['id']][0]; tile[i['id']] = R[i['id']][1]
        used = {i['t'] for i in old}
        for i in add:
            if i['t'] in used: i['t'] += ' (Michigan)'
            assert i['t'] not in used, i['t']; used.add(i['t'])
        pos = next((n for n, i in enumerate(old) if i['topic'].startswith('More micrographs')), len(old)); items = old[:pos] + add + old[pos:]
        out = Image.new('RGB', (COLS * TW, (len(items) + COLS - 1) // COLS * TH), (16, 17, 20))
        for n, i in enumerate(items): out.paste(tile[i['id']], (n % COLS * TW, n // COLS * TH))
        out.save(f'{D}/thumb/{c["id"]}.webp', 'WEBP', quality=80, method=6)
        WD = dict(zip([i['id'] for i in old], c['words'])); SB = dict(zip([i['id'] for i in old], c['subs'])); topics = []
        for n, i in enumerate(items):
            tp = next((t for t in topics if t['name'] == i['topic']), None)
            if not tp: tp = {'name': i['topic'], 'items': []}; topics.append(tp)
            tp['items'].append(n)
        c.update(n=len(items), topics=topics, titles=[i['t'] for i in items], subs=[SB.get(i['id'], '') for i in items], cover=[i['id'] for i in items].index(cov), words=[WD.get(i['id']) or ' '.join([i['t'], i['topic'], i['desc']]).lower() for i in items])
        json.dump(dict(C, items=items), open(p, 'w'), separators=(',', ':'), ensure_ascii=False); print(c['id'], len(old), '->', len(items), len(topics), 'topics')
    json.dump(IDX, open(f'{D}/index.json', 'w'), separators=(',', ':'), ensure_ascii=False); print(sum(c['n'] for c in IDX['chapters']))
