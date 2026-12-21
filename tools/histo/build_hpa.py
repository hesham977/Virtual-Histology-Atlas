"""Human Protein Atlas dictionary slides -> clean images, label shape sprites and label text positions.
Usage: python3 build_hpa.py PACK OUT_DIR   (OUT_DIR/img, OUT_DIR/lab, OUT_DIR/items.json)"""
import json, sys, os, re, math, io, html
import numpy as np, cairocffi as cairo
from PIL import Image
from html.parser import HTMLParser
PACK, OUT = sys.argv[1:3]
for d in ('img', 'lab'): os.makedirs(f'{OUT}/{d}', exist_ok=True)
f = open(PACK, 'rb'); n = int(f.read(12)); H = json.loads(f.read(n)); base = 12 + n
def blob(o, l): f.seek(base + o); return f.read(l)
class P(HTMLParser):
    def __init__(s): super().__init__(); s.groups = []; s.cur = None; s.a = None; s.txt = None
    def handle_starttag(s, t, at):
        a = dict(at); c = a.get('class') or ''
        if t == 'g' and 'example' in c: s.cur = {'name': '', 'box': [float(a[k]) for k in ('crop_x1', 'crop_y1', 'crop_x2', 'crop_y2')], 'ann': []}; s.groups.append(s.cur); s.a = None
        elif t == 'g' and 'annotation' in c: s.a = {'k': a['type'], 't': '', 's': None}; s.cur['ann'].append(s.a)
        elif t == 'text': s.txt = 'g' if 'example' in c else 'a'
        elif s.a is not None and s.a['s'] is None and 'txtBox' not in c and t in ('path', 'circle', 'ellipse', 'rect'): s.a['s'] = a
    def handle_endtag(s, t):
        if t == 'text': s.txt = None
    def handle_data(s, d):
        if s.txt == 'g': s.cur['name'] += d
        elif s.txt == 'a' and s.a is not None: s.a['t'] += d
def geom(a, W):
    s, k = a['s'], a['k']; q = lambda x: float(s[x]) * W
    if k == 'circle': return ('e', q('cx'), q('cy'), q('r'), q('r'))
    if k == 'ellipse': return ('e', q('cx'), q('cy'), q('rx'), q('ry'))
    if k in ('rect', 'square'): return ('r', q('x'), q('y'), q('width'), q('height'))
    p = [float(v) * W for v in re.findall(r'-?[\d.]+(?:e-?\d+)?', s['d'])]
    return ('a' if k == 'arrow' else 's', *p[:4])
def size(g): return max(2 * g[3], 2 * g[4]) if g[0] == 'e' else max(g[3], g[4]) if g[0] == 'r' else math.hypot(g[3] - g[1], g[4] - g[2])
def path(c, g):
    k = g[0]
    if k == 'e':
        c.save(); c.translate(g[1], g[2]); c.scale(max(g[3], 1), max(g[4], 1)); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    elif k == 'r': c.rectangle(*g[1:])
    elif k == 's':
        x0, y0, x1, y1 = g[1:]; L = math.hypot(x1 - x0, y1 - y0) or 1; nx, ny = -(y1 - y0) / L * 11, (x1 - x0) / L * 11
        c.move_to(x0, y0); c.line_to(x1, y1)
        for x, y in ((x0, y0), (x1, y1)): c.move_to(x - nx, y - ny); c.line_to(x + nx, y + ny)
    else:
        x0, y0, x1, y1 = g[1:]; c.move_to(x0, y0); c.line_to(x1, y1); th = math.atan2(y1 - y0, x1 - x0)
        for s in (-.45, .45): c.move_to(x0, y0); c.line_to(x0 + 20 * math.cos(th + s), y0 + 20 * math.sin(th + s))
