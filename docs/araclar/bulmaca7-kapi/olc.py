"""7 bulmaca oyununun web kapısı: sitenin gerçek sayfasında, TEK açık Chromium ile. Temel: motorcycle-kapi/olc.py. Kilit ve tekrar: kapi.sh.
kullanım: python3 olc.py [--oyun a,b] [--gorunum a,b] [--dil tr,en] [--sure sn] [--yeniden]     ortam: ADRES, K (kanıt klasörü)
Her iş (oyun × görünüm × dil) kendi sonucunu yazar: K/<oyun>/<görünüm>-<dil>.json. Aynı paketle bitmiş iş yeniden koşulmaz.
çıkış: 0 hepsi geçti · 1 bitti, geçmeyen var · 3 süre doldu, iş kaldı (yeniden çağır)."""
import argparse, base64, hashlib, json, os, shutil, signal, socket, subprocess, sys, tempfile, time, urllib.error, urllib.request
from pathlib import Path
import websocket
ap = argparse.ArgumentParser(); ap.add_argument("--oyun", default="tekrota,sontas,fener,korbuz,kilim,sozyolu,merdiven"); ap.add_argument("--gorunum", default=""); ap.add_argument("--dil", default="tr,en")
ap.add_argument("--sure", type=int, default=55); ap.add_argument("--yeniden", action="store_true"); ap.add_argument("--seviyeler", action="store_true"); a = ap.parse_args()
A = os.environ.get("ADRES", "https://pr-stage.158-180-58-125.sslip.io").rstrip("/"); K = Path(os.environ.get("K", "/storage/emulated/0/Download/bulmaca7-yayin"))
#               W     H    dokunma kabuk   iPhone/iPad
V = {"dik-360x800": (360, 800, 1, "phone", 0), "dik-412x915": (412, 915, 1, "phone", 0), "tel-915x412": (915, 412, 1, "phone", 0), "tel-844x390": (844, 390, 1, "phone", 1), "tel-844x340": (844, 340, 1, "phone", 1),
     "tel-667x320": (667, 320, 1, "phone", 1), "tablet-820x1180": (820, 1180, 1, "phone", 1), "tablet-1180x820": (1180, 820, 1, "phone", 1),
     "sahne-1000x564": (1366, 768, 0, "page", 0), "sahne-873x491": (1366, 657, 0, "page", 0), "sahne-830x467": (1280, 633, 0, "page", 0), "buyuk-1366x768": (1366, 768, 0, "bp", 0), "tamekran-1920x1080": (1920, 1080, 0, "fs", 0)}
# Dikeye çevrilince ekran: 340 ve 320, Safari çubuklarıyla kısalmış yatay YÜKSEKLİK; aynı telefonun dikey genişliği 390 (iPhone 13-15) ve 375 (iPhone SE). Öbürlerinde en ile boy yer değiştirir.
# Koordinasyon kararı T311 (30 Ara 2026): Safari çubuklu iPhone görünümlerinde yalnız TAHTA hücresi/satırı 44 px (iOS 44 pt); düğmeler ve öbür görünümler 48.
# Koordinasyon kararı T313, 30 Ara 2026; sahip değiştirene kadar: Kelime Merdiveni'nin HARF tuşları (data-hit=key) yalnız iPhone SE dikeyinde (375x547) 44x44. T314: SİLME tuşu da, yalnız harflerle aynı satırdayken (oyunda `own` düzeni). Öbür düğmeler 48.
TUS_ESIK = {("merdiven", "tel-667x320", "cevrilmis"): 44}
TAHTA_ESIK = {"tel-844x340": 44, "tel-667x320": 44}
CEVRIK = {"tel-844x340": (390, 664), "tel-667x320": (375, 547)}
H_ = lambda s: f'[data-hit="{s}"]'
# adım: (kanıt adı, sırayla basılacaklar, beklenen ekran); "COZ" = İpucu/Uygula düğmeleriyle bulmacayı bitir
BULMACA = {"cikis": ".exit", "tahta": ".board", "ekran": "document.querySelector('[data-screen]')?.dataset.screen", "ilk": "home", "adim": [
    ("menu", [], "home"), ("ayarlar", [H_("settings")], "settings"), ("nasil", [H_("back"), H_("how")], "how"), ("seviyeler", [H_("back"), H_("levels")], "levels"), ("oyun", [H_("level") + ":not([disabled])"], "game"),
    ("sonuc", ["COZ"], "result"), ("son-bolum-tahtasi", [H_("levels"), H_("tab-4"), H_("level") + ":not([disabled])"], "game"), ("ipucu", [H_("hint")], "game"), ("duraklat", [H_("menu")], "pause")], "oyuna": (H_("resume"), "game")}
