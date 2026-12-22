"""Put reviewed arrows and names on Wikimedia Commons images, retitle them, and move misfiled ones.
Usage: python3 apply_labels.py DECISIONS_DIR DATA_DIR
DECISIONS_DIR holds one <image id>.json per image: {status, title, labels:[{n,x,y}] in percent, chapter?, topic?}.
"approved" is applied (without a labels key the arrows stay as they are); "removed" takes the image out of the atlas. Safe to run again: an image's arrows are rebuilt from its decision."""
import json, sys, glob, os, re, math
import numpy as np, cairocffi as cairo
from PIL import Image
S, D = sys.argv[1:3]; IDX = json.load(open(f'{D}/index.json')); T = IDX['thumb']; TW, TH, COLS = T['w'], T['h'], T['cols']
R = {os.path.basename(f)[:-5]: json.load(open(f)) for f in glob.glob(f'{S}/c*.json')}; GONE = [k for k, v in R.items() if v['status'] == 'removed']; R = {k: v for k, v in R.items() if v['status'] == 'approved'}
CH = {c['id']: c for c in IDX['chapters']}; IT = {k: json.load(open(f'{D}/{k}.json'))['items'] for k in CH}
OLDW = {i['id']: w for k, v in IT.items() for i, w in zip(v, CH[k]['words'])}
WHERE = {i['id']: k for k, v in IT.items() for i in v}

