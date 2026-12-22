"""Mark every image as electron micrograph (e), light micrograph (l), both in one picture (b) or drawing/diagram (d).
Writes one letter per image to index.json (chapter field "k"). Run last, after any script that adds, removes or moves images. Usage: python3 set_modality.py DATA_DIR"""
import json, os, sys, collections
D = sys.argv[1]; M = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'modality.json'))); K = {i: k for k, v in M.items() for i in v}
IDX = json.load(open(f'{D}/index.json')); n = collections.Counter()
for c in IDX['chapters']: c['k'] = ''.join(K.get(i['id'], 'l') for i in json.load(open(f'{D}/{c["id"]}.json'))['items']); n.update(c['k'])
json.dump(IDX, open(f'{D}/index.json', 'w'), separators=(',', ':'), ensure_ascii=False); print(dict(n))
