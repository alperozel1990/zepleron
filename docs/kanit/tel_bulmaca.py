#!/usr/bin/env python3
"""Yedi bulmaca, gerçek telefon (mw). tel_bulmaca.py <chrome|opera> <ac|test|yatay> <oyun> [x1,y1 x2,y2 ...]
ac: sayfayı aç, oyuna gir, tahtayı yaz. test: hamle + dönüş + Geri + çıkış + kaldığı yer. Sonuç: bulmaca/sonuc.md"""
import re, subprocess, sys, time
D = "/storage/emulated/0/Download/telefon-30ara/bulmaca"
PK = {"chrome": "com.android.chrome", "opera": "com.opera.browser"}
BAR = {"chrome": "id=url_bar", "opera": "id=url_field"}
URL = "https://pr-stage.158-180-58-125.sslip.io/oyun/%s/"
br, mode, g = sys.argv[1:4]; pts = [tuple(map(int, p.split(","))) for p in sys.argv[4:]]
def mw(*a, t=60):
    r = subprocess.run(["mw", *map(str, a)], capture_output=True, text=True, timeout=t); return r.stdout + r.stderr
LN = re.compile(r'#(\d+) (\w+)(?: "(.*?)")?(?: \((.*?)\))? \[(\d+),(\d+)-(\d+),(\d+)\](.*)')
def tree():
    o = []
    for l in mw("tree").splitlines():
        m = LN.match(l)
        if m: o.append(dict(id=m[1], k=m[2], t=m[3] or "", d=m[4] or "", b=tuple(map(int, m.group(5, 6, 7, 8))), f=m[9], l=l))
    return o
def game(T):
    a = next((i for i, x in enumerate(T) if x["k"] == "Button" and x["d"] == "Çıkış"), None)
    if a is None: return []
    z = next((i for i, x in enumerate(T) if i > a and x["t"] == "Zepleron Studios"), len(T))
    return T[a:z-1]
TM = re.compile(r"\b\d+:\d\d\b")
def state(G): return [TM.sub("", x["t"] + "|" + x["d"] + ("|kapalı" if "disabled" in x["f"] else "")) for x in G if not re.fullmatch(r"\d+:\d\d", x["t"])]
def find(T, *names):
    for n in names:
        for x in T:
            if n in (x["t"], x["d"]) or x["t"].startswith(n) or x["d"].startswith(n): return x
