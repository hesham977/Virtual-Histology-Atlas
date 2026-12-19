"""Write data-histo/index.json, per-chapter JSON and thumbnail sheets from the built images.
Usage: python3 index_histo.py PAGES_JSON KEEP_JSON OUT_DIR"""
import json, os, re, sys, html
from PIL import Image
PAGES, KEEP, OUT = sys.argv[1:4]
P = {p['id']: p for p in json.load(open(PAGES))}
K = json.load(open(KEEP))
SEC = {'Histology Basics': 'basics', 'Cells': 'cells', 'Tissues': 'tissues', 'Organs & Systems': 'organs'}
def nat(s): return [int(t) if t.isdigit() else t.lower() for t in re.split(r'(\d+)', s)]
def okey(pid):
    out = []
    while pid in P: p = P[pid]; out.append((p.get('menu_order', 0), nat(html.unescape(p['title']['rendered'])))); pid = p['parent']
    return out[::-1]
TW, TH, COLS = 168, 112, 10
chap = {}
for x in K:
    sid = f'h{x["id"]}'
    if not os.path.exists(f'{OUT}/.meta/{sid}.json'): continue
    pa = x['path']; sec = SEC.get(pa[0]);
    if not sec: continue
    cname = pa[1] if len(pa) > 2 else pa[0]
    cid = re.sub(r'[^a-z0-9]+', '_', f'{sec}_{cname}'.lower()).strip('_')
    topic = pa[2] if len(pa) > 3 else cname
    sub = ' › '.join(pa[3:-1]) if len(pa) > 4 else ''
    m = json.load(open(f'{OUT}/.meta/{sid}.json'))
    desc = re.sub(r'\s+', ' ', x['desc']).strip()
    mag = re.search(r'([A-Za-z&\'’ -]*(?:stain|H&E|EM|SEM|TEM|smear|section)[^.]*?,\s*\d+\s*x)\s*$', desc)
    c = chap.setdefault(cid, {'id': cid, 'sec': sec, 'name': cname, 'items': []})
    c['items'].append({'id': sid, 't': x['title'], 'topic': topic, 'sub': sub, 'k': okey(x['id']), 'desc': desc, 'src': x['credit'],
                       'link': x['link'], 'w': m['w'], 'h': m['h'], 'labels': m['labels']})
os.makedirs(f'{OUT}/thumb', exist_ok=True)
index = {'chapters': []}
for sec in SEC.values():
    cs = sorted((c for c in chap.values() if c['sec'] == sec), key=lambda c: min(i['k'] for i in c['items'])[:2])
    for c in cs:
        c['items'].sort(key=lambda i: i['k'])
        topics = []
        for n, i in enumerate(c['items']):
            if not topics or topics[-1]['name'] != i['topic']: topics.append({'name': i['topic'], 'items': []})
            topics[-1]['items'].append(n)
        rows = (len(c['items']) + COLS - 1) // COLS
        sheet = Image.new('RGB', (COLS * TW, rows * TH), (16, 17, 20))
        for n, i in enumerate(c['items']):
            im = Image.open(f'{OUT}/img/{i["id"]}.webp').convert('RGB'); im.thumbnail((TW * 2, TH * 2))
            # cover-crop into the cell
            s = max(TW / im.width, TH / im.height); im = im.resize((max(TW, round(im.width * s)), max(TH, round(im.height * s))), Image.LANCZOS)
            l, t = (im.width - TW) // 2, (im.height - TH) // 2
            sheet.paste(im.crop((l, t, l + TW, t + TH)), ((n % COLS) * TW, (n // COLS) * TH))
        sheet.save(f'{OUT}/thumb/{c["id"]}.webp', 'WEBP', quality=72, method=5)
        for i in c['items']: del i['k']
        json.dump({'id': c['id'], 'items': c['items']}, open(f'{OUT}/{c["id"]}.json', 'w'), separators=(',', ':'))
        cover = max(range(min(12, len(c['items']))), key=lambda k: (len(c['items'][k]['labels']), -k))
        index['chapters'].append({'id': c['id'], 'sec': c['sec'], 'name': c['name'], 'n': len(c['items']), 'cover': cover, 'topics': topics,
                                  'titles': [i['t'] for i in c['items']], 'subs': [i['sub'].split(' › ')[0] for i in c['items']],
                                  'words': [' '.join([i['t'], i['topic'], i['sub']] + [l['t'] for l in i['labels']]).lower() for i in c['items']]})
index['thumb'] = {'w': TW, 'h': TH, 'cols': COLS}
json.dump(index, open(f'{OUT}/index.json', 'w'), separators=(',', ':'))
print(len(index['chapters']), sum(c['n'] for c in index['chapters']))
for c in index['chapters']: print(c['sec'], c['name'], c['n'], len(c['topics']))
