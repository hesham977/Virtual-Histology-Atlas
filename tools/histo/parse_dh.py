import json,re,html,collections
P=json.load(open('dh/pages.json')); byid={p['id']:p for p in P}
def path(p):
    out=[]
    while p:
        out.append(html.unescape(p['title']['rendered'])); p=byid.get(p['parent'])
    return out[::-1]
items=[]
for p in P:
    try: h=open(f"dh/html/{p['id']}.html",encoding='utf-8',errors='ignore').read()
    except: continue
    base=re.findall(r'https://digitalhistology\.org/wp-content/uploads/[^"\' )]+?\.(?:jpg|jpeg|png)',h)
    ov=re.findall(r'<img\s+id="overlay-(\d+)"\s+src="([^"]+)"\s+alt="([^"]*)',h)
    bases=[b for b in dict.fromkeys(base) if not b.endswith('-ping.png') and 'trans.png' not in b]
    if not bases: continue
    desc=re.sub('<[^>]+>','',html.unescape(p['content']['rendered'])).strip()
    items.append({'id':p['id'],'link':p['link'],'path':path(p),'title':html.unescape(p['title']['rendered']),'desc':desc,'bases':bases,
      'ov':[(int(i),u,html.unescape(re.sub('<.*','',a)).strip(' >')) for i,u,a in ov]})
json.dump(items,open('dh/items.json','w'))
print(len(items), sum(len(i['ov']) for i in items))
print(collections.Counter(len(i['bases']) for i in items))
print(collections.Counter(' > '.join(i['path'][:2]) for i in items).most_common(60))
for i in items[:3]: print(i['path'],i['bases'],len(i['ov']))
