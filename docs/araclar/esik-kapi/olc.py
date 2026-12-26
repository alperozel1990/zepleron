"""Eşik web kapısı: DENEME ADRESİNDE, sitenin gerçek sayfasında, bir görünüm = bir Chromium (~1 dk).
kullanım: [BOLUM=sahne] python3 olc.py <görünüm> <tr|en> [kanıt klasörü] 
BOLUM boş = yerleşim + davranış, 3B çizim boş (hızlı; WebGL çizim çağrıları çerçevede atlanır); BOLUM=sahne = gerçek 3B çizimle oyun içi. FONT=yok = yazı tipi inmeden.
     ADRES=https://... (varsayılan pr-stage)
Oyuna dokunan tek şey gerçek dokunuş / fare / tuş girdisidir; ölçüm işlevi Random2'nin olc.mjs'indeki `olc`tur."""
import base64, json, os, re, shutil, signal, socket, subprocess, sys, tempfile, time, urllib.request
import websocket
YOK = os.environ.get("FONT") == "yok"   # woff2 istekleri engellenir: yazı tipi hiç inmemiş gibi
SAHNE = os.environ.get("BOLUM") == "sahne"
A = os.environ.get("ADRES", "https://pr-stage.158-180-58-125.sslip.io"); AD, DIL = sys.argv[1:3]
K = sys.argv[3] if len(sys.argv) > 3 else "/storage/emulated/0/Download/esik-yayin/358ecc3"; os.makedirs(K, exist_ok=True)
#            W     H    dokunma mod   ipad
V = {"sahne-1366x768": (1366, 768, 0, "page", 0), "sahne-1366x657": (1366, 657, 0, "page", 0), "sahne-1280x633": (1280, 633, 0, "page", 0),
     "buyuk-1366x768": (1366, 768, 0, "bp", 0), "tamekran-1366x768": (1366, 768, 0, "fs", 0), "tamekran-1920x1080": (1920, 1080, 0, "fs", 0),
     "dik-360x800": (360, 800, 1, "phone", 0), "dik-412x915": (412, 915, 1, "phone", 0), "tel-915x412": (915, 412, 1, "phone", 0),
     "tel-844x390": (844, 390, 1, "phone", 1), "tel-844x340": (844, 340, 1, "phone", 1), "tel-667x320": (667, 320, 1, "phone", 1),
     "tablet-dik-820x1180": (820, 1180, 1, "phone", 1), "tablet-1180x820": (1180, 820, 1, "phone", 1)}
W, H, TEL, MOD, IP = V[AD]; DIK = H > W
SAYFA = "/oyun/esik/" if DIL == "tr" else "/en/game/esik/"
OLC = re.search(r"^const olc = (.*?^\});?$", open(os.path.expanduser("~/projects/random2/docs/kanit/web/olc.mjs"), encoding="utf-8").read(), re.S | re.M).group(1)
MAC = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Safari/605.1.15"
with socket.socket() as s: s.bind(("127.0.0.1", 0)); C = s.getsockname()[1]
for q in (signal.SIGTERM, signal.SIGHUP): signal.signal(q, lambda *a: sys.exit(143))
prof = tempfile.mkdtemp(prefix="esik-p-")
pr = subprocess.Popen(["chromium-browser", "--headless=new", "--no-sandbox", "--use-gl=angle", "--use-angle=gl-egl", "--ignore-gpu-blocklist", f"--remote-debugging-port={C}",
    "--remote-allow-origins=*", "--no-first-run", "--mute-audio", "--user-data-dir=" + prof, f"--window-size={W},{H}"]
    + ([] if TEL else ["--blink-settings=primaryPointerType=4,availablePointerTypes=4,primaryHoverType=2,availableHoverTypes=2"]) + ["about:blank"], stdout=-3, stderr=-3, start_new_session=True)
log, dis, ctx, son, snap, n, t0 = [], {}, {}, [], [], [0], time.time()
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
    elif m == "Network.requestWillBeSent":
        u = p["request"]["url"]
        if not u.startswith((A, "data:", "blob:", "about:")): dis.setdefault("oyun" if "/esik/play/" in p.get("documentURL", "") else "sayfa", set()).add(u[:110])
