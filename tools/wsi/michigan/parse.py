import pymupdf,json,re,urllib.parse as up,collections
d=pymupdf.open('m.pdf'); rows=[]; sec=''
for pn in range(262,306):
    p=d[pn]; T=p.find_tables().tables
    lk=[(l['from'],l['uri']) for l in p.get_links() if 'histologyslides' in l.get('uri','')]
    for t in T:
        for r in t.rows:
            c=[re.sub(r'\s+',' ',p.get_textbox(x).strip()) if x else '' for x in r.cells]; y0,y1=r.bbox[1],r.bbox[3]
            u=[x for b,x in lk if y0<=(b.y0+b.y1)/2<=y1]
            rows.append((pn+1,c,u[0] if u else ''))
json.dump(rows,open('rows.json','w'),ensure_ascii=False); print(len(rows)); print(sum(1 for r in rows if r[2]))
for r in rows[:14]+rows[200:206]: print(r)
print([ (r[0],r[1]) for r in rows if not r[2]][:90])
