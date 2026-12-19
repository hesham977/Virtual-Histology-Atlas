import os,sys,urllib.request,concurrent.futures as cf,time,hashlib
urls=open(sys.argv[1]).read().split()
out=sys.argv[2]
def fn(u): return os.path.join(out, u.split('/wp-content/uploads/')[1].replace('/','_'))
def get(u):
    f=fn(u)
    if os.path.exists(f) and os.path.getsize(f)>0: return 0
    for k in range(4):
        try:
            d=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=90).read()
            open(f,'wb').write(d); return len(d)
        except Exception as e: time.sleep(3*(k+1))
    print('fail',u); return 0
with cf.ThreadPoolExecutor(10) as ex: n=sum(ex.map(get,urls))
print('bytes',n)