def call(m, **a):
    n[0] += 1; me = n[0]; ws.send(json.dumps({"id": me, "method": m, "params": a}))
    while True:
        x = json.loads(ws.recv())
        if x.get("id") == me: return x.get("result", {"_hata": x.get("error")})
        olay(x)
def ev(e, f=False, jest=False):
    a = {}
    if f:
        t = [c["frame"]["id"] for c in call("Page.getFrameTree")["frameTree"].get("childFrames", []) if "/esik/play" in c["frame"]["url"]]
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
KUTU = lambda i: f"(()=>{{const e=[...document.querySelectorAll('[data-id=\"{i}\"]')].find(e=>e.getBoundingClientRect().width&&!e.disabled); if(!e) return null; const r=e.getBoundingClientRect(); return [r.x,r.y,r.width,r.height]}})()"
def bas(i):
    time.sleep(.35); r = g(KUTU(i))
    if not isinstance(r, list): return False
    f = ev("(r=>[r.x,r.y])(document.querySelector('#frame iframe').getBoundingClientRect())"); tap(f[0] + r[0] + r[2] / 2, f[1] + r[1] + r[3] / 2); time.sleep(.35); return True
def tus(c, kod, t=.08):
    call("Input.dispatchKeyEvent", type="keyDown", code=c, key=kod); time.sleep(t); call("Input.dispatchKeyEvent", type="keyUp", code=c, key=kod)
def shot(a):
    p = f"{K}/{AD}-{DIL}-{'sahne-' if SAHNE else ''}{'fontsuz-' if YOK else ''}{a}.jpg"; open(p, "wb").write(base64.b64decode(call("Page.captureScreenshot", format="jpeg", quality=82)["data"])); return p
EKRAN = "document.getElementById('ui')?.dataset.screen"; ek = lambda: g(EKRAN); olur = lambda s, sn=8: bekle(lambda: ek() == s, sn)
TABS = "(t=>!!t&&getComputedStyle(t).display!=='none')(document.querySelector('.stage__tabs'))"
ACIK, FULL, FS = "!!document.querySelector('#frame iframe')", "document.body.classList.contains('is-full')", "!!document.fullscreenElement"
CIKIS = MOD in ("phone", "fs")
def olc(ekran, durum=None):
    time.sleep(.3); r = g(f"({OLC})({json.dumps({'ekran': ekran, 'cikisOlmali': CIKIS})})")
    if not isinstance(r, dict): ok(ekran + ": ölçüm", False, r); return
    s = r["snap"]; s["screen"] = f"{AD}-{DIL}-{ekran}"; snap.append(s)
    ok(f"{ekran}: yazı ≥12, taşma/kaydırma/örtülme yok, hedef boyu", not r["kotu"] and r["ekran"] == (durum or ekran), [r["ekran"], r["kotu"][:8]])
    ok(f"{ekran}: site ×/ev " + ("yok, oyunun çıkışı var ≥48" if CIKIS else "yok, çıkış düğmesi yok"), not ev(TABS) and (bool(r["cikis"]) == CIKIS) and (not CIKIS or min(r["cikis"][2:]) >= 48), [ev(TABS), r["cikis"]])
    print("     ", ekran, "yazı", r["yazi"], "hedef", r["hedef"], "çıkış", r["cikis"], "çerçeve", s["viewport"], flush=True); (SAHNE or ekran not in ("play", "pause", "confirm")) and shot(ekran)
def ac():
    call("Page.navigate", url=A + SAYFA); bekle(lambda: ev("document.readyState==='complete'&&!!document.querySelector('[data-play]')"), 30); time.sleep(.5)
