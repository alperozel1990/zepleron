"""Motorcycle web kapısı: DENEME ADRESİNDE, sitenin gerçek sayfasında, bir görünüm = bir Chromium (~1 dk). Temel: esik-kapi/olc.py.
kullanım: [BOLUM=sahne|sonuc] flock ~/.cache/moto-agir.lock python3 olc.py <görünüm> <tr|en> [kanıt klasörü]
BOLUM boş = yerleşim + davranış, 3B çizim boş (hızlı) · sahne = gerçek 3B çizim, menü + sürüş · sonuc = sonuç ekranı: yalnız game.js tarayıcıda aynı kaynağın deneme derlemesiyle (QA=…/build/aday-qa/game.js) değiştirilir, bot bitirir
Ölçüm işlevleri oyun masasınındır: motorcycle/docs/kanit/menu/say.mjs (olc) + masaustu/dolgu.mjs (dolgu)."""
import base64, json, os, re, shutil, signal, socket, subprocess, sys, tempfile, time, urllib.request
import websocket
YOK = os.environ.get("FONT") == "yok"   # woff2 istekleri engellenir: yazı tipi hiç inmemiş gibi
BOLUM = os.environ.get("BOLUM", ""); SAHNE = BOLUM == "sahne"; SONUC = BOLUM == "sonuc"
A = os.environ.get("ADRES", "https://pr-stage.158-180-58-125.sslip.io"); AD, DIL = sys.argv[1:3]
K = sys.argv[3] if len(sys.argv) > 3 else "/storage/emulated/0/Download/motorcycle-yayin/8bb9b70"; os.makedirs(K, exist_ok=True)
#            W     H    dokunma mod   ipad
V = {"sahne-1366x768": (1366, 768, 0, "page", 0), "sahne-1366x657": (1366, 657, 0, "page", 0), "sahne-1280x633": (1280, 633, 0, "page", 0),
     "buyuk-1366x768": (1366, 768, 0, "bp", 0), "tamekran-1366x768": (1366, 768, 0, "fs", 0), "tamekran-1920x1080": (1920, 1080, 0, "fs", 0),
     "dik-390x844": (390, 844, 1, "phone", 0), "dik-360x800": (360, 800, 1, "phone", 0), "dik-412x915": (412, 915, 1, "phone", 0), "tel-915x412": (915, 412, 1, "phone", 0),
     "tel-844x390": (844, 390, 1, "phone", 1), "tel-844x340": (844, 340, 1, "phone", 1), "tel-667x320": (667, 320, 1, "phone", 1),
     "tablet-dik-820x1180": (820, 1180, 1, "phone", 1), "tablet-1180x820": (1180, 820, 1, "phone", 1)}
W, H, TEL, MOD, IP = V[AD]; DIK = H > W
SAYFA = "/oyun/motorcycle/" if DIL == "tr" else "/en/game/motorcycle/"
MK = os.path.expanduser("~/projects/motorcycle/docs/kanit/")
oku = lambda f, ad: re.search(r"^export const " + ad + r" = (.*?^\});?$", open(MK + f, encoding="utf-8").read(), re.S | re.M).group(1)
OLC, DOLGU = oku("menu/say.mjs", "olc"), oku("masaustu/dolgu.mjs", "dolgu")
MAC = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Safari/605.1.15"
with socket.socket() as s: s.bind(("127.0.0.1", 0)); C = s.getsockname()[1]
for q in (signal.SIGTERM, signal.SIGHUP): signal.signal(q, lambda *a: sys.exit(143))
prof = tempfile.mkdtemp(prefix="moto-k-")
pr = subprocess.Popen(["chromium-browser", "--headless=new", "--no-sandbox", "--use-gl=angle", "--use-angle=gl-egl", "--ignore-gpu-blocklist", f"--remote-debugging-port={C}",
    "--remote-allow-origins=*", "--no-first-run", "--mute-audio", "--user-data-dir=" + prof, f"--window-size={W},{H}"]
    + ([] if TEL else ["--blink-settings=primaryPointerType=4,availablePointerTypes=4,primaryHoverType=2,availableHoverTypes=2"]) + ["about:blank"], stdout=-3, stderr=-3, start_new_session=True)