def tap(x): b = x["b"]; mw("tap", (b[0]+b[2])//2, (b[1]+b[3])//2); 
def bar(T): return any(BAR[br] in x["f"] for x in T)
def shot(n): mw("shot", f"{D}/{br}-{g}-{n}.jpg", "--scale", "0.4")
def log(s):
    print(s, flush=True); open(D + "/sonuc.md", "a").write(s + "\n")
def front():
    if PK[br] not in mw("status"): log(f"DUR: ön planda başka uygulama: {mw('status').strip()}"); sys.exit(2)
def until(fn, s=12):
    e = time.time() + s
    while True:
        T = tree(); r = fn(T)
        if r or time.time() > e: return T, r
        time.sleep(.4)
def goto():
    T = tree(); x = next((x for x in T if BAR[br] in x["f"]), None)
    if not x: log("DUR: adres çubuğu yok"); sys.exit(2)
    mw("click", "#" + x["id"]); time.sleep(1.2); mw("type", URL % g); mw("enter"); time.sleep(3)
def site_oyna():
    for _ in range(4):
        T, x = until(lambda T: next((x for x in T if x["k"] == "Button" and x["t"] == "Oyna" and x["b"][3]-x["b"][1] > 100), None), 14 if _ == 0 else 2)
        if x: break
        mw("scroll", "down")
    tap(x); return until(lambda T: game(T) and not bar(T), 14)
def oyuna_gir():
    T, x = until(lambda T: find(game(T), "Oyna, ", "Devam")); ad = x["d"] or x["t"]; tap(x); time.sleep(1.5)
    G = game(tree())
    if find(G, "Nasıl oynanır") and not find(G, "Menü"):
        mw("wait", "Tam ekrandan çıkmak", 45, "--gone"); T, x = until(lambda T: next((x for x in game(T) if x["d"] == "Oyna" or x["t"] == "Oyna"), None)); tap(x)
    until(lambda T: find(game(T), "Menü")); time.sleep(1); return ad
def over(G):
    """çıkış düğmesi ile oyunun öbür öğeleri; düğmeler birbirine; ekran dışı."""
    W, H = map(int, re.search(r"(\d+)x(\d+)", mw("status")).groups()); B = [x for x in G if "click" in x["f"]]; e = G[0]["b"]; bad = []
    hit = lambda a, b: min(a[2], b[2]) - max(a[0], b[0]) > 7 and min(a[3], b[3]) - max(a[1], b[1]) > 7
    bad += [f"çıkış×{x['t'] or x['d']}" for x in G[1:] if hit(e, x["b"]) and x["k"] != "Image"]
    bt = [x for x in B if x["k"] in ("Button", "ToggleButton")]
    bad += [f"{a['d'] or a['t']}×{b['d'] or b['t']}" for i, a in enumerate(bt) for b in bt[i+1:] if hit(a["b"], b["b"])]
    bad += [f"küçük/taşan {x['d'] or x['t']} {x['b']}" for x in bt if x["b"][2] > W or x["b"][3] > H or min(x["b"][2]-x["b"][0], x["b"][3]-x["b"][1]) < 60]
    return bad
def site_x(T): return [x["l"][:60] for x in T if x["f"].strip().endswith("id=close") or x["d"] == "Oyunu kapat"]
def same(s):
    """ağaç geç tazelenir: aynı olana kadar en çok 6 sn bekle"""
    return until(lambda T: state(game(T)) == s, 6)[1]
ok = lambda c: "PASS" if c else "FAIL"
front()
if mode in ("ac", "yatay"):
    if mode == "ac" or bar(tree()): goto()
    T, r = site_oyna(); time.sleep(1); T = tree()
    fs = not bar(T); sx = site_x(T); shot("menu" if mode == "ac" else "yatay-menu"); m = over(game(T))
    ad = oyuna_gir(); T = tree(); G = game(T); shot("oyun" if mode == "ac" else "yatay"); o = over(G)
    log(f"\n## {g} · {br} · {'dikey' if mode=='ac' else 'yatay'} ({time.strftime('%H:%M')}, {re.search(r'[0-9]+x[0-9]+', mw('status'))[0]})\n- Tam ekran: {ok(fs and not bar(T))} · site ×/ev yok: {ok(not sx)} {sx or ''}· çakışma/taşma menü: {ok(not m)} {m or ''} oyun: {ok(not o)} {o or ''}")
    if mode == "ac":
        for x in G: print(x["l"][:170])
elif mode == "gecis5":
    s = state(game(tree())); r = []
    for i in range(1, 6):
        front(); mw("open", "local.kokpit"); time.sleep(5); mw("open", PK[br]); time.sleep(3); e = same(s); x = find(game(tree()), "Seviye"); x and tap(x); time.sleep(2); T = tree()
        r.append(f"{i}:{'ok' if e and not bar(T) else 'SORUN'}"); shot(f"g{i}")
    log(f"- Uygulama değiştirme x5 (çökme yok, tahta aynı, tam ekran döndü): {ok(all(z.endswith('ok') for z in r))} {' '.join(r)}")
else:
    from PIL import Image, ImageChops
    def fark(n):
        """tahta bölgesi (tam ekran dikey): hamle anındaki görüntüye göre değişen piksel %"""
        A, B = (Image.open(f"{D}/{br}-{g}-{k}.jpg").convert("L").crop((0, 182, 432, 800)) for k in ("hamle", n))
        h = ImageChops.difference(A, B).histogram(); return round(100 * sum(h[40:]) / sum(h), 2)
    P = lambda n: (lambda f: f"{ok(f < f0 / 3)} (fark %{f})")(fark(n))
    a = state(game(tree())); shot("once")
    if mode == "test" and len(pts) > 1: mw("--fast", "swipe", *pts[0], *pts[1], 350) if len(pts) == 2 else mw("--fast", "gesture", '[{"points":%s,"start":0,"duration":%d}]' % ([list(p) for p in pts], 300*len(pts)))
    elif pts: mw("--fast", "tap", *pts[0])
    time.sleep(1.5); shot("hamle"); f0 = fark("once")
    free = subprocess.run("free -m", shell=True, capture_output=True, text=True).stdout.split("\n")[1].split()[6]
    front(); mw("open", "local.kokpit"); time.sleep(6); mw("open", PK[br]); time.sleep(3.5)
    shot("donus"); T = tree(); G = game(T); b0 = bar(T); s = state(G); x = find(G, "Seviye"); x and tap(x); time.sleep(2.5); shot("donus-dokunus"); T = tree()
    df = [y for x, y in zip(a, s) if x != y and "|" in y and "Geri al" not in y and "Baştan" not in y][:2]
    log(f"- Hamle: {ok(f0 > .05)} (tahta %{f0} değişti) {str(df)[:150]}")
    log(f"- Uygulama değiştirip dönme (boş {free} MB): çökme yok {ok(bool(G))} · tahta aynı {P('donus-dokunus')} · dönünce çubuk {'var' if b0 else 'yok'}, ilk dokunuş tam ekran {ok(not bar(T))}")
    for n in (1, 2):
        mw("key", "back"); time.sleep(1.8); T = tree()
        if find(T, "Oyunda kal"): break
    q = find(T, "Oyunda kal"); shot("geri"); q and tap(q); time.sleep(1.5); T = tree()
    x = find(game(T), "Seviye"); x and tap(x); time.sleep(2.5); shot("kal"); T = tree()
    log(f"- Geri: {n}. basışta soruyor {ok(bool(q))} · Oyunda kal, sonraki dokunuş tam ekran {ok(not bar(T))} · tahta aynı {P('kal')}")
    tap(game(T)[0]); time.sleep(2); T = tree(); out = not game(T) and bar(T); shot("cikis")
    if out:
        site_oyna(); time.sleep(1); ad = oyuna_gir(); shot("devam")
        log(f"- Oyunun çıkışı sayfaya döndü PASS · yeniden Oyna → '{ad}' kaldığı yer {P('devam')}")
    else: log(f"- Oyunun çıkışı sayfaya döndü {ok(out)}")