def oyna():
    tap_el("[data-play]"); r = bekle(lambda: ek() in ("title", "rotate"), 40)
    if MOD == "fs": tap_el("#fs"); bekle(lambda: ev(FS))
    if MOD == "bp": tap_el(".bp-btn")
    if not ev(FS) and MOD != "phone": ev("document.getElementById('frame').scrollIntoView({block:'center'})") if MOD == "page" else ev("scrollTo(0,0)")
    if YOK: time.sleep(2); ok("yazı tipi gerçekten inmedi", g("![...document.fonts].some(f=>/^Barlow( Condensed)?$/.test(f.family.replace(/[\"']/g,''))&&f.status==='loaded')"), g("[...document.fonts].map(f=>f.family+' '+f.status)")); print("     ", g("[...document.fonts].map(f=>f.family+' '+f.status)")); return r
    t = time.time(); y = bekle(lambda: g("document.fonts.status==='loaded'&&[...document.fonts].filter(f=>f.status==='loaded').length>=2"), 15); print(f"      yazı tipleri hazır: {y}, menüden {time.time() - t:.1f} sn sonra", g("[...document.fonts].map(f=>f.family+' '+f.weight+' '+f.status)"), flush=True)
    time.sleep(1); return r
def orta(): r = ev("(r=>[r.x+r.width/2,r.y+r.height/2])(document.querySelector('#frame iframe').getBoundingClientRect())"); tap(*r)
HUD = "(document.querySelector('.hud')?.innerText||'').replace(/\\s+/g,' ').slice(0,200)"
try:
    for _ in range(150):
        try: pg = next(t for t in json.load(urllib.request.urlopen(f"http://127.0.0.1:{C}/json", timeout=1)) if t["type"] == "page"); break
        except Exception: time.sleep(.2)
    ws = websocket.create_connection(pg["webSocketDebuggerUrl"], timeout=60, suppress_origin=True)
    for x in ("Page", "Runtime", "Log", "Network"): call(x + ".enable")
    call("Page.addScriptToEvaluateOnNewDocument", source="""for(const [o,k] of [[Element.prototype,'requestFullscreen'],[Element.prototype,'webkitRequestFullscreen']]){const f=o[k]; if(f) o[k]=function(...a){const c=top.fsSay||={site:0,oyun:0}; c[window===top?'site':'oyun']++; return f.apply(this,a)}}
      if(window!==top) for(const k of ['pushState','replaceState']){const f=history[k]; History.prototype[k]=function(...a){top.hsSay=(top.hsSay||0)+1; return f.apply(this,a)}}
      else if(screen.orientation?.lock){const f=screen.orientation.lock; ScreenOrientation.prototype.lock=function(y){(window.yonSay||=[]).push(y); return f.call(this,y)}}
      addEventListener('securitypolicyviolation',e=>{(top.cspSay||=[]).push(e.violatedDirective+' '+e.blockedURI)})""")
    if not SAHNE: call("Page.addScriptToEvaluateOnNewDocument", source="if(window!==top){const G=WebGL2RenderingContext.prototype; for(const k of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced']) G[k]=function(){}}")
    if YOK: call("Network.setBlockedURLs", urls=["*.woff2"])
    if IP: call("Emulation.setUserAgentOverride", userAgent=MAC, platform="MacIntel")
    boy = lambda w, h: call("Emulation.setDeviceMetricsOverride", width=w, height=h, deviceScaleFactor=1, mobile=bool(TEL), screenOrientation={"type": "portraitPrimary" if h > w else "landscapePrimary", "angle": 0 if h > w else 90})
    boy(W, H); call("Emulation.setTouchEmulationEnabled", enabled=bool(TEL), maxTouchPoints=5)
    ac(); ok("sayfa: başlık, yana taşma yok", ("Eşik" if DIL == "tr" else "Threshold") in ev("document.title") and ev("document.documentElement.scrollWidth<=innerWidth"), ev("[document.title,document.documentElement.scrollWidth]")); shot("sayfa")
    ok("Oyna → oyun açıldı", oyna(), ek())
    if TEL: ok("telefon kabuğu açık", ev(FULL)); ok("tam ekran API " + ("0 (iPhone/iPad)" if IP else "kabukta"), (ev("window.fsSay") is None and not ev(FS)) if IP else bekle(lambda: ev(FS), 5), [ev("window.fsSay"), ev(FS), ev("document.visibilityState")])
    if TEL and not IP: ok("site yatay kilit istedi", ev("(window.yonSay||[]).includes('landscape')"), ev("window.yonSay"))
    if DIK:
        olc("rotate"); m = g("document.getElementById('ui').innerText.replace(/\\s+/g,' ').trim()"); ok("çevirme metni", ("Ekranı yan çevir" if DIL == "tr" else "Rotate your screen") in m, m); print("     ", m); boy(H, W); ok("yan çevirince menü", olur("title")); shot("cevrildi"); bas("play"); ok("oyun başladı", olur("play", 40)); boy(W, H); ok("oyunda dikey → çevirme ekranı", olur("rotate")); olc("rotate-oyunda", "rotate")
        bas("exit"); ok("çevirmede çıkış sorar", olur("confirm"), ek()); shot("cevir-soru"); bas("yes"); ok("onay → oyun kapandı, sayfa normal", bekle(lambda: ev(f"!{ACIK}&&!{FULL}&&!{FS}"), 6))
    else:
        olc("title")
        if not SAHNE:
            bas("levels"); olc("levels"); kil = g("[...document.querySelectorAll('.card')].map(e=>e.disabled)"); ok("yeni kayıtta yalnız 1. seviye açık", kil == [False] + [True] * 9, kil); bas("back"); bas("settings"); olc("settings"); bas("back")
        bas("play"); ok("s01 açıldı", olur("play", 40), ek()); time.sleep(1); orta(); time.sleep(2.5 if SAHNE else .6); olc("play"); a = shot("oyun-once") if SAHNE else ""
        if not SAHNE: pass
        elif TEL:   # sol yarı sürükle = yürü, A düğmesi = eşik
            x, y = W * .2, H * .6; call("Input.dispatchTouchEvent", type="touchStart", touchPoints=[{"x": x, "y": y}])
            for i in (2, 6, 10): call("Input.dispatchTouchEvent", type="touchMove", touchPoints=[{"x": x, "y": y - 6 * i}])
            time.sleep(1.5); call("Input.dispatchTouchEvent", type="touchEnd", touchPoints=[])
            r = g("(r=>[r.x+r.width/2,r.y+r.height/2])(document.querySelector('.touch .fireA').getBoundingClientRect())"); isinstance(r, list) and tap(*r)
        else:
            fps = g("new Promise(r=>{let n=0,t=performance.now(),f=()=>{n++; const d=performance.now()-t; d<1500?requestAnimationFrame(f):r([Math.round(n/d*1e4)/10,!!document.pointerLockElement,document.hasFocus()])}; f()})"); print("      [kare/sn, imleç kilidi, odak]", fps)
            call("Input.dispatchKeyEvent", type="keyDown", code="KeyW", key="w", windowsVirtualKeyCode=87); t = time.time(); g("new Promise(r=>{let n=0; const f=()=>++n<12?requestAnimationFrame(f):r(n); requestAnimationFrame(f); setTimeout(()=>r(n),40000)})"); print(f"      W 12 kare boyunca basılı ({time.time() - t:.0f} sn):", g(HUD)); call("Input.dispatchKeyEvent", type="keyUp", code="KeyW", key="w", windowsVirtualKeyCode=87); orta()
        if SAHNE:
            time.sleep(.8); b = shot("oyun-sonra")
            from PIL import Image, ImageChops, ImageStat
            d = sum(ImageStat.Stat(ImageChops.difference(Image.open(a).convert("RGB"), Image.open(b).convert("RGB"))).mean) / 3
            ok("s01 oynanıyor: yürüyünce ve ateşleyince görüntü değişti", d > 1.5 and ek() == "play", [round(d, 2), ek(), g(HUD)])
        if TEL: bas("pause")
        else: tus("KeyP", "p")
        ok("duraklat", olur("pause"), ek()); olc("pause"); bas("resume"); ok("sürer", olur("play"), ek())
        if SAHNE: pass
        elif TEL:
            ev("history.back()"); ok("Android Geri → site sorusu, oyun durdu", bekle(lambda: ev("document.getElementById('cikis').open")) and olur("pause"), ek()); shot("geri-soru")
            tap_el('[data-cikis="kal"]'); ok("Kal → oyun sürer", olur("play") and ev(ACIK), ek())
            bas("exit"); ok("oyunun çıkışı oyun içinde sorar", olur("confirm") and ev(ACIK), ek()); olc("confirm"); bas("cancel"); ok("Vazgeç → oyun açık", ev(ACIK) and ek() in ("pause", "play"), ek())
            ev("window.iz=1; window.kal=null; addEventListener('pageshow',e=>window.kal=e.persisted); document.fullscreenElement&&document.exitFullscreen().catch(()=>{})"); time.sleep(.5)
            ev("location.href='/gizlilik/'"); bekle(lambda: ev("location.pathname==='/gizlilik/'&&document.readyState==='complete'"), 20); h = call("Page.getNavigationHistory"); call("Page.navigateToHistoryEntry", entryId=h["entries"][h["currentIndex"] - 1]["id"]); time.sleep(2)
            kal = ev("[window.iz===1,window.kal,!!document.querySelector('#frame iframe')]"); print("      geri dönüş [iz, önbellek, oyun açık]", kal)
            if not (kal and kal[2]): ac(); oyna()
            ok("başka sayfadan gerçek geri: oyunun çıkışı var, site düğmesi yok", isinstance(g(KUTU("exit")), list) and not ev(TABS), kal)
            bas("exit"); olur("confirm", 1.5) and bas("yes"); ok("çıkış → oyun kapandı, sayfa normal", bekle(lambda: ev(f"!{ACIK}&&!{FULL}&&!{FS}"), 6)); ok("adres aynı", ev("location.pathname") == SAYFA)
        elif MOD == "fs":   # oyun sürerken imleç kilitli: düğmeye ancak duraklatınca tıklanır
            tus("KeyP", "p"); olur("pause"); bas("exit"); ok("tam ekran çıkışı yalnız tam ekrandan çıkar", bekle(lambda: ev("!" + FS)) and ev(ACIK), [ev(FS), ev(ACIK)]); time.sleep(.6); ok("sayfada çıkış düğmesi kalkar", g(KUTU("exit")) is None and not ev(TABS))
        ok("kayıt: yalnız esik.v1", ev("Object.keys(localStorage).filter(k=>!/^zp[._]/.test(k)).join()") in ("esik.v1", ""), ev("Object.keys(localStorage)"))
    ok("oyunun Fullscreen / history çağrısı 0", not (ev("window.fsSay?.oyun||0") or ev("window.hsSay||0")), ev("[window.fsSay,window.hsSay]"))
    ok("CSP ihlali 0", not ev("window.cspSay") and not [l for l in log if "Content Security Policy" in l], [ev("window.cspSay"), log[:3]])
    ok("oyunun dış isteği 0", not dis.get("oyun"), dis.get("oyun")); print("      sayfanın dış istekleri", sorted(dis.get("sayfa", [])))
    if YOK: log[:] = [l for l in log if ".woff2" not in l]
    ok("konsol / JS hatası 0", not log, log[:5])
except Exception as e:
    ok("betik durdu", None, repr(e)[:300])
finally:
    try: os.killpg(pr.pid, 15); pr.wait(10)
    except Exception: pass
    time.sleep(.4); shutil.rmtree(prof, ignore_errors=True)
json.dump({"gorunum": AD, "dil": DIL, "adres": A, "sonuc": son, "sure": round(time.time() - t0)}, open(f"{K}/olc-{AD}-{DIL}{'-sahne' if SAHNE else ''}{'-fontsuz' if YOK else ''}.json", "w"), ensure_ascii=False, indent=0)
json.dump(snap, open(f"{K}/probe-{AD}-{DIL}{'-sahne' if SAHNE else ''}{'-fontsuz' if YOK else ''}.json", "w"), ensure_ascii=False)
print("SONUÇ", AD, DIL, sum(x[1] is True for x in son), "/", len(son), f"{time.time() - t0:.0f} sn"); sys.exit(any(x[1] is not True for x in son))