olculen = {}; log, dis, ctx, son, snap, n, t0 = [], {}, {}, [], [], [0], time.time()
def ok(a, k, ek=""):
    son.append([a, k if k is None else bool(k), str(ek)[:400]]); print({None: "UNKNOWN"}.get(k, "ok  " if k else "FAIL"), a, ek if not k else "", flush=True)
def olay(x):
    m, p = x.get("method", ""), x.get("params", {})
    if m == "Runtime.executionContextCreated":
        c = p["context"]; a = c.get("auxData", {})
        if a.get("isDefault"): ctx[a["frameId"]] = c["id"]
    elif m == "Runtime.exceptionThrown": log.append("EXC " + (p["exceptionDetails"].get("exception", {}).get("description") or p["exceptionDetails"].get("text", ""))[:300])
    elif m == "Runtime.consoleAPICalled" and p["type"] == "error": log.append("KONSOL " + " ".join(str(v.get("value", v.get("description", ""))) for v in p["args"])[:250])
    elif m == "Log.entryAdded" and p["entry"]["level"] == "error": log.append("LOG " + p["entry"].get("text", "")[:250] + " " + p["entry"].get("url", "")[-90:])
    elif m == "Fetch.requestPaused": n[0] += 1; ws.send(json.dumps({"id": n[0], "method": "Fetch.fulfillRequest", "params": {"requestId": p["requestId"], "responseCode": 200, "responseHeaders": [{"name": "content-type", "value": "text/javascript"}], "body": qa}}))
    elif m == "Network.requestWillBeSent":
        u = p["request"]["url"]
        if not u.startswith((A, "data:", "blob:", "about:")): dis.setdefault("oyun" if "/motorcycle/play/" in p.get("documentURL", "") else "sayfa", set()).add(u[:110])
def call(m, **a):
    n[0] += 1; me = n[0]; ws.send(json.dumps({"id": me, "method": m, "params": a}))
    while True:
        x = json.loads(ws.recv())
        if x.get("id") == me: return x.get("result", {"_hata": x.get("error")})
        olay(x)
def ev(e, f=False, jest=False):
    a = {}
    if f:
        t = [c["frame"]["id"] for c in call("Page.getFrameTree")["frameTree"].get("childFrames", []) if "/motorcycle/play" in c["frame"]["url"]]
        if not t or t[0] not in ctx: return None
        a = {"contextId": ctx[t[0]]}
    r = call("Runtime.evaluate", expression=e, returnByValue=True, awaitPromise=True, userGesture=jest, **a)
    if "exceptionDetails" in r: return "HATA " + r["exceptionDetails"].get("exception", {}).get("description", "")[:200]
    return r.get("result", {}).get("value")
g = lambda e: ev(e, True)
def bekle(fn, sn=12):
    t = time.time() + sn
    while time.time() < t:
        r = fn()
        if r and not str(r).startswith("HATA"): return True
        time.sleep(.1)
    return False
def tap(x, y):
    if TEL: call("Input.dispatchTouchEvent", type="touchStart", touchPoints=[{"x": x, "y": y}]); time.sleep(.05); call("Input.dispatchTouchEvent", type="touchEnd", touchPoints=[])
    else:
        call("Input.dispatchMouseEvent", type="mouseMoved", x=x, y=y)
        for t in ("mousePressed", "mouseReleased"): call("Input.dispatchMouseEvent", type=t, x=x, y=y, button="left", clickCount=1)
def tap_el(s):
    r = ev(f"(()=>{{const e=document.querySelector({json.dumps(s)}); if(!e) return null; if(!document.body.classList.contains('is-full')&&!document.fullscreenElement) e.scrollIntoView({{block:'center'}}); const r=e.getBoundingClientRect(); return [r.x+r.width/2,r.y+r.height/2]}})()")
    if isinstance(r, list): tap(*r)
    return isinstance(r, list)
