"""Build data-histo/ from Digital Histology (VCU, CC BY-NC-SA 4.0).
Images credited to other institutions are excluded unless that owner licenses them openly (Michigan, CC BY-NC-SA).
Usage: python3 build_histo.py KEEP_JSON IMG_DIR OUT_DIR"""
import json, os, re, sys, io
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
KEEP, IMG, OUT = sys.argv[1:4]
W = 1440
fn = lambda u: os.path.join(IMG, u.split('/wp-content/uploads/')[1].replace('/', '_'))

def build(x):
    try: return _build(x)
    except Exception as e: print('ERR', x['sid'], e, flush=True); return x['sid'], None

def _build(x):
    sid = x['sid']
    b = Image.open(fn(x['bases'][0])).convert('RGB'); W0, H0 = b.size
    s = W / b.width if b.width > W else 1.0
    if s < 1: b = b.resize((round(b.width * s), round(b.height * s)), Image.LANCZOS)
    b.save(f'{OUT}/img/{sid}.webp', 'WEBP', quality=64, method=5)
    labs, crops = [], []
    for k, u, a in x['ov']:
        lvl = len(re.match(r'^[-\s]*', a).group(0).replace(' ', ''))
        txt = re.sub(r'^[-\s]+', '', a).strip(' >\n')
        if not txt: continue
        try: o = Image.open(fn(u)).convert('RGBA')
        except Exception: continue
        if o.size != (W0, H0): o = o.resize((W0, H0), Image.LANCZOS)
        if s < 1: o = o.resize(b.size, Image.LANCZOS)
        bb = o.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox()
        if not bb: continue
        crops.append(o.crop(bb)); labs.append({'t': txt, 'l': lvl, 'x': bb[0], 'y': bb[1], 'w': bb[2] - bb[0], 'h': bb[3] - bb[1]})
    if crops:   # shelf-pack the label overlays into one sprite (WebP sides must stay under 16383 px)
        def pack(cs, maxw):
            X = Y = rowh = 0; pos = []
            for c in cs:
                if X + c.width > maxw: X = 0; Y += rowh + 2; rowh = 0
                pos.append((X, Y)); X += c.width + 2; rowh = max(rowh, c.height)
            return pos, Y + rowh
        f = 1.0
        while True:
            cs = crops if f == 1 else [c.resize((max(1, round(c.width * f)), max(1, round(c.height * f))), Image.LANCZOS) for c in crops]
            for maxw in (1600, 3200, 4800, 8000, 12000, 16000):
                maxw = max(maxw, max(c.width for c in cs)); pos, H = pack(cs, maxw)
                if H <= 16000 and maxw <= 16000: break
            if H <= 16000 and maxw <= 16000: break
            f *= 0.75
        sp = Image.new('RGBA', (maxw, H), (0, 0, 0, 0))
        for c, (px, py), L in zip(cs, pos, labs): sp.paste(c, (px, py)); L.update(sx=px, sy=py, sw=c.width, sh=c.height)
        sp.save(f'{OUT}/lab/{sid}.webp', 'WEBP', quality=72, alpha_quality=64, method=5)
    return sid, {'w': b.width, 'h': b.height, 'labels': labs}

if __name__ == '__main__':
    K = json.load(open(KEEP))
    os.makedirs(f'{OUT}/img', exist_ok=True); os.makedirs(f'{OUT}/lab', exist_ok=True)
    for n, x in enumerate(K): x['sid'] = f'h{x["id"]}'
    todo = [x for x in K if not (os.path.exists(f'{OUT}/img/{x["sid"]}.webp') and os.path.exists(f'{OUT}/.meta/{x["sid"]}.json'))]
    os.makedirs(f'{OUT}/.meta', exist_ok=True)
    with ProcessPoolExecutor(2) as ex:
        for i, (sid, m) in enumerate(ex.map(build, todo, chunksize=4)):
            if m is not None: json.dump(m, open(f'{OUT}/.meta/{sid}.json', 'w'))
            if i % 100 == 0: print(i, len(todo), flush=True)
    print('done')
