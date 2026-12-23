"""Add labelled close-ups cut from the high-resolution slides of the University of Michigan Virtual Slide Collection (CC BY-NC-SA 4.0, permission of Dr. M. Hortsch, 22 Dec 2026).
zoom/<spec>.txt: id|chapter|trim box in percent|title|description|label@x,y;... (percent of the crop); zoom/crops.txt: id slide x y w h (fractions of the slide).
Usage: python3 add_zoom.py SPEC CROPS_DIR UM_DIR DATA_DIR ; then set_modality.py DATA_DIR"""
import json, sys, os, math, numpy as np, cairocffi as cairo
from PIL import Image
spec, CR, UM, D = sys.argv[1:5]; HERE = os.path.dirname(os.path.abspath(__file__)); src = open(f'{HERE}/apply_labels.py').read(); exec(src[src.index('def arrow'):src.index('sheets, moved')])
CH = dict(cs='cells_structures', ep='tissues_epithelium', ct='tissues_connective', mu='tissues_muscle', ne='tissues_nervous', cv='organs_cardiovascular', di='organs_digestive', ea='organs_ear', en='organs_endocrine',
          ey='organs_eye', ly='organs_lymphoid', re='organs_reproductive', rs='organs_respiratory', sk='organs_skin', ur='organs_urinary', st='basics_stains', tp='basics_tissue_preparation', ba='cells_basics', tb='tissues_tissue_basics')
UCSF = set(range(250, 262)); order = json.load(open(f'{UM}/lm_order.json')); slide = {l.split()[0]: int(l.split()[1]) for l in open(f'{HERE}/zoom/crops.txt') if l.strip()}
IDX = json.load(open(f'{D}/index.json')); TW, TH, COLS = (IDX['thumb'][x] for x in ('w', 'h', 'cols')); new, tile = {}, {}
for l in open(f'{HERE}/zoom/{spec}.txt'):
    if not l.strip(): continue
    r = l.rstrip('\n').split('|'); i, c, tr, t, de, la = r if len(r) == 6 else r[:3] + r[4:]; own = r[3] if len(r) == 7 else None;   assert not os.path.exists(f'{D}/img/uz{i}.webp'), i; m = Image.open(f'{CR}/{i}.png').convert('RGB'); W, H = m.size; x0, y0, x1, y1 = map(float, tr.split()) if tr else (0, 0, 100, 100)
    m = m.crop((int(W * x0 / 100), int(H * y0 / 100), int(W * x1 / 100), int(H * y1 / 100))); s = 1400 / max(m.size) if max(m.size) > 1400 else max(1, min(1000 / max(m.size), 1.7)); m = m.resize((round(m.width * s), round(m.height * s)), Image.LANCZOS)
    L = []
    for q in la.split(';'):
        n, p = q.rsplit('@', 1); x, y = map(float, p.split(',')); L.append({'n': n, 'x': (x - x0) / (x1 - x0) * 100, 'y': (y - y0) / (y1 - y0) * 100}); assert 0 < L[-1]['x'] < 100 and 0 < L[-1]['y'] < 100, (i, n)
    n = slide[i]; it = {'id': 'uz' + i, 't': t, 'topic': own or 'Michigan close-ups: blood cells' if own or c == 'ct' and n in (80, 81) else 'Michigan close-ups with labels', 'sub': '', 'desc': de, 'src': 'um', 'by': 'S. Rosen, University of California, San Francisco (UCSF)' if n in UCSF else 'University of Michigan Virtual Slide Collection',
        'link': json.load(open(f'{UM}/{order[n]}.json'))['u'].replace(' ', '%20'), 'w': m.width, 'h': m.height}
    assert 'DukeSlides' not in it['link'] and de.endswith('.'); m.save(f'{D}/img/{it["id"]}.webp', 'WEBP', quality=78, method=6); it['labels'] = build(it, L); new.setdefault(CH[c], []).append(it)
    s = max(TW / m.width, TH / m.height); q = m.resize((max(TW, round(m.width * s)), max(TH, round(m.height * s))), Image.LANCZOS); a, b = (q.width - TW) // 2, (q.height - TH) // 2; tile[it['id']] = q.crop((a, b, a + TW, b + TH))
for c in IDX['chapters']:
    if c['id'] not in new: continue
    p = f'{D}/{c["id"]}.json'; C = json.load(open(p)); old = C['items']; cov = old[c['cover']]['id']; add = new[c['id']]; ids = {i['id'] for i in old}; assert not ids & {i['id'] for i in add}
    sheet = Image.open(f'{D}/thumb/{c["id"]}.webp').convert('RGB')
    for n, i in enumerate(old): x, y = n % COLS * TW, n // COLS * TH; tile[i['id']] = sheet.crop((x, y, x + TW, y + TH))
    used = {i['t'] for i in old}
    for i in add:
        if i['t'] in used: i['t'] += ' (Michigan close-up)'
        assert i['t'] not in used, i['t']; used.add(i['t'])
    pos = next((n for n, i in enumerate(old) if i['topic'].startswith('Michigan')), len(old)); same = [n for n, i in enumerate(old) if i['topic'] == add[0]['topic']]; pos = same[-1] + 1 if same else pos; items = old[:pos] + add + old[pos:]
    out = Image.new('RGB', (COLS * TW, (len(items) + COLS - 1) // COLS * TH), (16, 17, 20))
    for n, i in enumerate(items): out.paste(tile[i['id']], (n % COLS * TW, n // COLS * TH))
    out.save(f'{D}/thumb/{c["id"]}.webp', 'WEBP', quality=80, method=6)
    WD = dict(zip([i['id'] for i in old], c['words'])); SB = dict(zip([i['id'] for i in old], c['subs'])); topics = []
    for n, i in enumerate(items):
        tp = next((t for t in topics if t['name'] == i['topic']), None)
        if not tp: tp = {'name': i['topic'], 'items': []}; topics.append(tp)
        tp['items'].append(n)
    c.update(n=len(items), topics=topics, titles=[i['t'] for i in items], subs=[SB.get(i['id'], '') for i in items], cover=[i['id'] for i in items].index(cov), words=[WD.get(i['id']) or ' '.join([i['t'], i['topic'], i['desc']] + [l['t'] for l in i['labels']]).lower() for i in items])
    json.dump(dict(C, items=items), open(p, 'w'), separators=(',', ':'), ensure_ascii=False); print(c['id'], len(old), '->', len(items), len(topics), 'topics')
json.dump(IDX, open(f'{D}/index.json', 'w'), separators=(',', ':'), ensure_ascii=False); print(sum(c['n'] for c in IDX['chapters']))