KUTU = lambda i: f"(()=>{{const e=[...document.querySelectorAll('[data-id=\"{i}\"]')].filter(e=>e.checkVisibility({{checkVisibilityCSS:true}})&&e.getBoundingClientRect().width&&!e.closest('[inert]')).pop(); if(!e) return null; const r=e.getBoundingClientRect(); return [r.x,r.y,r.width,r.height]}})()"
def bas(i):
    time.sleep(.35); r = g(KUTU(i))
    if not isinstance(r, list): return False
    f = ev("(r=>[r.x,r.y])(document.querySelector('#frame iframe').getBoundingClientRect())"); tap(f[0] + r[0] + r[2] / 2, f[1] + r[1] + r[3] / 2); time.sleep(.35); return True
def tus(c, kod, t=.08):
    call("Input.dispatchKeyEvent", type="keyDown", code=c, key=kod); time.sleep(t); call("Input.dispatchKeyEvent", type="keyUp", code=c, key=kod)
def shot(a):
    p = f"{K}/{AD}-{DIL}-{BOLUM + '-' if BOLUM else ''}{'fontsuz-' if YOK else ''}{a}.jpg"; open(p, "wb").write(base64.b64decode(call("Page.captureScreenshot", format="jpeg", quality=82)["data"])); return p
EKRAN = "document.body?.dataset.screen"; ek = lambda: g(EKRAN); olur = lambda s, sn=8: bekle(lambda: ek() == s, sn)
TABS = "(t=>!!t&&getComputedStyle(t).display!=='none')(document.querySelector('.stage__tabs'))"
ACIK, FULL, FS = "!!document.querySelector('#frame iframe')", "document.body.classList.contains('is-full')", "!!document.fullscreenElement"
CIKIS = MOD in ("phone", "fs")
class Dustu(Exception): pass
def olc(ekran, durum=None, kare=True):
    if MOD == "fs" and not ev(FS): raise Dustu(ekran)   # koşu ortasında tam ekran yok: ölçüm geçersiz, baştan
    time.sleep(.35); r, z = g(f"({OLC})()"), g(f"({DOLGU})()")
    if not isinstance(r, dict) or not isinstance(z, dict): ok(ekran + ": ölçüm", False, [r, z]); return
    s = r["snap"]; s["screen"] = f"{AD}-{DIL}-{ekran}"; snap.append(s); kotu = r["kotu"] + z["kotu"]; olculen[ekran] = {"yazi": r["enYazi"], "hedef": round(r["enHedef"]), "cikis": z["cik"], "cerceve": s["viewport"]}
    ok(f"{ekran}: yazı ≥12, taşma/kaydırma/örtülme/kesişme yok, hedef boyu, dolu düğme", not kotu and (durum is None or ek() == durum), [ek(), kotu[:8]])
    ok(f"{ekran}: site ×/ev yok; " + ("oyunun çıkışı var" if CIKIS else "çıkış düğmesi yok"), not ev(TABS) and bool(z["cik"]) == CIKIS, [ev(TABS), z["cik"]])
    print("     ", ekran, "yazı", r["enYazi"], "hedef", round(r["enHedef"]), "çıkış", z["cik"] and [z["cik"]["w"], z["cik"]["h"], z["cik"]["bosluk"]], "çerçeve", s["viewport"], flush=True); kare and shot(ekran)
def ac():
    call("Page.navigate", url=A + SAYFA); bekle(lambda: ev("document.readyState==='complete'&&!!document.querySelector('[data-play]')"), 30); time.sleep(.4)
def oyna():
    tap_el("[data-play]"); r = bekle(lambda: ek() == "title" or TURN(), 40)
    if MOD == "fs" and not BOLUM: tap_el("#fs"); bekle(lambda: ev(FS))
    if MOD == "bp": tap_el(".bp-btn")
    if not ev(FS) and MOD != "phone": ev("document.getElementById('frame').scrollIntoView({block:'center'})") if MOD == "page" else ev("scrollTo(0,0)")
    bekle(lambda: g("document.fonts.status==='loaded'"), 10); time.sleep(.6); return r
