"""Append Michigan SecondLook Histology items to the histology chapters; rebuild index.json and thumbnail sheets.
Usage: python3 merge_sl.py SL_ITEMS_JSON SL_IMG_DIR DATA_DIR"""
import json, sys, re
from PIL import Image
SL, SLIMG, D = sys.argv[1:4]
MAP = {'01': 'cells_structures', '02': 'tissues_epithelium', '03': 'tissues_epithelium', '04': 'tissues_connective', '05': 'tissues_nervous',
       '06': 'tissues_nervous', '07': 'organs_ear', '08': 'organs_eye', '09': 'tissues_connective', '10': 'organs_cardiovascular',
       '11': 'organs_lymphoid', '12': 'organs_respiratory', '13': 'tissues_muscle', '14': 'tissues_connective', '15': 'tissues_connective',
       '16': 'organs_skin', '17': 'organs_digestive', '18': 'organs_digestive', '19': 'organs_digestive', '20': 'organs_digestive',
       '21': 'organs_digestive', '22': 'organs_digestive', '23': 'organs_urinary', '24': 'organs_endocrine', '25': 'organs_reproductive',
       '26': 'organs_reproductive', '27': 'organs_reproductive'}
LINK = 'https://sites.google.com/umich.edu/secondlook-anki/home'
IDX = json.load(open(f'{D}/index.json')); T = IDX['thumb']; TW, TH, COLS = T['w'], T['h'], T['cols']
SLI = json.load(open(SL))
for c in IDX['chapters']:
    C = json.load(open(f'{D}/{c["id"]}.json'))
    old = [i for i in C['items'] if i.get('src') != 'umsl']
    if len(old) != len(C['items']): raise SystemExit('already merged: ' + c['id'])
    new = [x for x in SLI if MAP[x['deck'][:2]] == c['id']]
    if not new: continue
    new.sort(key=lambda x: (x['deck'], x['due']))
    add = []
    for x in new:
        topic = 'SecondLook: ' + re.sub(r'^\d+\s*', '', x['deck'])
        add.append({'id': x['id'], 't': x['t'], 'topic': topic, 'sub': '', 'desc': x['desc'], 'src': 'umsl', 'link': LINK,
                    'w': x['w'], 'h': x['h'], 'labels': x['labels']})
    items = old + add
    # thumbnails: keep the old tiles, add new ones cut from the micrograph area
    oldsheet = Image.open(f'{D}/thumb/{c["id"]}.webp').convert('RGB')
    rows = (len(items) + COLS - 1) // COLS
    sheet = Image.new('RGB', (COLS * TW, rows * TH), (16, 17, 20))
    for n in range(len(old)):
        sx, sy = (n % COLS) * TW, (n // COLS) * TH
        sheet.paste(oldsheet.crop((sx, sy, sx + TW, sy + TH)), (sx, sy))
    for k, x in enumerate(new):
        n = len(old) + k
        im = Image.open(f'{SLIMG}/{x["id"]}.webp').convert('RGB')
        x0, y0, x1, y1 = x['mic']
        if (x1 - x0) * (y1 - y0) > 0.08 * im.width * im.height: im = im.crop((x0, y0, x1, y1))
        s = max(TW / im.width, TH / im.height); im = im.resize((max(TW, round(im.width * s)), max(TH, round(im.height * s))), Image.LANCZOS)
        l, t = (im.width - TW) // 2, (im.height - TH) // 2
        sheet.paste(im.crop((l, t, l + TW, t + TH)), ((n % COLS) * TW, (n // COLS) * TH))
    sheet.save(f'{D}/thumb/{c["id"]}.webp', 'WEBP', quality=72, method=5)
    json.dump({'id': c['id'], 'items': items}, open(f'{D}/{c["id"]}.json', 'w'), separators=(',', ':'))
    topics = []
    for n, i in enumerate(items):
        if not topics or topics[-1]['name'] != i['topic']: topics.append({'name': i['topic'], 'items': []})
        topics[-1]['items'].append(n)
    c.update(n=len(items), topics=topics, titles=[i['t'] for i in items], subs=[i['sub'].split(' › ')[0] for i in items],
             words=[' '.join([i['t'], i['topic'], i['sub']] + ([i['desc']] if i['src'] == 'umsl' else [l['t'] for l in i['labels']])).lower() for i in items])
json.dump(IDX, open(f'{D}/index.json', 'w'), separators=(',', ':'))
print(sum(c['n'] for c in IDX['chapters']))
