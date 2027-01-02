"""dene.py <chrome|opera> <sayfa> <kaç> [git]"""
import sys,os,time,json,re  
br0,g,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); git='git' in sys.argv; dikey='dikey' in sys.argv
sys.argv=['x',br0,'yok',g]
exec(open(os.path.expanduser('~/projects/zepleron/docs/kanit/tel_bulmaca.py')).read().split("\nfront()\n")[0])
from PIL import Image
K=os.path.expanduser('~/.cache/opk/');W0=time.time()
def olc(T): return '\n'.join(x['t'] or x['d'] for x in T if re.match(r'OLC\d',x['t'] or x['d']))
def serit(p):
    """üstte site şeridi: x=60..100 (oyunun solundaki çentik boşluğu siyah) ve x=400 sütunlarında koyu (20,19,27) satır sayısı → cihaz px"""
    m=Image.open(p).convert('RGB');k=0
    for y in range(60):
        c=m.getpixel((8,y)); 
        if sum(c)<20: break
        k=y+1
    return round(k/.4)
for i in range(n):
    if time.time()-W0>95: print('süre, kalan',n-i);break
    front()
    if git: goto()
    T,r=site_oyna()
    if not r: print('DUR açılmadı',[x['l'][:80] for x in T][:10]);break
    time.sleep(1.5); T=tree(); t=time.strftime('%H%M%S'); p=f'{K}{br}-{g}-{t}.jpg'; mw('shot',p,'--scale','0.4')
    k=serit(p); G=game(T); y0=G[0]['b'][1] if G else None
    print(t,g,'KAYMA' if k>8 else 'düz',k,'çıkış_y',y0,flush=True)
    open(K+'dene.jsonl','a').write(json.dumps(dict(br=br,g=g,t=t,kay=k,y0=y0,olc=olc(T)),ensure_ascii=False)+'\n')
    if k>8 and g.endswith('-olc'):
        time.sleep(5.5)
        for q in (1,2,3): mw('tap',240,560); time.sleep(2.2); mw('shot',p.replace('.jpg',f'-d{q}.jpg'),'--scale','0.4'); print('dokunuş',q,'şerit',serit(p.replace('.jpg',f'-d{q}.jpg')))
        p2=p.replace('.jpg','-gosterge.jpg'); mw('shot',p2,'--scale','0.4'); T=tree(); G=game(T); print('gösterge açılınca: şerit',serit(p2),'çıkış_y',G and G[0]['b'][1]); print(olc(T)[:2500])
    if os.environ.get('DUR') and k>8: print('kaymada bırakıldı');break
    c=game(tree()); c and tap(c[0]); time.sleep(1.5)
    if g.endswith('olc2'): SAY=next((x['t'] for x in tree() if x['t'].startswith('SAY ')),'SAY yok')

if g.endswith('olc2'): print(SAY)