TURN = lambda: g("!document.querySelector('.turn').hidden") is True
HIZ = "Number(document.querySelector('.hud .v')?.textContent||0)"
KAPALI = lambda: bekle(lambda: ev(f"!{ACIK}&&!{FULL}&&!{FS}"), 6)
def dondur(w, h): boy(w, h); return bekle(lambda: TURN() == (h > w), 8)
kare = []
def ciz(a):   # başsız tarayıcı gerçek çizimde çok yavaş (benzetim geri sayımda kalıyor): sürerken kapalı, görüntüde açık
    g(f"window.__ciz={'true' if a else 'false'}")
    if a: t = time.time(); g("new Promise(r=>{let n=0; const f=()=>++n<4?requestAnimationFrame(f):r(n); requestAnimationFrame(f); setTimeout(()=>r(n),25000)})"); kare.append(round(time.time() - t, 1))
def yaris():
    bas("dirt"); olur("tracks"); bas("start"); r = olur("race", 60); time.sleep(.8); return r
try:
    for _ in range(150):
        try: pg = next(t for t in json.load(urllib.request.urlopen(f"http://127.0.0.1:{C}/json", timeout=1)) if t["type"] == "page"); break
        except Exception: time.sleep(.2)
    ws = websocket.create_connection(pg["webSocketDebuggerUrl"], timeout=60, suppress_origin=True)
    for x in ("Page", "Runtime", "Log", "Network"): call(x + ".enable")
    call("Page.addScriptToEvaluateOnNewDocument", source="""for(const [o,k] of [[Element.prototype,'requestFullscreen'],[Element.prototype,'webkitRequestFullscreen']]){const f=o[k]; if(f) o[k]=function(...a){const c=top.fsSay||={site:0,oyun:0}; c[window===top?'site':'oyun']++; return f.apply(this,a)}}
      if(window!==top) for(const k of ['pushState','replaceState']){const f=history[k]; History.prototype[k]=function(...a){top.hsSay=(top.hsSay||0)+1; return f.apply(this,a)}}
      else if(screen.orientation?.lock){const f=screen.orientation.lock; ScreenOrientation.prototype.lock=function(y){(window.yonSay||=[]).push(y); return f.call(this,y)}}
      {const L=top.fsL||=[], T=()=>Math.round(performance.now()), f=Document.prototype.exitFullscreen; Document.prototype.exitFullscreen=function(...a){L.push([T(),'ÇAĞRI '+(window===top?'site':'oyun')]); return f.apply(this,a)}; if(window===top) document.addEventListener('fullscreenchange',()=>L.push([T(),!!document.fullscreenElement]))}
      addEventListener('securitypolicyviolation',e=>{(top.cspSay||=[]).push(e.violatedDirective+' '+e.blockedURI)})""")
    call("Page.addScriptToEvaluateOnNewDocument", source="if(window!==top){window.__ciz=false; const G=WebGL2RenderingContext.prototype; for(const k of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced','clear','blitFramebuffer']){const f=G[k]; G[k]=function(...a){if(window.__ciz) f.apply(this,a)}}}")
    if SONUC: qa = base64.b64encode(open(os.environ["QA"], "rb").read()).decode(); call("Fetch.enable", patterns=[{"urlPattern": "*/motorcycle/play/game.js*"}])
    if IP: call("Emulation.setUserAgentOverride", userAgent=MAC, platform="MacIntel")
    boy = lambda w, h: call("Emulation.setDeviceMetricsOverride", width=w, height=h, deviceScaleFactor=1, mobile=bool(TEL), screenOrientation={"type": "portraitPrimary" if h > w else "landscapePrimary", "angle": 0 if h > w else 90})
    boy(W, H); call("Emulation.setTouchEmulationEnabled", enabled=bool(TEL), maxTouchPoints=5)
    ac(); ok("sayfa: başlık, yana taşma yok", "Motorcycle" in ev("document.title") and ev("document.documentElement.scrollWidth<=innerWidth"), ev("[document.title,document.documentElement.scrollWidth]")); BOLUM or shot("sayfa")
    ok("Oyna → oyun açıldı", oyna(), ek()); ok("oyun dili sayfadan", g("document.documentElement.lang") == DIL, g("document.documentElement.lang"))
    if TEL: ok("telefon kabuğu açık", ev(FULL)); ok("tam ekran API " + ("0 (iPhone/iPad)" if IP else "kabukta istendi"), (ev("window.fsSay") is None and not ev(FS)) if IP else (ev("window.fsSay?.site") or 0) >= 1, [ev("window.fsSay"), ev(FS)]); print("      tam ekran şu an:", ev(FS))
    if TEL and not IP: ok("site yatay kilit istedi", ev("(window.yonSay||[]).includes('landscape')"), ev("window.yonSay"))
    if SONUC:
        ok("yarış açıldı", yaris(), ek()); g("void(__qa.step(1),__qa.auto(true))"); t = time.time()
        while time.time() - t < 200 and g("(()=>{__qa.step(1200,false); return __qa.step(1).phase})()") != "done": pass
        ok("yarış bitti, sonuç ekranı", olur("result", 15), ek())
        if MOD == "fs": tap_el("#fs"); bekle(lambda: ev(FS)); bekle(lambda: isinstance(g(KUTU("exit")), list), 4)   # yarış sayfada biter, sonuçta tam ekrana geçilir
        olc("sonuc", "result")
        if TEL: dondur(H, W); olc("sonuc-dikey"); dondur(W, H); bas("exit"); ok("sonuçta çıkış → sorusuz kapanır (kaybolacak yarış yok)", KAPALI())
        elif MOD == "fs": bas("exit"); ok("sonuçta çıkış yalnız tam ekrandan çıkar", bekle(lambda: ev("!" + FS)) and ev(ACIK))
    elif SAHNE:
        if DIK: shot("cevir"); boy(H, W); olur("title"); time.sleep(1)
        ciz(1); shot("menu"); ciz(0); ok("yarış açıldı", yaris(), ek())
        if DIK: W, H = H, W
        if TEL:
            y = H * .75; P = lambda d: [{"x": W * .22, "y": y - d, "id": 1}]   # sol başparmak ileri = gaz
            call("Input.dispatchTouchEvent", type="touchStart", touchPoints=P(0)); [call("Input.dispatchTouchEvent", type="touchMove", touchPoints=P(d)) for d in (15, 40, 70)]
        else: call("Input.dispatchKeyEvent", type="keyDown", code="KeyW", key="w", windowsVirtualKeyCode=87)
        h = bekle(lambda: (g(HIZ) or 0) > 20, 25); print("      hız", g(HIZ), g("document.querySelector('.hud').innerText.replace(/\\s+/g,' ')")); ok("gaz verince motosiklet hızlanıyor (>20 km/sa)", h, g(HIZ))
        if MOD == "fs": tap_el("#fs"); bekle(lambda: ev(FS)); bekle(lambda: isinstance(g(KUTU("exit")), list), 4); ek() == "pause" and bas("resume")   # son anda: tarayıcı düşürmeden; site düğmesine basınca odak çıkar, oyun duraklar
        ciz(1); shot("yaris-1"); MOD == "fs" and ok("kare tam ekranda çekildi, oyunun çıkışı var", ev(FS) and isinstance(g(KUTU("exit")), list), [ev(FS), ev("fsL")]); ciz(0); time.sleep(1.5); ciz(1); shot("yaris-2"); print("      ", g(HIZ), "çizim açıkken 3 kare:", kare, "sn")
        if TEL: call("Input.dispatchTouchEvent", type="touchEnd", touchPoints=[])
        else: call("Input.dispatchKeyEvent", type="keyUp", code="KeyW", key="w", windowsVirtualKeyCode=87)
        ok("hâlâ yarışta, çizim var", ek() == "race" and g("!document.querySelector('canvas').hidden"), ek())
    elif DIK:
        olc("cevirme"); m = g("document.querySelector('.turn').innerText.replace(/\\s+/g,' ').trim()"); ok("çevirme metni", ("Ekranı yan çevir" if DIL == "tr" else "Turn your screen sideways") in m, m)
        bas("exit"); ok("çevirmede çıkış → kapanır, sayfa normal", KAPALI()); ok("yeniden açılır", oyna()); ok("yan çevirince menü", dondur(H, W) and olur("title")); ok("yarış başladı", yaris(), ek())
        ok("YARIŞTA dikey → çevirme ekranı", dondur(W, H)); olc("cevirme-yarista"); bas("exit"); ok("çevirmede çıkış önce sorar", olur("confirm") and ev(ACIK), ek()); olc("cevirme-soru", "confirm")
        bas("no"); ok("Vazgeç → çevirme ekranı, oyun açık", bekle(TURN) and ev(ACIK), ek()); bas("exit"); olur("confirm"); bas("yes"); ok("P1: yarışta dikey + çıkış + Evet → oyun kapandı", KAPALI(), [ev(ACIK), ev(FULL), ev(FS)])
    else:
        olc("menu", "title"); bas("settings"); olc("ayarlar", "settings")
        if not TEL: bas("controls"); olc("kontroller", "controls"); bas("back")
        bas("back"); bas("dirt"); olc("pistler", "tracks"); bas("gp"); olc("pistler-gp", "tracks"); bas("back"); bas("tutorial"); ok("öğretici açıldı", olur("race", 60) and bekle(lambda: g("!document.querySelector('.lesson').hidden")), ek()); time.sleep(.8); olc("ogretici", "race")
        bas("pause"); olur("pause"); bas("quit"); olur("confirm"); bas("yes"); ok("öğreticiden menüye", olur("title"), ek()); ok("yarış açıldı", yaris(), ek()); olc("yaris", "race")
        if TEL: bas("pause")
        else: tus("KeyP", "p")
        ok("duraklat", olur("pause"), ek()); olc("duraklat", "pause"); bas("restart"); olc("soru", "confirm"); bas("no"); bas("settings"); olc("yarista-ayarlar", "settings")
        if TEL:
            bas("exit"); ok("duraklat ayarlarından çıkış önce sorar", olur("confirm") and ev(ACIK), ek()); olc("cikis-soru", "confirm"); bas("no"); ok("Vazgeç → duraklat, oyun açık", olur("pause") and ev(ACIK), ek()); bas("resume"); ok("sürer", olur("race"), ek())
            ev("history.back()"); ok("Android Geri → site sorusu, oyun durdu", bekle(lambda: ev("!!document.getElementById('cikis')?.open")) and olur("pause"), ek()); shot("geri-soru"); tap_el('[data-cikis="kal"]'); time.sleep(.4); ok("Kal → oyun açık", ev(ACIK) and ek() in ("pause", "race"), ek())
            ek() == "pause" and bas("resume"); olur("race"); ok("yarışta dikey → çevirme", dondur(H, W)); bas("exit"); ok("çıkış sorar (dikey)", olur("confirm") and ev(ACIK), ek()); bas("no"); dondur(W, H)
            ev("window.iz=1; window.kal=null; addEventListener('pageshow',e=>window.kal=e.persisted); document.fullscreenElement&&document.exitFullscreen().catch(()=>{})"); time.sleep(.4)
            ev("location.href='/gizlilik/'"); bekle(lambda: ev("location.pathname==='/gizlilik/'&&document.readyState==='complete'"), 20); h = call("Page.getNavigationHistory"); call("Page.navigateToHistoryEntry", entryId=h["entries"][h["currentIndex"] - 1]["id"]); time.sleep(2)
            kal = ev("[window.iz===1,window.kal,!!document.querySelector('#frame iframe')]"); print("      geri dönüş [iz, önbellek, oyun açık]", kal)
            if not (kal and kal[2]): ac(); oyna()
            ok("başka sayfadan gerçek geri: oyunun çıkışı var, site düğmesi yok", isinstance(g(KUTU("exit")), list) and not ev(TABS), kal); bas("exit"); olur("confirm", 1.5) and bas("yes"); ok("çıkış → oyun kapandı, sayfa normal", KAPALI()); ok("adres aynı", ev("location.pathname") == SAYFA)
        else:
            if MOD == "fs":
                bas("exit"); ok("tam ekran çıkışı yalnız tam ekrandan çıkar", bekle(lambda: ev("!" + FS)) and ev(ACIK), [ev(FS), ev(ACIK)]); time.sleep(.5); ok("sayfada çıkış düğmesi kalkar", g(KUTU("exit")) is None and not ev(TABS))
                YER = "(()=>{const r=document.querySelector('#frame iframe').getBoundingClientRect(); return [innerWidth,innerHeight,Math.round(scrollY),...[r.x,r.y,r.width,r.height].map(Math.round)]})()"; print("      çıkıştan sonra [pencere, kayma, çerçeve]", ev(YER), "geri düğmesi", g(KUTU("back")), flush=True); shot("cikis-sonrasi"); ev("document.getElementById('frame').scrollIntoView({block:'center'})"); time.sleep(.3); print("      ortalanınca", ev(YER))
            bas("back"); bas("resume"); ok("sürer", olur("race"), ek())
        k = ev("Object.keys(localStorage).filter(k=>!/^zp[._]/.test(k)).join()"); ok("kayıt: yalnız motorcycle.v1", k in ("motorcycle.v1", ""), k)
    ok("oyunun Fullscreen / history çağrısı 0", not (ev("window.fsSay?.oyun||0") or ev("window.hsSay||0")), ev("[window.fsSay,window.hsSay]"))
    ok("CSP ihlali 0", not ev("window.cspSay") and not [l for l in log if "Content Security Policy" in l], [ev("window.cspSay"), log[:3]])
    ok("oyunun dış isteği 0", not dis.get("oyun"), dis.get("oyun")); print("      sayfanın dış istekleri", sorted(dis.get("sayfa", [])))
    ok("konsol / JS hatası 0", not log, log[:5])
