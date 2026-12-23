# Corrects arrows/brackets of Human Protein Atlas pictures that missed their structure (applied once, after fix_book.py). Run from the site root.
import json, math, numpy as np, cairocffi as cairo
from PIL import Image
D = 'data-histo'; T = 'tools/histo/'
s = open(T + 'apply_labels.py').read(); exec(s[s.index('def arrow'):s.index('def build')])
def bracket(w, h, x0, y0, x1, y1):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(sf); c.set_line_cap(1); th = math.atan2(y1 - y0, x1 - x0) + math.pi / 2; k = w * .0075
    for lw, col in ((9, (1, 1, 1, .9)), (4, (.05, .05, .08, 1))):
        c.move_to(x0, y0); c.line_to(x1, y1)
        for X, Y in ((x0, y0), (x1, y1)): c.move_to(X - k * math.cos(th), Y - k * math.sin(th)); c.line_to(X + k * math.cos(th), Y + k * math.sin(th))
        c.set_line_width(lw * w / 1440); c.set_source_rgba(*col); c.stroke()
    a = np.frombuffer(bytes(sf.get_data()), np.uint8).reshape(h, sf.get_stride() // 4, 4)[:, :w].astype(np.float32); al = a[..., 3:]
    r = np.concatenate([np.where(al > 0, a[..., :3] * 255 / np.maximum(al, 1), 0)[..., ::-1], al], 2).clip(0, 255).astype(np.uint8); ys, xs = np.where(r[..., 3] > 0)
    return r[ys.min():ys.max() + 1, xs.min():xs.max() + 1], int(xs.min()), int(ys.min())
CT = 'Connective tissue fibers'; CY, HO, EN = 'Cytotrophoblast', 'Hofbauer cell', 'Endothelial cell'
MOVE = {'p2079_318': {CY: (-2, 8), HO: (-9, 5), EN: (12, -2)}, 'p2079_319': {CY: (-5, 15), HO: (-17, 10), EN: (14, -6)}, 'p2079_320': {CY: (-5, 15), HO: (-17, 10), EN: (38, -2)},
        'p2079_321': {CY: (-2, 16), EN: (30, -6)}, 'p2079_322': {CY: (5, 20), HO: (-24, 32), EN: (26, -2)}, 'p2058_116': {'Nerve fiber': (6, 26)}, 'p2058_118': {'Nerve fiber': (3, 12)},
        'p2037_075': {'Plasma cell': (10, 8)}, 'p2037_076': {'Plasma cell': (24, 15)}, 'p2037_077': {'Plasma cell': (22, 16)}, 'p2037_078': {'Plasma cell': (18, 4)},
        'p2153_379': {'Blood vessel': (.03, -.007)}, 'p2153_383': {'Peritoneum': (.108, -.05)}, 'p2155_406': {'Epithelium': (.043, .005)}}
REN = {'p2074_263': {'Parafollicular cells': 'Pale cells (possible parafollicular cells)'}, 'p2074_266': {'Parafollicular cells': 'Pale cells (possible parafollicular cells)'},
       'p2021_039': {'Parietal cell': 'Mucous cells of a gland'}, **{f'p2080_{n}': {'Elastic fibers': CT} for n in (325, 330, 331, 333)}}
DEL = {'p2021_039': 'Chief cell', 'p2080_333': 'Immune cell'}
G = 'Goblet cell'; ZG, ZF, ZR = 'Zona glomerulosa', 'Zona fasciculata', 'Zona reticularis'
# name: (kind, tip/start, tail/end, label place or None)
NEW = {'p2037_071': {G: ('a', (857, 184), (935, 82), None)}, 'p2037_075': {G: ('a', (520, 372), (577, 201), None)}, 'p2037_076': {G: ('a', (398, 492), (330, 273), None)},
       'p2037_078': {G: ('a', (767, 466), (819, 239), None)}, 'p2037_079': {G: ('a', (1006, 358), (947, 56), None)},
       'p2152_366': {ZG: ('b', (474, 38), (474, 50), (605, 40)), ZF: ('b', (473, 56), (472, 128), (605, 92)), ZR: ('b', (472, 134), (471, 184), (603, 160))},
       'p2152_370': {ZG: ('b', (616, 112), (616, 150), (752, 131)), ZF: ('b', (616, 158), (609, 462), (748, 310)), ZR: None},
       'p2152_371': {ZG: ('b', (724, 196), (722, 306), (866, 250)), ZF: ('b', (722, 320), (716, 930), (864, 625))}}
TITLE = {'p2074_263': 'Thyroid gland: cells with pale cytoplasm', 'p2080_333': 'Vagina: connective tissue fibers', 'p2152_371': 'Adrenal gland: zona glomerulosa and upper zona fasciculata'}
if __name__ == '__main__':
    J = json.load(open(f'{D}/index.json')); ids = set(MOVE) | set(REN) | set(DEL) | set(NEW) | set(TITLE); seen = set(); nl = 0
    for c in J['chapters']:
        f = f"{D}/{c['id']}.json"; d = json.load(open(f)); ch = 0
        for n, i in enumerate(d['items']):
            k = i['id']
            if k not in ids: continue
            seen.add(k); ch = 1; w, h = i['w'], i['h']; W = c['words'][n]; L = {l['t']: l for l in i['labels']}
            for t, (dx, dy) in MOVE.get(k, {}).items():
                if abs(dx) < 1: dx, dy = round(dx * w), round(dy * w)
                l = L[t]; l['x'] += dx; l['y'] += dy; l['p'] = [l['p'][0] + dx, l['p'][1] + dy]; nl += 1
            for a, b in REN.get(k, {}).items(): L[a]['t'] = b; W += ' ' + b.lower(); nl += 1
            if k in DEL: i['labels'].remove(L[DEL[k]]); W = W.replace(DEL[k].lower(), ''); nl += 1
            if k in NEW:
                S = np.array(Image.open(f'{D}/lab/{k}.webp').convert('RGBA')); tiles = []
                for t, v in NEW[k].items():
                    if v is None: continue
                    if t not in L: L[t] = {**L[ZG], 't': t}; i['labels'].append(L[t]); W += ' ' + t.lower()
                    a, x, y = (arrow if v[0] == 'a' else bracket)(w, h, *v[1], *v[2]); L[t].update(x=x, y=y, w=a.shape[1], h=a.shape[0], new=a); nl += 1
                    if v[3]: L[t]['p'] = list(v[3])
                for l in i['labels']: tiles.append(l.pop('new') if 'new' in l else S[l['sy']:l['sy'] + l['sh'], l['sx']:l['sx'] + l['sw']])
                sp = np.zeros((sum(t.shape[0] for t in tiles), max(t.shape[1] for t in tiles), 4), np.uint8); y = 0
                for l, t in zip(i['labels'], tiles): sp[y:y + t.shape[0], :t.shape[1]] = t; l.update(sx=0, sy=y, sw=t.shape[1], sh=t.shape[0]); y += t.shape[0]
                Image.fromarray(sp, 'RGBA').save(f'{D}/lab/{k}.webp', 'WEBP', lossless=True)
            if k in TITLE: assert c['titles'][n] == i['t']; i['t'] = c['titles'][n] = TITLE[k]; W += ' ' + TITLE[k].lower()
            c['words'][n] = W
        if ch: json.dump(d, open(f, 'w'), ensure_ascii=False, separators=(',', ':'))
    json.dump(J, open(f'{D}/index.json', 'w'), ensure_ascii=False, separators=(',', ':')); print(len(seen), 'images', nl, 'labels', ids - seen)
