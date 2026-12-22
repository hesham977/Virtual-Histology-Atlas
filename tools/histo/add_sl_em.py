"""Add the SecondLook slides released by Dr. M. Hortsch (University of Michigan) on 22 Dec 2026: electron micrographs and pictures credited on the slide.
Usage: python3 add_sl_em.py BUILD_DIR META_JSON ORDER_JSON TEXT_FILE DATA_DIR"""
import json, sys, os, re, shutil
from PIL import Image
B, META, ORD, TXT, D = sys.argv[1:6]; HERE = os.path.dirname(os.path.abspath(__file__))
src = open(f'{HERE}/merge_sl.py').read(); exec(src[src.index('MAP = '):src.index('IDX = ')])
P = {'ros': 'S. Rosen, University of California, San Francisco (UCSF)', 'chr': 'A. K. Christensen, University of Michigan', 'sor': 'D. Sorensen, University of Michigan',
     'rap': 'Y. Raphael and L. A. Beyer, University of Michigan', 'hay': 'J. Hayes, University of Michigan', 'kim': 'S.-K. Kim, University of Michigan',
     'um': 'University of Michigan', 'rho': 'University of Michigan electron micrograph collection (J. A. G. Rhodin)'}
WHO = {k: w for w, ks in {'ros': [11, 12, 26, 33, 34, 35, 64, 67, 114], 'chr': [17, 81, 83, 119, 120, 123], 'sor': [4, 76, 127], 'rap': [38, 39], 'hay': [62], 'kim': [68, 92],
       'um': [1, 54, 105, 106, 107, 108, 109]}.items() for k in ks}
LM = {1, 54, 105, 106, 107, 108, 109, 11, 12, 26, 33, 34, 35, 64, 67, 114, 17, 81, 83}
T = {}
for s in open(TXT):
    if s.strip(): n, q, a = s.rstrip('\n').split('|'); T[int(n)] = (q, a.split(';;'))
for n, (q, a) in list(T.items()):
    if q[0] == '=': T[n] = T[int(q[1:])]
bym = {r['nid']: r for r in json.load(open(META))}; BI = {i['id']: i for i in json.load(open(f'{B}/sl_items.json'))}; due = {f"s{r['nid']}": r['due'] for r in json.load(open(META))}
alld = {f"s{r['nid']}": r['due'] for r in json.load(open('/home/claude/sl/sl_meta.json'))}
new = {}; em = []
for k, n in json.load(open(ORD)):
    i = BI[f's{n}']; q, a = T[k]; assert len(a) == len(i['labels']), (k, len(a), len(i['labels'])); w = WHO.get(k, 'rho')
    if k not in LM: em.append(i['id'])
    it = {'id': i['id'], 't': q, 'topic': 'SecondLook: ' + re.sub(r'^\d+\s*', '', i['deck']), 'sub': '', 'desc': ' '.join(x if x[-1] in '.?!' else x + '.' for x in a), 'src': 'umsl', 'by': P[w],
          'link': LINK, 'w': i['w'], 'h': i['h'], 'labels': [dict(l, t=x) for l, x in zip(i['labels'], a)]}
    new.setdefault(MAP[i['deck'][:2]], []).append((it, i['mic']))
IDX = json.load(open(f'{D}/index.json')); TW, TH, COLS = (IDX['thumb'][x] for x in ('w', 'h', 'cols'))
mj = f'{HERE}/modality.json'; M = json.load(open(mj)); M['e'] += [x for x in em if x not in M['e']]; json.dump(M, open(mj, 'w'))
for c in IDX['chapters']:
    if c['id'] not in new: continue
    p = f'{D}/{c["id"]}.json'; C = json.load(open(p)); old = C['items']; cov = old[c['cover']]['id']; assert not {i['id'] for i in old} & {i['id'] for i, _ in new[c['id']]}
    sheet = Image.open(f'{D}/thumb/{c["id"]}.webp').convert('RGB'); tile = {}
    for n, i in enumerate(old): x, y = n % COLS * TW, n // COLS * TH; tile[i['id']] = sheet.crop((x, y, x + TW, y + TH))
    items = list(old)
    for it, mic in new[c['id']]:
        im = Image.open(f'{B}/img/{it["id"]}.webp').convert('RGB'); x0, y0, x1, y1 = mic
        if (x1 - x0) * (y1 - y0) > 0.08 * im.width * im.height: im = im.crop((x0, y0, x1, y1))
        s = max(TW / im.width, TH / im.height); im = im.resize((max(TW, round(im.width * s)), max(TH, round(im.height * s))), Image.LANCZOS)
        l, t = (im.width - TW) // 2, (im.height - TH) // 2; tile[it['id']] = im.crop((l, t, l + TW, t + TH))
        same = [n for n, i in enumerate(items) if i['topic'] == it['topic']]
        if same: pos = next((n for n in same if alld[items[n]['id']] > alld[it['id']]), same[-1] + 1)
        else: pos = next((n for n, i in enumerate(items) if i['topic'].startswith('More micrographs')), len(items))
        items.insert(pos, it)
        for f in ('img', 'lab'): shutil.copy(f'{B}/{f}/{it["id"]}.webp', f'{D}/{f}/{it["id"]}.webp')
    out = Image.new('RGB', (COLS * TW, (len(items) + COLS - 1) // COLS * TH), (16, 17, 20))
    for n, i in enumerate(items): out.paste(tile[i['id']], (n % COLS * TW, n // COLS * TH))
    out.save(f'{D}/thumb/{c["id"]}.webp', 'WEBP', quality=80, method=6)
    W = dict(zip([i['id'] for i in old], c['words'])); S = dict(zip([i['id'] for i in old], c['subs'])); topics = []
    for n, i in enumerate(items):  # a topic may be split in the file but is listed once
        tp = next((t for t in topics if t['name'] == i['topic']), None)
        if not tp: tp = {'name': i['topic'], 'items': []}; topics.append(tp)
        tp['items'].append(n)
    assert len({t['name'] for t in topics}) <= len(topics)
    c.update(n=len(items), topics=topics, titles=[i['t'] for i in items], subs=[S.get(i['id'], '') for i in items], cover=[i['id'] for i in items].index(cov),
             words=[W.get(i['id']) or ' '.join([i['t'], i['topic'], i['desc']]).lower() for i in items])
    json.dump(dict(C, items=items), open(p, 'w'), separators=(',', ':'), ensure_ascii=False); print(c['id'], len(old), '->', len(items), len(topics), 'topics')
json.dump(IDX, open(f'{D}/index.json', 'w'), separators=(',', ':'), ensure_ascii=False); print(sum(c['n'] for c in IDX['chapters']))