except Dustu as e:
    L = ev("fsL"); print("TAM EKRAN DÜŞTÜ", e, "olaylar", L, flush=True); cagri = any(str(x[1]).startswith("ÇAĞRI") for x in L or []); ok(f"tam ekran sürüyor ({e})", False if cagri else None, ["sayfa kapattı" if cagri else "kapatma çağrısı yok: tarayıcı düşürdü", L])
except Exception as e:
    ok("betik durdu", None, repr(e)[:300])
finally:
    try: os.killpg(pr.pid, 9); pr.wait(10)
    except Exception: pass
    time.sleep(.4); shutil.rmtree(prof, ignore_errors=True)
SON = f"{AD}-{DIL}{'-' + BOLUM if BOLUM else ''}"
json.dump({"gorunum": AD, "dil": DIL, "bolum": BOLUM, "adres": A, "ekran": olculen, "sonuc": son, "sure": round(time.time() - t0)}, open(f"{K}/olc-{SON}.json", "w"), ensure_ascii=False, indent=0)
json.dump(snap, open(f"{K}/probe-{SON}.json", "w"), ensure_ascii=False)
ev_fs = [x for x in son if "tam ekran sürüyor" in x[0]]
print("SONUÇ", SON, "[TAM EKRAN DÜŞTÜ, geçersiz]" if ev_fs else "", sum(x[1] is True for x in son), "/", len(son), f"{time.time() - t0:.0f} sn"); sys.exit(any(x[1] is not True for x in son))
