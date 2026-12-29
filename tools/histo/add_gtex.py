"""Add the calibrated fields cut from the GTEx whole slides (data-wsi/index.json) to the gallery: items, search index, thumbnails and pointer sprites.
Usage: python3 tools/histo/add_gtex.py   (from the repository root; running it again replaces the earlier fields)"""
import json, os
from PIL import Image, ImageDraw
D, W, H, R = 'data-histo/', 800, 600, 26
TOPIC = 'Human slides with a scale bar'
wsi = json.load(open('data-wsi/index.json')); idx = json.load(open(D + 'index.json')); C = {c['id']: c for c in idx['chapters']}
POW = {'a': (4, 'low power'), 'b': (2, 'medium power'), 'c': (1, 'high power')}
sp = Image.new('RGBA', (2 * R * 4,) * 2); d = ImageDraw.Draw(sp); m = R * 4
for r0, w, c in ((m - 4, 28, (20, 24, 34, 255)), (m - 10, 16, (255, 214, 64, 255))): d.ellipse((m - r0, m - r0, m + r0, m + r0), outline=c, width=w)
for r0, c in ((17, (20, 24, 34, 255)), (10, (255, 214, 64, 255))): d.ellipse((m - r0, m - r0, m + r0, m + r0), fill=c)
sp = sp.resize((2 * R,) * 2, Image.LANCZOS)
SKIP = set(json.load(open('tools/histo/gtex_skip.json')))   # fields that show mostly empty glass
add = {}
for s in wsi['slides']:
    for i, (cx, cy, t) in enumerate(s['pts']):
        for z, (f, pw) in POW.items():
            sid = f"g_{s['id']}{s['pi'][i]}{z}"
            if sid in SKIP: continue
            assert os.path.exists(f'{D}img/{sid}.webp'), sid
            lv = s['lv'][1] if z == 'a' else s['lv'][0]; ds = 2 if z == 'b' else 1; q = s['w'] / lv['w']; w, h = W * ds, H * ds
            x0 = min(max(int(cx / q) - w // 2, 0), max(0, lv['w'] - w)); y0 = min(max(int(cy / q) - h // 2, 0), max(0, lv['h'] - h))
            L = []
            order = [i] + [k for k in range(len(s['pts'])) if k != i]
            for k in order:
                px, py = (s['pts'][k][0] / q - x0) / ds, (s['pts'][k][1] / q - y0) / ds
                if not (R < px < W - R and R < py < H - R): continue
                if any(l['t'] == s['pts'][k][2] for l in L) or any(abs(px - R - l['x']) < 50 and abs(py - R - l['y']) < 50 for l in L): continue
                L.append({'t': s['pts'][k][2], 'l': 0, 'x': round(px - R), 'y': round(py - R), 'w': 2 * R, 'h': 2 * R, 'sx': 0, 'sy': 0, 'sw': 2 * R, 'sh': 2 * R, 'p': [round(px), round(py - R - 12) if py > 60 else round(py + R + 12)]})
            sp.save(f'{D}lab/{sid}.webp', lossless=True)
            um = W * s['mpp'] * f; wide = f'{um / 1000:.1f} mm' if um > 999 else f'{round(um / 10) * 10} µm'
            add.setdefault(s['ch'], []).append({'id': sid, 't': f"{t}, {pw}", 'topic': TOPIC, 'sub': s['name'], 'desc': f"{s['text']} Human tissue, hematoxylin and eosin. Width of the field: {wide}.", 'src': 'gtex',
                'by': 'GTEx Project; NCI Imaging Data Commons', 'lic': 'CC BY 4.0', 'lu': 'https://creativecommons.org/licenses/by/4.0/', 'link': 'https://doi.org/10.5281/zenodo.11099099', 'w': W, 'h': H,
                'mpp': round(s['mpp'] * f, 4), 'ws': [s['id'], i], 'labels': L})
TW, TH, N = idx['thumb']['w'], idx['thumb']['h'], idx['thumb']['cols']; tot = 0
for ch, new in add.items():
    c = C[ch]; J = json.load(open(f'{D}{ch}.json')); J['items'] = [i for i in J['items'] if i['src'] != 'gtex']; b = len(J['items'])
    for k in ('titles', 'subs', 'words'): c[k] = c[k][:b]
    c['k'] = c['k'][:b]; c['topics'] = [t for t in c['topics'] if t['name'] != TOPIC]
    J['items'] += new; c['n'] = len(J['items']); c['topics'].append({'name': TOPIC, 'items': list(range(b, c['n']))})
    c['titles'] += [i['t'] for i in new]; c['subs'] += [i['sub'] for i in new]; c['k'] += 'l' * len(new)
    c['words'] += [' '.join([i['t'], i['topic'], i['sub'], 'human h&e'] + [l['t'] for l in i['labels']]).lower() for i in new]
    json.dump(J, open(f'{D}{ch}.json', 'w'), separators=(',', ':'), ensure_ascii=False)
    old = Image.open(f'{D}thumb/{ch}.webp').convert('RGB'); sh = Image.new('RGB', (N * TW, -(-c['n'] // N) * TH), (16, 17, 20)); sh.paste(old, (0, 0))
    for n, i in enumerate(new, b):
        im = Image.open(f"{D}img/{i['id']}.webp").convert('RGB').resize((168, 126), Image.LANCZOS).crop((0, 7, 168, 119)); sh.paste(im, (n % N * TW, n // N * TH))
    sh.save(f'{D}thumb/{ch}.webp', quality=74, method=5); tot += len(new)
json.dump(idx, open(D + 'index.json', 'w'), separators=(',', ':'), ensure_ascii=False)
print(tot, sum(c['n'] for c in idx['chapters']))
