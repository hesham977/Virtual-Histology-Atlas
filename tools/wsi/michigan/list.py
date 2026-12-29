import json,re,urllib.parse as up,collections
rows=json.load(open('rows.json')); by=collections.defaultdict(list); R={r['img'].lower():r for r in json.load(open('chk.json'))}
pg={r['u'].lower():r for r in R.values()}
A={r['u'].lower().lstrip('/'):r['img'].lower() for r in json.load(open('chk.json'))}
for pn,c,u in rows:
    if not u: continue
    p=up.unquote(u).split('.edu')[-1] if '.edu' in u else u; k=p.lstrip('/').lower(); im=A.get(k)
    c=[x for x in c if x and x not in('Virtual','Slide','Virtual Slide','Virtual EM Slide')]
    t=[x for x in c if len(x)>9]; by[im].append((c[0] if c and len(c[0])<16 else '',max(t,key=len) if t else ''))
out=[]
for im,L in by.items():
    G=[x for x in L if x[1][:1].isupper() or x[1][:1].isdigit()] or L
    d=max((x[1] for x in G),key=len); i=max((x[0] for x in L),key=len); out.append((im,i,d))
miss=set(R)-set(by); print(len(out),len(miss))
json.dump([out,sorted(miss)],open('lst.json','w'),ensure_ascii=False)
