# Adds arrows and names to images that had none. Spec: more_labels.txt, "id|Name@x,y;Name@x,y" (percent of the image). Run from the site root.
import json, math, os
import numpy as np, cairocffi as cairo
from PIL import Image
D = 'data-histo'; T = 'tools/histo/'
s = open(T + 'apply_labels.py').read(); exec(s[s.index('def arrow'):s.index('sheets, moved')])
S = {}
for l in open(T + 'more_labels.txt'):
    i, v = l.rstrip('\n').split('|'); S[i] = [(lambda n, c: {'n': n, 'x': float(c.split(',')[0]), 'y': float(c.split(',')[1])})(*p.rsplit('@', 1)) for p in v.split(';')]
J = json.load(open(f'{D}/index.json')); n = 0
for c in J['chapters']:
    f = f"{D}/{c['id']}.json"; d = json.load(open(f)); ch = 0
    for x, i in enumerate(d['items']):
        if i['id'] not in S: continue
        assert c['titles'][x] == i['t']
        i['labels'] = build(i, S.pop(i['id'])); c['words'][x] += ' ' + ' '.join(l['t'] for l in i['labels']).lower(); ch += 1
    if ch: json.dump(d, open(f, 'w'), ensure_ascii=False, separators=(',', ':')); n += ch
json.dump(J, open(f'{D}/index.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print(n, 'left', list(S))
