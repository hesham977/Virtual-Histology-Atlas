"""Corrections of terms found while viewing every VCU and Human Protein Atlas image. Usage: python3 fix_terms.py DATA_DIR"""
import json, re, sys
D = sys.argv[1]; IDX = json.load(open(f'{D}/index.json')); n = 0
LAB = [  # (id prefix, exact label, new label, why)
 ('p2157', 'Muscularis mucosae', 'Muscularis', 'the uterine tube has no muscularis mucosae'),
 ('p2167', 'Muscularis mucosae', 'Muscularis (smooth muscle)', 'the bronchus has a smooth muscle layer, not a muscularis mucosae'),
 ('p2080', 'Submucosa', 'Lamina propria', 'the vagina has no submucosa'),
 ('p2', 'Muscularis mucosa', 'Muscularis mucosae', 'spelling'), ('p2', 'Mucinous acini', 'Mucous acini', 'standard term'),
 ('p2081', 'Epididymal glands', 'Duct of the epididymis', 'one coiled duct, not glands'),
 ('p2019', 'Alveolar cells type', 'Alveolar cell (pneumocyte)', 'cut text'),
 ('p2152', 'Ganglion', 'Nerve bundle', 'no neuronal cell bodies are present'), ('p2037', 'Ganglion', 'Small nerve', 'no neuronal cell bodies are present'),
 ('h', 'Principle cells', 'Principal cells', 'spelling'), ('h', 'Macrophages -', 'Macrophages', 'cut text')]
TIT = [('p2157', 'muscularis mucosae', 'muscularis'), ('p2167', 'muscularis mucosae', 'muscularis'), ('p2080', 'submucosal elements', 'lamina propria elements'), ('p2080', 'submucosa', 'lamina propria'),
 ('p2081', 'glandular elements', 'duct elements'), ('p2020', 'mucinous acini', 'mucous acini'), ('p2037', ': ganglion', ': small nerve'), ('h', ' NEW', ''), ('h', ' – keep as 8', ''), ('q2', 'HILPA', 'HILPDA')]
NOTE = ' In H&E, C cells are only suspected from their pale cytoplasm; calcitonin staining confirms them.'
for c in IDX['chapters']:
    p = f'{D}/{c["id"]}.json'; C = json.load(open(p)); ch = False
    for x, i in enumerate(C['items']):
        if i['src'] not in ('vcu', 'michigan', 'hpa'): continue
        a = json.dumps(i)
        for l in i['labels']:
            l['t'] = re.split(r'\s*>\s*\n', l['t'])[0]
            for q, o, w, _ in LAB:
                if i['id'].startswith(q) and l['t'] == o: l['t'] = w
        for q, o, w in TIT:
            if i['id'].startswith(q): i['t'] = i['t'].replace(o, w)
        i['t'] = re.sub(r'(muscularis mucosa)(?!e)', r'\1e', i['t']); i['desc'] = i['desc'].replace('rinciple cells', 'rincipal cells')
        if i['src'] == 'hpa' and any('arafollicular' in l['t'] for l in i['labels']) and NOTE not in i['desc']: i['desc'] += NOTE
        if json.dumps(i) != a:
            ch = True; n += 1; c['titles'][x] = i['t']; c['words'][x] = ' '.join([i['t'], i['topic'], i['desc'], *[l['t'] for l in i['labels']]]).lower()
    if ch: json.dump(C, open(p, 'w'), separators=(',', ':'), ensure_ascii=False)
json.dump(IDX, open(f'{D}/index.json', 'w'), separators=(',', ':'), ensure_ascii=False); print('items changed', n)
