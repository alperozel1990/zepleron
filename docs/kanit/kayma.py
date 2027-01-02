#!/usr/bin/env python3
"""T192 C: kayma.py <oyun> <kaç> [site]. Yatay Opera, Oyna ile açılış; kayma = görüntünün referansa göre dikey ötelemesi."""
import sys, os, time, json
g, n = sys.argv[1], int(sys.argv[2]); site = sys.argv[3] if len(sys.argv) > 3 else ""
sys.argv = ["x", "opera", "yok", g]
src = open(os.path.dirname(os.path.abspath(__file__)) + "/tel_bulmaca.py").read().split("\nfront()\n")[0]
exec(src)
if site: URL = site
from PIL import Image
import numpy as np
K = D + "/kayma"; os.makedirs(K, exist_ok=True); W0 = time.time()
def cek(ad): p = f"{K}/{ad}.jpg"; mw("shot", p, "--scale", "0.4"); return p
def kay(p, r):
    """piksel (tam ölçek) öteleme; satır kenar profiliyle"""
    A, B = (np.abs(np.diff(np.asarray(Image.open(q).convert("L"), float)[:, 100:-100], axis=0)) for q in (p, r))
    if A.shape != B.shape: return 999
    s = lambda d: np.abs((A[d:] - B[:len(B)-d]) if d >= 0 else (A[:d] - B[-d:])).mean()
    return round(min(range(-40, 41), key=lambda d: s(d) + abs(d)*.002) / .4)
def ref(ad, p):
    r = f"{K}/ref-{g}-{ad}.jpg"
    if not os.path.exists(r): Image.open(p).save(r)
    return kay(p, r)
def yaz(**k): print(json.dumps(k, ensure_ascii=False), flush=True); open(K + "/kayma.jsonl", "a").write(json.dumps(dict(oyun=g, saat=time.strftime("%H:%M:%S"), **k), ensure_ascii=False) + "\n")
for i in range(n):
    if time.time() - W0 > 45: print("süre: kalan", n - i); break
    front(); t = time.strftime("%H%M%S")
    if "2340x1080" not in mw("status"): print("DUR: yatay değil"); break
    if os.environ.get("YENI"): goto()
    T, r = site_oyna()
    if not r: print("DUR: oyun açılmadı", [x["l"][:90] for x in T][:12]); break
    time.sleep(1.2); a = cek(f"{g}-{t}-menu"); km = ref("menu", a)
    x = find(game(tree()), "Oyna, ", "Devam"); ko = None
    if x: tap(x); time.sleep(2); b = cek(f"{g}-{t}-oyun"); ko = ref("oyun", b)
    T = tree(); H = max((x["b"][3] for x in game(T)), default=0); ek = dict(menu=km, oyun_px=ko, cubuk=bar(T), agac_alt=H, t=t)
    if abs(km) >= 8 or abs(ko or 0) >= 8:
        time.sleep(5); ad = "oyun" if x else "menu"; ek["5sn"] = ref(ad, cek(f"{g}-{t}-5sn")); y = find(game(tree()), "Seviye")
        tap(y) if y else mw("tap", 1170, 540)
        time.sleep(2); ek["dokunus"] = ref(ad, cek(f"{g}-{t}-dokunus"))
    ek["yeni"] = bool(os.environ.get("YENI")); yaz(**ek)
    c = game(tree()); c and tap(c[0]); time.sleep(1.5)