def arrow(w, h, x0, y0, x1, y1):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(sf); c.set_line_cap(1); c.set_line_join(1); th = math.atan2(y1 - y0, x1 - x0); a = max(13, w * .015)
    for lw, col in ((9, (1, 1, 1, .9)), (4, (.05, .05, .08, 1))):
        c.move_to(x0, y0); c.line_to(x1, y1)
        for s in (-.45, .45): c.move_to(x0, y0); c.line_to(x0 + a * math.cos(th + s), y0 + a * math.sin(th + s))
        c.set_line_width(lw * w / 1280); c.set_source_rgba(*col); c.stroke()
    a = np.frombuffer(bytes(sf.get_data()), np.uint8).reshape(h, sf.get_stride() // 4, 4)[:, :w].astype(np.float32); al = a[..., 3:]
    r = np.concatenate([np.where(al > 0, a[..., :3] * 255 / np.maximum(al, 1), 0)[..., ::-1], al], 2).clip(0, 255).astype(np.uint8); ys, xs = np.where(r[..., 3] > 0)
    return r[ys.min():ys.max() + 1, xs.min():xs.max() + 1], int(xs.min()), int(ys.min())

def build(it, labs):
    w, h = it['w'], it['h']; f = max(w / 900, h / 700); tips = [(l['x'] / 100 * w, l['y'] / 100 * h) for l in labs]; box, out, tiles = [], [], []   # f: image px per screen px in a normal viewer
    for l, (X, Y) in zip(labs, tips):
        hw = (4.2 * len(l['n']) + 8) * f; hh = 11 * f; best = None
        for r in (42, 62, 88, 116):
            for a in range(24):
                th = a * math.pi / 12 - .8; ex, ey = X + math.cos(th) * r * f, Y + math.sin(th) * r * f; px, py = ex + math.cos(th) * hw, ey + math.sin(th) * hh
                s = r * .4 + 8 * abs(math.sin(th))
                if px - hw < 4 or px + hw > w - 4 or py - hh < 4 or py + hh > h - 4: s += 4000
                s += 1500 * sum(abs(b[0] - px) < b[2] + hw + 4 * f and abs(b[1] - py) < 2 * hh + 3 * f for b in box)
                s += 700 * sum(abs(q[0] - px) < hw + 9 * f and abs(q[1] - py) < hh + 9 * f for q in tips)
                s += 500 * sum(abs(X + (ex - X) * v - b[0]) < b[2] and abs(Y + (ey - Y) * v - b[1]) < hh for b in box for v in (.2, .5, .8, 1))
                if best is None or s < best[0]: best = (s, ex, ey, px, py)
        _, ex, ey, px, py = best; box.append((px, py, hw)); t, tx, ty = arrow(w, h, X, Y, ex, ey)
        out.append({'t': l['n'], 'l': 0, 'x': tx, 'y': ty, 'w': t.shape[1], 'h': t.shape[0], 'p': [round(px), round(py)]}); tiles.append(t)
    sp = np.zeros((sum(t.shape[0] for t in tiles), max(t.shape[1] for t in tiles), 4), np.uint8); y = 0
    for L, t in zip(out, tiles): sp[y:y + t.shape[0], :t.shape[1]] = t; L.update(sx=0, sy=y, sw=t.shape[1], sh=t.shape[0]); y += t.shape[0]
    Image.fromarray(sp, 'RGBA').save(f'{D}/lab/{it["id"]}.webp', 'WEBP', quality=80, method=5); return out

sheets, moved, touched = {}, [], set()
def tiles_of(k):
    if k not in sheets:
        s = Image.open(f'{D}/thumb/{k}.webp').convert('RGB'); sheets[k] = [s.crop((n % COLS * TW, n // COLS * TH, n % COLS * TW + TW, n // COLS * TH + TH)) for n in range(len(IT[k]))]
    return sheets[k]
for k, r in R.items():
    c = WHERE[k]; it = next(i for i in IT[c] if i['id'] == k); old = it['t']; it['t'] = r['title']
    if it['desc'] == old + '.': it['desc'] = r['title'] + '.'
    touched.add(c)
    if 'labels' in r: it['labels'] = build(it, r['labels']) if r['labels'] else []
    if r.get('desc'): it['desc'] = r['desc']
    if r.get('topic'): it['topic'] = r['topic']
    to = r.get('chapter', c)
    if to != c:
        a = tiles_of(c); b = tiles_of(to); n = IT[c].index(it); b.append(a.pop(n)); IT[to].append(IT[c].pop(n)); touched.add(to); moved.append(k)
        cv = CH[c].get('cover', 0); CH[c]['cover'] = cv - (n < cv)
for g in GONE:
    if g not in WHERE: continue
    c = WHERE[g]; a = tiles_of(c); n = next(n for n, i in enumerate(IT[c]) if i['id'] == g); a.pop(n); IT[c].pop(n); touched.add(c); cv = CH[c].get('cover', 0); CH[c]['cover'] = cv - (n < cv)
for k in touched:
    c = CH[k]; I = IT[k]; names = [t['name'] for t in c['topics']]
    for i in I:
        if i['topic'] not in names: names.append(i['topic'])
    c['topics'] = [t for t in ({'name': m, 'items': [n for n, i in enumerate(I) if i['topic'] == m]} for m in names) if t['items']]
    c['titles'] = [i['t'] for i in I]; c['subs'] = [i['sub'] for i in I]; c['n'] = len(I)
for k in touched:
    c = CH[k]; c['words'] = [' '.join([i['t'], i['topic'], i['desc']] + [l['t'] for l in i['labels']]).lower() if i['id'] in R else OLDW[i['id']] for i in IT[k]]
for k, v in sheets.items():
    s = Image.new('RGB', (COLS * TW, (len(v) + COLS - 1) // COLS * TH), (16, 17, 20))
    for n, t in enumerate(v): s.paste(t, (n % COLS * TW, n // COLS * TH))
    s.save(f'{D}/thumb/{k}.webp', 'WEBP', quality=80, method=5)
for k in touched: json.dump({'id': k, 'items': IT[k]}, open(f'{D}/{k}.json', 'w'), separators=(',', ':'), ensure_ascii=False)
json.dump(IDX, open(f'{D}/index.json', 'w'), separators=(',', ':'), ensure_ascii=False)
cr = os.path.join(D, '..', 'COMMONS-CREDITS.md')
if os.path.exists(cr):
    L = open(cr).read().split('\n')
    for n, l in enumerate(L):
        m = re.match(r'\| (c\d+) \| (.*?) \| ', l)
        if m and m[1] in R: L[n] = f'| {m[1]} | {R[m[1]]["title"]} | ' + l[m.end():]
    L = [l for l in L if not any(l.startswith(f'| {g} |') for g in GONE)]
    open(cr, 'w').write('\n'.join(L))
print('labelled', len(R), 'moved', moved, 'touched', sorted(touched), 'total', sum(c['n'] for c in IDX['chapters']))