if a.seviyeler: BULMACA |= {"adim": [("menu", [], "home"), ("seviyeler", [H_("levels")], "levels")], "oyuna": None}   # ara tarama; ayrı K ile koş, kapı yerine geçmez
CAPY = {"cikis": "[data-shell=exit]", "tahta": "#boardWrap", "ekran": "([...document.querySelectorAll('.overlay')].find(e=>e.checkVisibility())?.id||'oyun')", "ilk": "start", "adim": [
    ("menu", [], "start"), ("seviyeler", ["#levelsBtn"], "menu"), ("nasil", ["#closeMenu", "#howBtn"], "how"), ("ayarlar", ["#closeHow", "#settingsBtn"], "settings"), ("oyun", ["#closeSettings", "#play"], "oyun")], "oyuna": None, "pencere": ("menu", "how", "settings")}   # kendi kapatması olan pencere çıkışı örtebilir (standart §3)
MAC = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Safari/605.1.15"
OLC = (Path(__file__).parent / "olc.js").read_text(encoding="utf-8"); OLC = OLC[OLC.index("(w, P)"):].rstrip().rstrip(";")
for q in (signal.SIGTERM, signal.SIGHUP): signal.signal(q, lambda *_: sys.exit(143))
class Dustu(Exception): pass

class Tarayici:
    """Bir Chromium; işaretçi türü (dokunma / fare) açılışta sabitlenir, işler arasında açık kalır."""
    def __init__(s, tel):
        s.tel, s.n, s.log, s.dis, s.oyun = tel, 0, [], {}, ""
        with socket.socket() as k: k.bind(("127.0.0.1", 0)); port = k.getsockname()[1]
        s.prof = tempfile.mkdtemp(prefix="b7-k-")
        s.pr = subprocess.Popen(["chromium-browser", "--headless=new", "--no-sandbox", "--disable-gpu", f"--remote-debugging-port={port}", "--remote-allow-origins=*", "--no-first-run", "--mute-audio", "--user-data-dir=" + s.prof]
            + ([] if tel else ["--blink-settings=primaryPointerType=4,availablePointerTypes=4,primaryHoverType=2,availableHoverTypes=2"]) + ["about:blank"], stdout=-3, stderr=-3, start_new_session=True)
        try:
            for _ in range(200):
                try: pg = next(t for t in json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json", timeout=1)) if t["type"] == "page"); break
                except Exception: time.sleep(.1)
            else: raise RuntimeError("Chromium açılmadı")
            s.ws = websocket.create_connection(pg["webSocketDebuggerUrl"], timeout=30, suppress_origin=True)
            for x in ("Page", "Runtime", "Log", "Network"): s.call(x + ".enable")
            s.call("Page.addScriptToEvaluateOnNewDocument", source="""for(const o of [Element.prototype]) for(const k of ['requestFullscreen','webkitRequestFullscreen']){const f=o[k]; if(f) o[k]=function(...a){const c=top.fsSay||={site:0,oyun:0}; c[window===top?'site':'oyun']++; return f.apply(this,a)}}
              if(window!==top) for(const k of ['pushState','replaceState']){const f=History.prototype[k]; History.prototype[k]=function(...a){top.hsSay=(top.hsSay||0)+1; return f.apply(this,a)}}
              addEventListener('securitypolicyviolation',e=>{(top.cspSay||=[]).push(e.violatedDirective+' '+e.blockedURI)})""")
        except BaseException: s.kapat(); raise
    def kapat(s):
        try: os.killpg(s.pr.pid, 9); s.pr.wait(10)
        except Exception: pass
        shutil.rmtree(s.prof, ignore_errors=True)
    def olay(s, x):
        m, p = x.get("method", ""), x.get("params", {})
        if m == "Runtime.exceptionThrown": s.log.append("EXC " + (p["exceptionDetails"].get("exception", {}).get("description") or p["exceptionDetails"].get("text", ""))[:300])
        elif m == "Runtime.consoleAPICalled" and p["type"] == "error": s.log.append("KONSOL " + " ".join(str(v.get("value", v.get("description", ""))) for v in p["args"])[:250])
        elif m == "Log.entryAdded" and p["entry"]["level"] == "error": s.log.append("LOG " + p["entry"].get("text", "")[:250] + " " + p["entry"].get("url", "")[-90:])
        elif m == "Network.requestWillBeSent":
            u = p["request"]["url"]
            if not u.startswith((A + "/", "data:", "blob:", "about:")): s.dis.setdefault("oyun" if f"/{s.oyun}/play/" in p.get("documentURL", "") else "sayfa", set()).add(u[:110])
    def call(s, m, **k):
        s.n += 1; me = s.n; s.ws.send(json.dumps({"id": me, "method": m, "params": k}))
        while True:
            x = json.loads(s.ws.recv())
            if x.get("id") == me: return x.get("result", {"_hata": x.get("error")})
            s.olay(x)
    def ev(s, e):
        r = s.call("Runtime.evaluate", expression=e, returnByValue=True, awaitPromise=True)
        return "HATA " + str(r["exceptionDetails"].get("exception", {}).get("description"))[:200] if "exceptionDetails" in r else r.get("result", {}).get("value")
    def g(s, e): return s.ev(f"(w=>{{if(!w||!w.document.body) return null; const document=w.document; return ({e})}})(document.querySelector('#frame iframe')?.contentWindow)")

def bekle(fn, sn=8):
    t = time.time() + sn
    while time.time() < t:
        r = fn()
        if r and not str(r).startswith("HATA"): return True
        time.sleep(.05)
    return False

def sunucu(oyun):
    """Tarayıcısız: başlıklar, yönlendirme, dizine açıklık."""
    son = []; ok = lambda ad, k, ek="": son.append([ad, bool(k), "" if k else str(ek)[:300]])
    class Yok(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *_): return None
    def al(yol):
        try: r = urllib.request.build_opener(Yok).open(urllib.request.Request(A + yol, headers={"User-Agent": "Mozilla/5.0"}), timeout=20)
        except urllib.error.HTTPError as h: r = h
        return r.status, r.headers, r.read()
    d, b, _ = al(f"/{oyun}/play/"); csp = " ".join(b.get_all("Content-Security-Policy") or [])
    ok("play 200, CSP connect-src 'none' + script-src 'self'", d == 200 and "connect-src 'none'" in csp and "script-src 'self';" in csp, [d, csp]); ok("play noindex, no-cache", "noindex" in " ".join(b.get_all("X-Robots-Tag") or []) and "no-cache" in (b.get("Cache-Control") or ""), dict(b))
    d, b, _ = al(f"/{oyun}/"); ok("/<id>/ → oyun sayfası 301", d == 301 and (b.get("Location") or "").endswith(f"/oyun/{oyun}/"), [d, b.get("Location")])
    harita = al("/sitemap.xml")[2].decode()
    for y in (f"/oyun/{oyun}/", f"/en/game/{oyun}/"):
        d, b, h = al(y); ok(f"{y} 200, sayfada noindex yok, site haritasında", d == 200 and b"noindex" not in h and f"<loc>https://zepleron.com{y}</loc>" in harita, [d, b"noindex" in h])
        if "sslip.io" not in A: ok(f"{y} başlıkta noindex yok", "noindex" not in " ".join(b.get_all("X-Robots-Tag") or []), dict(b))
    return son

def kos(t, oyun, gor, dil, klasor):
    W, H, TEL, MOD, IP = V[gor]; P = CAPY if oyun == "capyknots" else BULMACA; ev, g, call = t.ev, t.g, t.call; t.oyun = oyun
    son, ekran, dok = [], {}, []; SAYFA = f"/oyun/{oyun}/" if dil == "tr" else f"/en/game/{oyun}/"
    def ok(ad, k, ek=""):
        son.append([ad, None if k is None else bool(k), "" if k else str(ek)[:500]])
        if not k: print("   UNKNOWN" if k is None else "   FAIL", ad, str(ek)[:300], flush=True)
    ek = lambda: g(P["ekran"]); olur = lambda x, sn=8: bekle(lambda: ek() == x, sn); FS, FULL, ACIK = "!!document.fullscreenElement", "document.body.classList.contains('is-full')", "!!document.querySelector('#frame iframe')"
    TABS = "(t=>!!t&&getComputedStyle(t).display!=='none')(document.querySelector('.stage__tabs'))"; KAPALI = lambda: bekle(lambda: ev(f"!{ACIK}&&!{FULL}&&!{FS}"), 5); CIK = MOD in ("phone", "fs")
    def tap(x, y):
        if TEL: call("Input.dispatchTouchEvent", type="touchStart", touchPoints=[{"x": x, "y": y}]); call("Input.dispatchTouchEvent", type="touchEnd", touchPoints=[])
        else:
            call("Input.dispatchMouseEvent", type="mouseMoved", x=x, y=y)
            for q in ("mousePressed", "mouseReleased"): call("Input.dispatchMouseEvent", type=q, x=x, y=y, button="left", clickCount=1)
    def tap_el(s):
        r = ev(f"(()=>{{const e=document.querySelector({json.dumps(s)}); if(!e||!e.checkVisibility()) return null; if(!{FULL}&&!{FS}) e.scrollIntoView({{block:'center',behavior:'instant'}}); const r=e.getBoundingClientRect(); return [r.x+r.width/2,r.y+r.height/2]}})()")
        if isinstance(r, list): tap(*r)
        return isinstance(r, list)
    KUTU = lambda s: f"(()=>{{const e=[...document.querySelectorAll({json.dumps(s)})].filter(e=>e.checkVisibility({{checkVisibilityCSS:true}})&&e.getBoundingClientRect().width&&!e.closest('[inert]'))[0]; if(!e) return null; if(e.closest('[data-scroll]')) e.scrollIntoView({{block:'nearest'}}); const f=w.frameElement.getBoundingClientRect(), r=e.getBoundingClientRect(); return [f.x+r.x+r.width/2,f.y+r.y+r.height/2]}})()"
    def bas(s):
        r = []
        if not bekle(lambda: (r.append(g(KUTU(s))), isinstance(r[-1], list))[1], 4): return False
        tap(*r[-1]); return True
    def dur(): bekle(lambda: g("document.fonts.status==='loaded'&&!document.getAnimations().some(a=>a.playState==='running'&&a.effect?.getComputedTiming().endTime<1e6)"), 3); g("new Promise(r=>w.requestAnimationFrame(()=>w.requestAnimationFrame(()=>r(1))))")
    def shot(ad): (klasor / f"{gor}-{dil}-{ad}.jpg").write_bytes(base64.b64decode(call("Page.captureScreenshot", format="jpeg", quality=80)["data"]))
    def olc(ad, bek):
        if MOD == "fs" and not ev(FS): raise Dustu(ad)
        dur(); r = g(f"({OLC})(w,{json.dumps({'cikis': P['cikis'], 'dokunma': bool(TEL), 'tahta': P['tahta'], 'tahtaEsik': TAHTA_ESIK.get(gor, 48), 'tusEsik': TUS_ESIK.get((oyun, gor, ad), 48)})})")
        if not isinstance(r, dict): ok(ad + ": ölçüm", False, r); return
        ekran[ad] = {"cerceve": [r["W"], r["H"]], "yazi": r["enYazi"], "hedef": r["enHedef"], "cikis": r["cikis"], "tahta": r["tahta"], "uyari": r["uyari"][:12]}
        dok.append({"screen": f"{oyun}-{gor}-{dil}-{ad}", "state": ad, "platform": "android", "viewport": {"w": r["W"], "h": r["H"]}, "scale": 1, "insets": dict.fromkeys(("top", "right", "bottom", "left"), 0), "targets": r["targets"], "texts": r["texts"], "dpr": 1, "t": int(time.time() * 1000)})
        ok(f"{ad}: yazı ≥12, hedef boyu, taşma/kesişme/örtülme/kaydırma yok", not r["kotu"] and r["targets"] and (r["tahta"] or bek not in ("game", "result", "oyun")) and ek() == bek, [ek(), r["kotu"][:10]])
        ok(f"{ad}: site ×/ev yok, oyunun çıkışı {'var' if CIK else 'yok (sayfa)'}", not ev(TABS) and (bool(r["cikis"]) == CIK or bek in P.get("pencere", ())), [ev(TABS), r["cikis"]]); shot(ad)
    def boy(w, h): call("Emulation.setDeviceMetricsOverride", width=w, height=h, deviceScaleFactor=1, mobile=bool(TEL), screenOrientation={"type": "portraitPrimary" if h > w else "landscapePrimary", "angle": 0 if h > w else 90})
    def ac(): call("Page.navigate", url=A + SAYFA); return bekle(lambda: ev(f"location.pathname==={json.dumps(SAYFA)}&&document.readyState==='complete'&&!!document.querySelector('[data-play]')"), 25)
    def oyna():
        tap_el("[data-play]"); r = olur(P["ilk"], 20) and bekle(lambda: ev("document.querySelector('#frame iframe').contentDocument.readyState==='complete'"))
        if MOD == "fs": tap_el("#fs"); bekle(lambda: ev(FS))
        if MOD == "bp": tap_el(".bp-btn")
        if MOD == "page": ev("document.getElementById('frame').scrollIntoView({block:'center',behavior:'instant'})")
        if CIK: bekle(lambda: isinstance(g(KUTU(P["cikis"])), list), 4)
        return r
    call("Page.navigate", url="about:blank"); call("Storage.clearDataForOrigin", origin=A, storageTypes="local_storage,indexeddb"); t.log.clear(); t.dis.clear()
    call("Emulation.setUserAgentOverride", userAgent=MAC if IP else t.ua, **({"platform": "MacIntel"} if IP else {})); boy(W, H); call("Emulation.setTouchEmulationEnabled", enabled=bool(TEL), maxTouchPoints=5)
    if not ac(): ok("oyun sayfası açılıyor", False, ev("[location.href,document.title]")); return son, ekran, dok
    ok("sayfa yana taşmıyor", ev("document.documentElement.scrollWidth<=innerWidth"), ev("document.documentElement.scrollWidth"))
    acildi = oyna(); ok("Oyna → oyun menüsü", acildi, ek())
    if not acildi: return son, ekran, dok
    ok("oyun dili = sayfa dili", oyun == "capyknots" or g("document.documentElement.lang") == dil, g("document.documentElement.lang"))
    if TEL: ok("telefon kabuğu; Fullscreen API " + ("0 (iPhone/iPad)" if IP else "istendi"), ev(FULL) and ((ev("window.fsSay") is None and not ev(FS)) if IP else (ev("window.fsSay?.site") or 0) >= 1), [ev(FULL), ev("window.fsSay")])
    for ad, basilacak, bek in P["adim"]:
        for s in basilacak:
            if s == "COZ":   # yayın paketinde test köprüsü yok: oyunun kendi İpucu → Uygula düğmesi
                r = g("(()=>{for(let i=0;i<4000;i++){const e=document.querySelector('[data-screen=game] [data-hit=hint]'); if(!e) return i; e.click()} return -1})()"); ok("ipucu düğmesiyle bulmaca bitiyor", isinstance(r, (int, float)) and r > 0, r)
            else: ok(f"{ad}: {s} basılıyor", bas(s))
        if not olur(bek): ok(f"{ad}: ekran açılıyor", False, [ek(), "beklenen " + bek]); break
        olc(ad, bek)
    if P["oyuna"]: bas(P["oyuna"][0]); ok("duraklattan oyuna dönüş", olur(P["oyuna"][1]), ek())
    KAYIT = f"Object.keys(localStorage).filter(k=>!/^zp[._]/.test(k)).join()"
    if oyun != "capyknots" and not a.seviyeler: ok(f"kayıt yalnız {oyun}.v1", ev(KAYIT) == oyun + ".v1", ev(KAYIT))
    if MOD == "phone":
        cw, ch = CEVRIK.get(gor, (H, W)); boy(cw, ch); bekle(lambda: g(f"w.innerWidth==={cw}")); olc("cevrilmis", ek()); boy(W, H); bekle(lambda: g(f"w.innerWidth==={W}"))
        ev("history.back()"); ok("Geri → site sorusu", bekle(lambda: ev("!!document.getElementById('cikis')?.open"), 4)); tap_el('[data-cikis="kal"]'); ok("Kal → oyun açık", bekle(lambda: ev(f"{ACIK}&&!document.getElementById('cikis').open"), 4))
        if dil == "tr":   # standart §6.4: başka sayfaya gidip gerçek geri
            ev("document.fullscreenElement&&document.exitFullscreen().catch(()=>{})"); ev("location.href='/gizlilik/'"); bekle(lambda: ev("location.pathname==='/gizlilik/'&&document.readyState==='complete'"), 20); h = call("Page.getNavigationHistory")
            call("Page.navigateToHistoryEntry", entryId=h["entries"][h["currentIndex"] - 1]["id"]); bekle(lambda: ev(f"location.pathname==={json.dumps(SAYFA)}&&document.readyState==='complete'&&!!document.querySelector('[data-play]')"), 20)
            if not bekle(lambda: isinstance(g(KUTU(P["cikis"])), list), 1.5): ev(ACIK) or oyna()
            ok("gerçek geri dönüşte oyunun çıkışı var, site düğmesi yok", bekle(lambda: isinstance(g(KUTU(P["cikis"])), list), 6) and not ev(TABS))
        bas(P["cikis"]); ok("çıkış düğmesi oyunu kapatır, sayfa normal", KAPALI(), [ev(ACIK), ev(FULL), ev(FS)])
    elif MOD == "fs": bas(P["cikis"]); ok("çıkış yalnız tam ekrandan çıkar", bekle(lambda: ev("!" + FS), 5) and ev(ACIK)); ok("sayfada çıkış düğmesi kalkar", bekle(lambda: g(KUTU(P["cikis"])) is None, 4))
    ok("oyunun Fullscreen / history çağrısı 0", not (ev("window.fsSay?.oyun||0") or ev("window.hsSay||0")), ev("[window.fsSay,window.hsSay]"))
    ok("CSP ihlali 0", not ev("window.cspSay") and not [l for l in t.log if "Content Security Policy" in l], [ev("window.cspSay"), t.log[:3]]); ok("oyunun dış isteği 0", not t.dis.get("oyun"), t.dis.get("oyun")); ok("konsol / JS hatası 0", not t.log, t.log[:5])
    return son, ekran, dok

surum = {}
def surumu(o):
    if o not in surum:
        try: surum[o] = hashlib.sha1(urllib.request.urlopen(urllib.request.Request(f"{A}/{o}/play/index.html", headers={"User-Agent": "Mozilla/5.0"}), timeout=20).read()).hexdigest()[:10]
        except Exception as x: surum[o] = None; print("ATLANDI", o, "paket adreste yok:", x)
    return surum[o]
oyunlar = [o for o in a.oyun.split(",") if surumu(o)]; gorunum = a.gorunum.split(",") if a.gorunum else list(V); isler = [(o, "sunucu", "-") for o in oyunlar] + [(o, v, d) for tel in (1, 0) for o in oyunlar for v in gorunum if V[v][2] == tel for d in a.dil.split(",")]
dosya = lambda i: K / i[0] / (f"{i[1]}-{i[2]}.json" if i[1] != "sunucu" else "sunucu.json")
def oku(i):
    try: x = json.loads(dosya(i).read_text(encoding="utf-8"))
    except (OSError, ValueError): return None
    return x if x["surum"] == surum[i[0]] and x["adres"] == A else None
bitti = lambda x: bool(x) and (x["tamam"] or x["deneme"] >= 3); t0 = time.time(); t = None; kaldi = [i for i in isler if a.yeniden or not bitti(oku(i))]; enuzun = 12
try:
    while kaldi:
        if time.time() - t0 + enuzun > a.sure and t: break
        i = kaldi.pop(0); o, v, d = i; b = time.time(); dosya(i).parent.mkdir(parents=True, exist_ok=True); onceki = oku(i); tamam, ekran, dok = True, {}, []
        try:
            if v == "sunucu": son = sunucu(o)
            else:
                if t is None or t.tel != V[v][2]: t and t.kapat(); t = Tarayici(V[v][2]); t.ua = t.ev("navigator.userAgent").replace("Headless", "")
                son, ekran, dok = kos(t, o, v, d, dosya(i).parent)
        except Dustu as x: son, tamam = [[f"tam ekran sürüyor ({x})", None, "tarayıcı düşürdü"]], False
        except Exception as x:
            son, tamam = [["betik durdu", None, repr(x)[:300]]], False
            if t: t.kapat(); t = None
        sn = round(time.time() - b, 1); enuzun = max(enuzun, sn) if v != "sunucu" else enuzun
        dosya(i).write_text(json.dumps({"oyun": o, "gorunum": v, "dil": d, "surum": surum[o], "adres": A, "tamam": tamam, "deneme": 1 + (onceki["deneme"] if onceki and not a.yeniden else 0), "sure": sn, "sonuc": son, "ekran": ekran}, ensure_ascii=False, indent=0), encoding="utf-8")
        if dok: (K / o / f"probe-{v}-{d}.json").write_text(json.dumps(dok, ensure_ascii=False), encoding="utf-8")
        print("SONUÇ", o, v, d, sum(x[1] is True for x in son), "/", len(son), f"{sn} sn", "" if tamam else "YARIM", flush=True)
        if not tamam and not bitti(oku(i)): kaldi.append(i)
finally:
    if t: t.kapat()
xs = [oku(i) for i in isler]; gecmeyen = [f"{x['oyun']} {x['gorunum']} {x['dil']}: {s[0]}" for x in xs if x for s in x["sonuc"] if s[1] is not True]
print(f"TOPLAM {sum(bitti(x) for x in xs)}/{len(xs)} iş, geçmeyen madde {len(gecmeyen)}, bu parça {time.time() - t0:.0f} sn"); K.mkdir(parents=True, exist_ok=True); (K / "gecmeyen.txt").write_text("\n".join(gecmeyen) + "\n", encoding="utf-8")
print("KARAR (oyun başına, 13 görünüm × 2 dil + sunucu; süzgeçle koşulsa da tamına bakar)")
for o in a.oyun.split(","):
    if not surum[o]: print(f"  {o:<10} PAKET YOK"); continue
    tum = [(o, "sunucu", "-")] + [(o, v, d) for v in V for d in ("tr", "en")]; ys = [oku(i) for i in tum]; var = [y for y in ys if bitti(y)]
    kotu = [f"{y['gorunum']} {y['dil']}: {s[0]} {'UNKNOWN' if s[1] is None else 'FAIL'} {s[2]}" for y in var for s in y["sonuc"] if s[1] is not True]
    karar = "FAIL" if any(" FAIL " in k for k in kotu) else "UNKNOWN" if kotu else "PASS" if len(var) == len(tum) else "EKSİK"
    print(f"  {o:<10} {karar}  iş {len(var)}/{len(tum)}, geçmeyen {len(kotu)}"); (K / o).mkdir(exist_ok=True); (K / o / "karar.txt").write_text(f"{o} {karar} iş {len(var)}/{len(tum)} paket {surum[o]} {A}\n" + "\n".join(kotu) + "\n", encoding="utf-8")
sys.exit(3 if kaldi else 1 if gecmeyen or not oyunlar else 0)
