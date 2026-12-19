import json,re,os,sys,html,concurrent.futures as cf,urllib.request,time
P=json.load(open('dh/pages.json'))
os.makedirs('dh/html',exist_ok=True)
def get(p):
    f=f"dh/html/{p['id']}.html"
    if os.path.exists(f) and os.path.getsize(f)>1000: return
    for k in range(4):
        try:
            r=urllib.request.urlopen(urllib.request.Request(p['link'],headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read()
            open(f,'wb').write(r); return
        except Exception as e: time.sleep(3*(k+1))
    print('fail',p['link'])
with cf.ThreadPoolExecutor(8) as ex: list(ex.map(get,P))
print('done')
