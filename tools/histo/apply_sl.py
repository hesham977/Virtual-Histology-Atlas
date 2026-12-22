"""Rewrite the SecondLook questions and answers from checked text files.
Usage: python3 apply_sl.py ORDER_JSON DATA_DIR TEXT_FILE...
Text line: number|question|answer;answer;...   "n|=m" copies slide m, "n|=x" removes the slide (picture owned by a third party).
ORDER_JSON lists the slides in number order, with the full set of label tiles."""
import json, sys
L = json.load(open(sys.argv[1])); D = sys.argv[2]; T = {}
for f in sys.argv[3:]:
    for s in open(f):
        if s.strip(): n, r = s.rstrip('\n').split('|', 1); assert int(n) not in T, n; T[int(n)] = r
def get(n):
    r = T[n]
    return get(int(r[1:])) if r[0] == '=' and r != '=x' else r
new, gone, bad = {}, [], []
for n, i in enumerate(L):
    if n not in T: bad.append((n, 'missing')); continue
    r = get(n)
    if r == '=x': gone.append(i['id']); continue
    q, a = r.split('|'); a = [x.strip() for x in a.split(';')]
    # an answer may itself contain "; " - it is then followed by a lower-case letter and belongs to the answer before it
    A = []
    for x in a:
        if A and x[:1].islower(): A[-1] += '; ' + x
        else: A.append(x)
    if len(A) != len(i['labels']): bad.append((n, len(i['labels']), len(A), i['labels'][0]['t'][:40]))
    new[i['id']] = (q, A, i['labels'])
print(len(new), 'gone', gone); [print(*b) for b in bad]
if bad: sys.exit(1)
json.dump(gone, open('/home/claude/lab/sl_gone.json', 'w'))
IDX = json.load(open(f'{D}/index.json'))
for c in IDX['chapters']:
    p = f'{D}/{c["id"]}.json'; C = json.load(open(p)); ch = False
    for x, i in enumerate(C['items']):
        if i['id'] not in new: continue
        q, A, labs = new[i['id']]; ch = True; i['t'] = q; i['labels'] = [dict(l, t=a) for l, a in zip(labs, A)]
        i['desc'] = ' '.join(a if a[-1] in '.?!' else a + '.' for a in A); c['titles'][x] = q; c['words'][x] = ' '.join([q, i['topic'], i['desc']]).lower()
    if ch: json.dump(C, open(p, 'w'), separators=(',', ':'), ensure_ascii=False)
json.dump(IDX, open(f'{D}/index.json', 'w'), separators=(',', ':'), ensure_ascii=False)
