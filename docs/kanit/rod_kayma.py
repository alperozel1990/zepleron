"""rod_kayma.py <kaç>: Opera yatay, Oyna ile açılış; menü görüntüsünün ref'e göre dikey ötelemesi (1 ve 6 sn sonra)"""
import sys,os,time
n=int(sys.argv[1]); sys.argv=['x','opera','yok','rideordie']
exec(open(os.path.expanduser('~/projects/zepleron/docs/kanit/tel_bulmaca.py')).read().split("\nfront()\n")[0])
import numpy as np; from PIL import Image
s=open(os.path.expanduser('~/projects/zepleron/docs/kanit/kayma.py')).read(); exec(s[s.index('def kay('):s.index('def ref(')])
K='/storage/emulated/0/Download/rod-yayin/106488e0/opera-acilis'; os.makedirs(K,exist_ok=True); R=os.environ['TMPDIR']+'/o1.jpg'; t0=time.time()
for i in range(n):
    if time.time()-t0>85: print('süre, kalan',n-i); break
    front(); t=time.strftime('%H%M%S')
    for _ in range(4):
        x=next((x for x in tree() if x['k']=='Button' and x['t']=='Oyna' and x['b'][3]-x['b'][1]>100),None)
        if x: break
        mw('scroll','down'); time.sleep(.6)
    tap(x); o=[]; e=time.time()+25
    while time.time()<e:
        p=f'{K}/{t}-a.jpg'; mw('shot',p,'--scale','0.4'); m=np.asarray(Image.open(p).convert('RGB'),int)
        if m.shape[1]>m.shape[0] and (abs(m[20:70,490:800]-[243,175,45]).sum(2)<90).mean()>.4: break   # HIZLI MAÇ tabelası göründü
        time.sleep(.3)
    else: print(t,'menü gelmedi'); break
    time.sleep(1); mw('shot',p,'--scale','0.4'); o.append(kay(p,R)); time.sleep(5); q=f'{K}/{t}-b.jpg'; mw('shot',q,'--scale','0.4'); o.append(kay(q,R))
    print(t,'öteleme px (1 sn, 6 sn):',o,'çubuk',bar(tree()),flush=True); mw('tap',225,130); time.sleep(2.5)
