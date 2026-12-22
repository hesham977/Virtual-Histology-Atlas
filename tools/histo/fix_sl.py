"""Second check of the SecondLook answers against the books. Usage: python3 fix_sl.py DATA_DIR"""
import json, sys
D = sys.argv[1]; IDX = json.load(open(f'{D}/index.json')); n = 0
R = [('50-67% of leukocytes', '50-70% of leukocytes'), ('26-28% of leukocytes', '20-40% of leukocytes'), ('8-9% of leukocytes', '3-8% of leukocytes'), ('1-5% of leukocytes', '1-4% of leukocytes'), ('0-0.3% of leukocytes', 'Less than 1% of leukocytes'),
 ('All are compound tubuloacinar glands', 'All are compound glands with a branching duct system: the parotid is acinar, the submandibular and sublingual glands are tubuloacinar'),
 ('its fibers are a type of Sharpey\'s fibers', 'the ends of its fibers buried in bone and cementum are Sharpey\'s fibers'),
 ('Name the structures that light passes before reaching the retina', 'Name the structures on the path of light to the retina, and where the optic nerve leaves'),
 ('Part of the distal convoluted tubule', 'Part of the distal tubule, where the thick ascending limb ends and the convoluted part begins'),
 ('Lumen of the distal convoluted tubule (red)', 'Lumen of the distal tubule (red)')]
seen = set()
for c in IDX['chapters']:
    p = f'{D}/{c["id"]}.json'; C = json.load(open(p)); ch = False
    for x, i in enumerate(C['items']):
        if i['src'] != 'umsl': continue
        s = json.dumps(i)
        for a, b in R:
            if a in i['t'] + i['desc']: seen.add(a)
            i['t'] = i['t'].replace(a, b); i['desc'] = i['desc'].replace(a, b)
            for l in i['labels']: l['t'] = l['t'].replace(a, b)
        if json.dumps(i) != s: ch = True; n += 1; c['titles'][x] = i['t']; c['words'][x] = ' '.join([i['t'], i['topic'], i['desc']]).lower()
    if ch: json.dump(C, open(p, 'w'), separators=(',', ':'), ensure_ascii=False)
json.dump(IDX, open(f'{D}/index.json', 'w'), separators=(',', ':'), ensure_ascii=False); print('slides changed', n, 'not found', [a for a, _ in R if a not in seen])