def tile(w, h, g):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(sf); c.set_line_cap(1); c.set_line_join(1)
    for lw, col in ((9, (1, 1, 1, .9)), (4, (.05, .05, .08, 1))): path(c, g); c.set_line_width(lw); c.set_source_rgba(*col); c.stroke()
    a = np.frombuffer(bytes(sf.get_data()), np.uint8).reshape(h, sf.get_stride() // 4, 4)[:, :w].astype(np.float32)
    al = a[..., 3:]; rgb = np.where(al > 0, a[..., :3] * 255 / np.maximum(al, 1), 0)[..., ::-1]
    r = np.concatenate([rgb, al], 2).clip(0, 255).astype(np.uint8); ys, xs = np.where(r[..., 3] > 0)
    if not len(ys): return None
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    return r[y0:y1, x0:x1], int(x0), int(y0)
items = []
def sprite(labs, tiles, sid):
    W = max(t.shape[1] for t in tiles); Hh = sum(t.shape[0] for t in tiles); sp = np.zeros((Hh, W, 4), np.uint8); y = 0
    for L, t in zip(labs, tiles):
        sp[y:y + t.shape[0], :t.shape[1]] = t; L.update(sx=0, sy=y, sw=t.shape[1], sh=t.shape[0]); y += t.shape[0]
    Image.fromarray(sp, 'RGBA').save(f'{OUT}/lab/{sid}.webp', 'WEBP', quality=80, method=5)
def make(sid, W, groups, box, w, h, own):
    x, y, bw, bh = box; k = w / bw; labs, tiles, used = [], [], set(); boxes = []; tips = []
    for g in groups:
        gw = g['box'][2] - g['box'][0]
        for a in g['ann']:
            t = ' '.join(html.unescape(a['t']).split()); t = re.sub(r'(?<=[a-z]) \d$| zoom$', '', t).replace('Bowmans', "Bowman's").replace('Seminiferous duct', 'Seminiferous tubule').replace('Secrete', 'Secretion'); t = t[:1].upper() + t[1:]
            if not t or not a['s'] or t in used: continue
            G = geom(a, W); mine = own and own == ' '.join(a['t'].split())
            px = lambda X, Y: ((X - x) * k, (Y - y) * k)
            if G[0] in 'er':
                cx, cy = (G[1], G[2]) if G[0] == 'e' else (G[1] + G[3] / 2, G[2] + G[4] / 2); s = size(G) * k; c = px(cx, cy)
                if not (0.03 * w < c[0] < .97 * w and 0.03 * h < c[1] < .97 * h) or s < 48 or s > 1.15 * w: continue
                q = px(G[1], G[2]); g2 = (G[0], q[0], q[1], G[3] * k, G[4] * k); bot = c[1] + (g2[4] if G[0] == 'e' else g2[4] / 2); p = (c[0], bot + 22 if bot + 44 < h else max(24, c[1]))
            elif G[0] == 's':
                p0, p1 = px(G[1], G[2]), px(G[3], G[4]); L = math.dist(p0, p1)
                if L < 24: continue
                ins = [i / 20 for i in range(21) if 0 <= p0[0] + (p1[0] - p0[0]) * i / 20 <= w and 0 <= p0[1] + (p1[1] - p0[1]) * i / 20 <= h]
                if len(ins) < 13: continue
                g2 = ('s', *p0, *p1); m = (ins[0] + ins[-1]) / 2; mx, my = p0[0] + (p1[0] - p0[0]) * m, p0[1] + (p1[1] - p0[1]) * m; nx, ny = -(p1[1] - p0[1]) / L, (p1[0] - p0[0]) / L; sg = 1 if nx > 0 else -1; hw = 6 * len(t) + 22; p = (mx + sg * nx * hw, my + sg * ny * 30); p = p if p[0] + hw < w else (2 * mx - p[0], 2 * my - p[1])
            else:
                if not mine and not (bw / 3 <= gw <= 4 * bw or (gw > .5 * W and bw > .25 * W)): continue
                p0 = px(G[1], G[2]); d = (G[3] - G[1], G[4] - G[2]); r = min(110, w * .1); th0 = math.atan2(d[1], d[0]); hw = 6 * len(t) + 8
                if not (8 < p0[0] < w - 8 and 8 < p0[1] < h - 8): continue
                best = None
                for da in (0, .5, -.5, 1, -1, 1.6, -1.6, 2.2, -2.2, math.pi):
                    u = (math.cos(th0 + da), math.sin(th0 + da)); e = (p0[0] + u[0] * r, p0[1] + u[1] * r); q = (e[0] + u[0] * hw, e[1] + u[1] * 24)
                    out = max(0, hw - q[0], q[0] + hw - w, 20 - q[1], q[1] + 20 - h); hit = sum(abs(q[0] - b[0]) < hw + b[2] / 2 and abs(q[1] - b[1]) < 38 for b in boxes)
                    hit += sum(abs(q[0] - z[0]) < hw and abs(q[1] - z[1]) < 24 for z in tips) + sum(abs(e[0] + (p0[0] - e[0]) * v - b[0]) < b[2] / 2 and abs(e[1] + (p0[1] - e[1]) * v - b[1]) < 18 for b in boxes for v in (0, .3, .6, .9))
                    c = hit * 1000 + out * 20 + abs(da) * 10
                    if best is None or c < best[0]: best = (c, e, q)
                _, e, p = best; g2 = ('a', *p0, *e); tips.append(p0)
            T = tile(w, h, g2)
            if T is None: continue
            tw = 12 * len(t) + 16; X = min(max(p[0], tw / 2 + 4), w - tw / 2 - 4); Y = min(max(p[1], 18), h - 18)
            for _ in range(12):
                if not any(abs(X - q[0]) < (tw + q[2]) / 2 and abs(Y - q[1]) < 34 for q in boxes): break
                Y = Y + 34 if Y + 52 < h else Y - 30 * 13 if Y - 390 > 0 else Y
            boxes.append((X, Y, tw)); used.add(t); r, tx, ty = T
            labs.append({'t': t, 'l': 0, 'x': tx, 'y': ty, 'w': r.shape[1], 'h': r.shape[0], 'p': [round(X), round(Y)]}); tiles.append(r)
    if labs: sprite(labs, tiles, sid)
    return labs
for i, r in enumerate(H['R']):
    S = H['D'][r['id']]; p = P(); p.feed(S['an']); sid = f'p{r["id"]}_{i:03d}'
    if r['miss']: print('missing tiles', S['name'], r['name'], r['miss'], r['n'])
    open(f'{OUT}/img/{sid}.webp', 'wb').write(blob(r['o'], r['l']))
    labs = make(sid, S['W'], p.groups, r['box'], r['w'], r['h'], r['name'] if r['kind'] == 'close' else None)
    items.append({'id': sid, 'slide': S['name'], 'tissue': S['t'], 'kind': r['kind'], 'name': ' '.join(html.unescape(r['name']).split()), 'w': r['w'], 'h': r['h'], 'labels': labs})
for i, r in enumerate(H['C']):
    if 'err' in r: print('cell', r['t'], r['err']); continue
    p = P(); p.feed(r['an']); sid = f'q{r["id"]}'; open(f'{OUT}/img/{sid}.webp', 'wb').write(blob(r['o'], r['l']))
    nm = ' '.join(html.unescape(p.groups[0]['name']).split()) if p.groups else r['t']
    items.append({'id': sid, 'cell': r['t'], 'kind': 'cell', 'name': nm, 'ch': (re.search(r'channels="([^"]*)"', r['an']) or [0, ''])[1], 'w': r['w'], 'h': r['h'], 'labels': make(sid, r['W'], p.groups, [0, 0, r['W'], r['H']], r['w'], r['h'], None)})
json.dump(items, open(f'{OUT}/items.json', 'w')); print(len(items), sum(len(i['labels']) for i in items), 'no labels:', sum(not i['labels'] for i in items))
