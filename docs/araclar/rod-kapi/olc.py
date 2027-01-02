"""Ride or Die web kapısı: DENEME ADRESİNDE, sitenin gerçek sayfasında; bir görünüm = bir Chromium. Temel: motorcycle-kapi/olc.py + rod portal_proof.py.
kullanım: [BOLUM=sonuc|ilk] flock ~/.cache/moto-agir.lock python3 olc.py <görünüm> <tr|en> [kanıt klasörü]
Oyun canvas'a çizer: ölçü oyunun kendi sondasından (__rod.probe, dp) CSS px'e çevrilir. Canlı oyun sunucuları ÇÖZÜMLENMEZ (host-resolver-rules):
çevrimiçi oyun burada ölçülmez. sonuc = ?lab_end=3 (paketin kendi test parametresi) ile çevrimdışı maç biter. ilk = temiz tarayıcı, izin sorusu açık."""
import base64, json, os, re, shutil, signal, socket, subprocess, sys, tempfile, time, urllib.request
import websocket
BOLUM = os.environ.get("BOLUM", ""); A = os.environ.get("ADRES", "https://pr-stage.158-180-58-125.sslip.io"); AD, DIL = sys.argv[1:3]
K = sys.argv[3] if len(sys.argv) > 3 else "/storage/emulated/0/Download/rod-yayin/334e74cc"; os.makedirs(K, exist_ok=True)
V = {"sahne-1366x768": (1366, 768, 0, "page", 0), "sahne-1366x657": (1366, 657, 0, "page", 0), "sahne-1280x633": (1280, 633, 0, "page", 0),
     "buyuk-1366x768": (1366, 768, 0, "bp", 0), "tamekran-1366x768": (1366, 768, 0, "fs", 0), "tamekran-1920x1080": (1920, 1080, 0, "fs", 0),
     "dik-360x800": (360, 800, 1, "phone", 0), "dik-412x915": (412, 915, 1, "phone", 0), "tel-915x412": (915, 412, 1, "phone", 0),
     "tel-844x390": (844, 390, 1, "phone", 1), "tel-844x340": (844, 340, 1, "phone", 1), "tel-667x320": (667, 320, 1, "phone", 1), "tel-740x360": (740, 360, 1, "phone", 0), "tel-740x280": (740, 280, 1, "phone", 0),
     "tablet-dik-820x1180": (820, 1180, 1, "phone", 1), "tablet-1180x820": (1180, 820, 1, "phone", 1)}
W, H, TEL, MOD, IP = V[AD]; DIK = H > W; SAYFA = "/oyun/rideordie/" if DIL == "tr" else "/en/game/rideordie/"
MAC = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Safari/605.1.15"
for q in (signal.SIGTERM, signal.SIGHUP): signal.signal(q, lambda *a: sys.exit(143))
with socket.socket() as s: s.bind(("127.0.0.1", 0)); C = s.getsockname()[1]
prof = tempfile.mkdtemp(prefix="rod-k-")
pr = subprocess.Popen(["chromium-browser", "--headless=new", "--no-sandbox", "--use-gl=angle", "--use-angle=vulkan", "--enable-features=Vulkan,VulkanFromANGLE,DefaultANGLEVulkan", "--ignore-gpu-blocklist", "--disable-gpu-compositing",
    *([] if os.environ.get("CANLI") else ["--host-resolver-rules=MAP rod.zepleron.com ~NOTFOUND, MAP 164-90-213-64.sslip.io ~NOTFOUND"]), f"--remote-debugging-port={C}", "--remote-allow-origins=*", "--no-first-run", "--mute-audio", "--user-data-dir=" + prof, f"--window-size={W},{H}"]
    + ([] if TEL else ["--blink-settings=primaryPointerType=4,availablePointerTypes=4,primaryHoverType=2,availableHoverTypes=2"]) + ["about:blank"], stdout=-3, stderr=-3, start_new_session=True,
    env=dict(os.environ, VK_ICD_FILENAMES=os.environ["PREFIX"] + "/share/vulkan/icd.d/lvp_icd.aarch64.json"))
son, olculen, snap, log, dis, n, t0 = [], {}, {}, [], {}, [0], time.time(); engellenen, istek, kotuYanit = [], [], []
def ok(a, k, ek=""):
    son.append([a, None if k is None else bool(k), str(ek)[:500]]); print("UNKNOWN" if k is None else "ok  " if k else "FAIL", a, "" if k else ek, flush=True)
def olay(x):
    m, p = x.get("method", ""), x.get("params", {})
    if m == "Runtime.exceptionThrown": log.append("EXC " + (p["exceptionDetails"].get("exception", {}).get("description") or p["exceptionDetails"].get("text", ""))[:300])
    elif m == "Runtime.consoleAPICalled" and p["type"] == "error": log.append("KONSOL " + " ".join(str(v.get("value", v.get("description", ""))) for v in p["args"])[:6000])
    elif m == "Log.entryAdded" and p["entry"]["level"] == "error": log.append("LOG " + p["entry"].get("text", "")[:200] + " " + p["entry"].get("url", "")[-90:])
    elif m == "Fetch.requestPaused":
        u = p["request"]["url"]; n[0] += 1
        if BOLUM.startswith("engel"): engellenen.append(u[-60:]); ws.send(json.dumps({"id": n[0], "method": "Fetch.failRequest", "params": {"requestId": p["requestId"], "errorReason": "ConnectionFailed"}})); return
        if BOLUM == "bozuk": engellenen.append(u[-60:]); ws.send(json.dumps({"id": n[0], "method": "Fetch.fulfillRequest", "params": {"requestId": p["requestId"], "responseCode": 200, "responseHeaders": [{"name": "content-type", "value": "text/javascript"}], "body": base64.b64encode(b"let = (;").decode()}})); return
        ws.send(json.dumps({"id": n[0], "method": "Fetch.continueRequest", "params": {"requestId": p["requestId"]}} if "lab_end" in u else
            {"id": n[0], "method": "Fetch.fulfillRequest", "params": {"requestId": p["requestId"], "responseCode": 302, "responseHeaders": [{"name": "location", "value": u + ("&" if "?" in u else "?") + "lab_end=3"}]}}))
    elif m in ("Network.requestWillBeSent", "Network.webSocketCreated"):
        u = p["url"] if m.endswith("Created") else p["request"]["url"]
        if "/rideordie/play/" in u: istek.append(u.split("/rideordie/play/")[1][:60])
        if not u.startswith((A, "data:", "blob:", "about:")): dis[u[:100]] = dis.get(u[:100], 0) + 1
        if "/u/" in u and m.endswith("Created"):
            print("      WS", time.strftime("%H:%M:%S"), u, flush=True)
            if "/u/7777" in u: print("FAIL YANLIŞ SUNUCU: yeni sürüm /u/7777'ye gitti, DURDURULDU", flush=True); sys.exit(9)
            if BOLUM != "tani" and "/u/777" in u and dis.get(u[:100], 0) > 15: print("FAIL 15'ten çok yeniden bağlanma, DURDURULDU", flush=True); sys.exit(8)
    elif m == "Network.responseReceived" and p["response"]["status"] >= 400: kotuYanit.append([p["response"]["status"], p["response"]["url"][-80:]])
def call(m, **a):
    n[0] += 1; me = n[0]; ws.send(json.dumps({"id": me, "method": m, "params": a}))
    while True:
        x = json.loads(ws.recv())
        if x.get("id") == me: return x.get("result", {"_hata": x.get("error")})
        olay(x)
def ev(e):
    r = call("Runtime.evaluate", expression=e, returnByValue=True, awaitPromise=True)
    return "HATA " + str(r["exceptionDetails"].get("exception", {}).get("description"))[:200] if "exceptionDetails" in r else r.get("result", {}).get("value")
G = "document.querySelector('#frame iframe')?.contentWindow"
g = lambda e: ev(f"(w=>{{if(!w||!w.document.body) return null; const document=w.document; return {e}}})({G})")
def bekle(fn, sn=12):
    t = time.time() + sn
    while time.time() < t:
        r = fn()
        if r and not str(r).startswith("HATA"): return True
        time.sleep(.2)
    return False
def tap(x, y):
    if TEL: call("Input.dispatchTouchEvent", type="touchStart", touchPoints=[{"x": x, "y": y}]); time.sleep(.12); call("Input.dispatchTouchEvent", type="touchEnd", touchPoints=[])
    else:
        call("Input.dispatchMouseEvent", type="mouseMoved", x=x, y=y); time.sleep(.08)
        for t in ("mousePressed", "mouseReleased"): call("Input.dispatchMouseEvent", type=t, x=x, y=y, button="left", clickCount=1); time.sleep(.08)
def tap_el(s, ic=False):
    r = ev(f"(()=>{{const f=document.querySelector('#frame iframe'), d={'f.contentDocument' if ic else 'document'}, e=d.querySelector({json.dumps(s)}); if(!e) return null; if({'false' if ic else 'true'}&&!document.body.classList.contains('is-full')&&!document.fullscreenElement) e.scrollIntoView({{block:'center'}}); const r=e.getBoundingClientRect(), o={'f.getBoundingClientRect()' if ic else '{x:0,y:0}'}; return [o.x+r.x+r.width/2,o.y+r.y+r.height/2]}})()")
    if isinstance(r, list): tap(*r)
    return isinstance(r, list)
def shot(a): open(f"{K}/{AD}-{DIL}-{BOLUM + '-' if BOLUM else ''}{a}.jpg", "wb").write(base64.b64decode(call("Page.captureScreenshot", format="jpeg", quality=82)["data"]))
ek = lambda: g("document.body.dataset.screen"); olur = lambda s, sn=15: bekle(lambda: ek() in s.split("|"), sn)
def probe():
    p = g("({p:w.__rod&&w.__rod.probe(),d:Number(document.body.dataset.dpr)||1,w:w.innerWidth,h:w.innerHeight})")
    if not isinstance(p, dict) or not p["p"]: return None
    q = p["p"]; k = q["scale"] / p["d"]; r = {"ham": q, "k": k, "w": p["w"], "h": p["h"]}
    r["t"] = [{"id": t["id"], "x": t["x"] * k, "y": t["y"] * k, "w": t["w"] * k, "h": t["h"] * k} for t in q["targets"]]
    r["s"] = [{"s": t["s"], "x": t["x"] * k, "y": t["y"] * k, "w": t["w"] * k, "px": t["size"] * k} for t in q["texts"]]; return r
def hedef(i): p = probe(); return next((t for t in p["t"] if t["id"] == i), None) if p else None
def bas(i, sn=5):
    if not bekle(lambda: hedef(i), sn): return False
    t = hedef(i); f = ev("(r=>[r.x,r.y])(document.querySelector('#frame iframe').getBoundingClientRect())"); tap(f[0] + t["x"] + t["w"] / 2, f[1] + t["y"] + t["h"] / 2); time.sleep(.6); return True
TABS = "(t=>!!t&&getComputedStyle(t).display!=='none')(document.querySelector('.stage__tabs'))"
ACIK, FULL, FS = "!!document.querySelector('#frame iframe')", "document.body.classList.contains('is-full')", "!!document.fullscreenElement"
KAPALI = lambda: bekle(lambda: ev(f"!{ACIK}&&!{FULL}&&!{FS}"), 6)
class Dustu(Exception): pass
class Bitti(Exception): pass
def yazi_olc():
    m = g("(b=>{if(!b) return null; const r=b.getBoundingClientRect(), c=w.getComputedStyle(b), e=w.document.elementFromPoint(r.x+r.width/2,r.y+r.height/2); return {yazi:b.textContent,px:parseFloat(c.fontSize),renk:c.color,zemin:c.backgroundColor,kutu:[r.x,r.y,r.width,r.height].map(Math.round),icinde:r.x>=0&&r.y>=0&&r.right<=w.innerWidth&&r.bottom<=w.innerHeight,ust:getComputedStyle(b).pointerEvents}})(document.getElementById('load'))"); print("      yazı", m)
    ok("hata yazısı ekranda, ≥12 px", isinstance(m, dict) and m["icinde"] and m["px"] >= 12, m); p = probe() if g("!!w.__rod") else None
    if p and isinstance(m, dict):
        x, y, w_, h_ = m["kutu"]; print("      yazının altındaki hedefler", [t["id"] for t in p["t"] if not t["id"].endswith("backdrop") and min(x + w_, t["x"] + t["w"]) - max(x, t["x"]) > 1 and min(y + h_, t["y"] + t["h"]) - max(y, t["y"]) > 1], "metinler", [t["s"] for t in p["s"] if min(x + w_, t["x"] + t["w"]) - max(x, t["x"]) > 1 and min(y + h_, t["y"] + t["px"]) - max(y, t["y"]) > 1])
def sur(sn, yon="", geri=False):
    """sn saniye gaz (yon: ◀/▶). Telefonda dokunma, masaüstünde oklar."""
    if TEL:
        P = []
        for i, a in enumerate(["GERİ" if geri else "GAZ"] + ([yon] if yon else [])):
            t = hedef(a); t and P.append({"x": t["x"] + t["w"] / 2, "y": t["y"] + t["h"] / 2, "id": i})
        call("Input.dispatchTouchEvent", type="touchStart", touchPoints=P); time.sleep(sn); call("Input.dispatchTouchEvent", type="touchEnd", touchPoints=[])
    else:
        K_ = [("ArrowDown", 40) if geri else ("ArrowUp", 38)] + ([{"◀": ("ArrowLeft", 37), "▶": ("ArrowRight", 39)}[yon]] if yon else [])
        for c, v in K_: call("Input.dispatchKeyEvent", type="keyDown", code=c, key=c, windowsVirtualKeyCode=v)
        time.sleep(sn)
        for c, v in K_: call("Input.dispatchKeyEvent", type="keyUp", code=c, key=c, windowsVirtualKeyCode=v)
def harita(ad):
    bas("mode-0"); olur("solo")
    for _ in range(4):
        if ad in [x["s"] for x in (probe() or {"s": []})["s"]]: break
        bas("map-plus"); time.sleep(.3)
    ok(f"harita {ad} seçildi", ad in [x["s"] for x in probe()["s"]]); bas("start"); r = olur("playing", 100); time.sleep(4); return r
UY = re.compile(r"FIRTINA|KORUMA|DIŞARI|^\d+ m$")
def uyari(ad):
    p = probe(); S = [s for s in p["s"] if UY.search(s["s"])]; kes = lambda a, ah, b, bh: min(a["x"] + a["w"], b["x"] + b["w"]) - max(a["x"], b["x"]) > 1 and min(a["y"] + ah, b["y"] + bh) - max(a["y"], b["y"]) > 1
    kotu = [f"yazı {s['s'][:24]} {s['px']:.1f}px" for s in S if s["px"] < 11.95] + [f"{a['s'][:20]}×{b['s'][:20]}" for i, a in enumerate(S) for b in p["s"] if b is not a and (b not in S or S.index(b) > i) and kes(a, a["px"], b, b["px"])] + [f"{a['s'][:20]}×düğme {t['id']}" for a in S for t in p["t"] if kes(a, a["px"], t, t["h"])] + [f"taşan {a['s'][:20]}" for a in S if a["x"] < 0 or a["x"] + a["w"] > p["w"] or a["y"] < 0]
    print("      uyarı", ad, [p["w"], p["h"]], [[s["s"], round(s["x"]), round(s["y"]), round(s["w"]), round(s["px"], 1)] for s in S]); ok(f"fırtına uyarısı {ad}: ≥12 px, ayrı, düğmeye binmiyor", bool(S) and not kotu and not p["ham"]["kutular"], [kotu, p["ham"]["kutular"]]); shot(ad)
ANA = {"pause", "settings", "back", "start", "again", "result-menu", "resume", "pause-menu", "portal-exit", "exit-yes", "exit-no"}
def olc(ad, durum=None):
    if MOD == "fs" and not ev(FS): raise Dustu(ad)
    time.sleep(1); p = probe()
    if not p: ok(ad + ": ölçüm", False, "sonda yok"); return
    q = p["ham"]; w, h = p["w"], p["h"]; e = 1.0; kotu = []; uyari = []
    snap[ad] = dict(q, screen=f"{AD}-{DIL}-{ad}")
    for t in p["t"]:
        if t["id"].endswith("backdrop"): continue
        m = min(t["w"], t["h"]); esik = 48 if TEL else (44 if t["id"] in ANA else 24)
        if m < esik - .5: kotu.append(f"hedef {t['id']} {t['w']:.0f}x{t['h']:.0f}<{esik}")
        elif m < 32: uyari.append(f"{t['id']} {m:.0f}")
        if t["x"] < -e or t["y"] < -e or t["x"] + t["w"] > w + e or t["y"] + t["h"] > h + e: kotu.append(f"taşan hedef {t['id']}")
    for s in p["s"]:
        if s["px"] < 11.95: kotu.append(f"yazı '{s['s'][:20]}' {s['px']:.1f}px")
        if s["x"] < -e or s["y"] < -e or s["x"] + s["w"] > w + e or s["y"] + s["px"] > h + e: kotu.append(f"taşan yazı '{s['s'][:24]}'")
    if q["kutular"]: kotu.append(f"kesişen {json.dumps(q['kutular'], ensure_ascii=False)[:200]}")
    c0 = next((t for t in p["t"] if t["id"] == "portal-exit"), None)
    if c0:
        kes = lambda b, bh: min(c0["x"] + c0["w"], b["x"] + b["w"]) - max(c0["x"], b["x"]) > 1 and min(c0["y"] + c0["h"], b["y"] + bh) - max(c0["y"], b["y"]) > 1
        kotu += [f"ÇIKIŞ×{t['id']}" for t in p["t"] if t is not c0 and not t["id"].endswith("backdrop") and kes(t, t["h"])] + [f"ÇIKIŞ×yazı '{t['s'][:20]}'" for t in p["s"] if t["s"] not in ("ÇIKIŞ", "EXIT", "KÜÇÜLT", "SHRINK", "MINIMIZE") and kes(t, t["px"])]
    if g("document.documentElement.scrollHeight>w.innerHeight+1||document.documentElement.scrollWidth>w.innerWidth+1"): kotu.append("çerçeve kayıyor")
    c = next((t for t in p["t"] if t["id"] == "portal-exit"), None)
    olculen[ad] = {"cerceve": [w, h], "enKucukYazi": round(min([s["px"] for s in p["s"]] or [0]), 1), "enKucukHedef": round(min([min(t["w"], t["h"]) for t in p["t"]] or [0])), "cikis": c and [round(c[k]) for k in "xywh"], "uyari": uyari, "metin": [s["s"] for s in p["s"]][:60]}
    ok(f"{ad}: yazı ≥12, hedef boyu, taşma/kesişme/kaydırma yok", not kotu and (durum is None or ek() in durum.split("|")), [ek(), kotu[:10]])
    if ad == "cikis-soru": ok("cikis-soru: site ×/ev yok, pencerenin kendi ÇIK/DEVAM düğmeleri var (standart §3)", not ev(TABS) and bool(hedef("exit-yes")) and bool(hedef("exit-no")), [ev(TABS), [t["id"] for t in p["t"]]])
    else: ok(f"{ad}: site ×/ev yok, oyunun çıkışı " + ("var" if MOD in ("phone", "fs") else "yok (sayfa)"), not ev(TABS) and bool(c) == (MOD in ("phone", "fs")), [ev(TABS), c])
    print("     ", ad, olculen[ad]["cerceve"], "yazı", olculen[ad]["enKucukYazi"], "hedef", olculen[ad]["enKucukHedef"], "çıkış", olculen[ad]["cikis"], uyari, flush=True); shot(ad)
def ac(): call("Page.navigate", url=A + SAYFA); bekle(lambda: ev("document.readyState==='complete'&&!!document.querySelector('[data-play]')"), 30); time.sleep(.5)
def tamekran(): tap_el("#fs"); bekle(lambda: ev(FS)); time.sleep(.8)
def oyna():
    tap_el("[data-play]"); r = bekle(lambda: ek() == "home", 100)
    if MOD == "bp": tap_el(".bp-btn"); time.sleep(.6)
    elif MOD == "page": ev("document.getElementById('frame').scrollIntoView({block:'center'})")
    time.sleep(1); return r
boy = lambda w, h: call("Emulation.setDeviceMetricsOverride", width=w, height=h, deviceScaleFactor=1, mobile=bool(TEL), screenOrientation={"type": "portraitPrimary" if h > w else "landscapePrimary", "angle": 0 if h > w else 90})
CEVIR = "(b=>{if(!b) return false; const r=b.getBoundingClientRect(); return b.checkVisibility()&&r.width?[Math.round(r.width),Math.round(r.height),r.left>=0&&r.top>=0&&r.right<=w.innerWidth&&r.bottom<=w.innerHeight]:false})(document.getElementById('rotate-exit'))"
def cevir(ad):
    r = g(CEVIR); ok(f"{ad}: çevirme ekranı, kendi çıkışı ≥48 ve içeride; site ×/ev yok", isinstance(r, list) and min(r[:2]) >= 48 and r[2] and not ev(TABS), [r, ev(TABS)])
    m = g("[...document.querySelectorAll('body *')].filter(e=>e.checkVisibility({checkVisibilityCSS:true})&&[...e.childNodes].some(n=>n.nodeType===3&&n.data.trim())).map(e=>[e.innerText.trim().slice(0,60),parseFloat(w.getComputedStyle(e).fontSize)])"); print("     ", ad, r, m, flush=True)
    ok(f"{ad}: yazı ≥12", isinstance(m, list) and m and all(x[1] >= 12 for x in m), m); shot(ad)
SORU = "(b=>b&&b.checkVisibility()?[...b.querySelectorAll('button')].map(e=>{const r=e.getBoundingClientRect(); return [e.textContent.trim(),Math.round(r.width),Math.round(r.height)]}):null)(document.getElementById('rotate-ask'))"
def DUG(i): g(f"(e=>e&&e.setAttribute('data-olc','{i}'))(document.querySelectorAll('#rotate-ask button')[{i}])"); tap_el(f'#rotate-ask [data-olc="{i}"]', True); time.sleep(.6)
def mac(): bas("mode-0"); olur("solo"); bas("start"); r = olur("playing", 100); time.sleep(3); return r
try:
    for _ in range(150):
        try: pg = next(t for t in json.load(urllib.request.urlopen(f"http://127.0.0.1:{C}/json", timeout=1)) if t["type"] == "page"); break
        except Exception: time.sleep(.2)
    ws = websocket.create_connection(pg["webSocketDebuggerUrl"], timeout=90, suppress_origin=True)
    for x in ("Page", "Runtime", "Log", "Network"): call(x + ".enable")
    call("Page.addScriptToEvaluateOnNewDocument", source=("" if BOLUM == "ilk" else "try{localStorage.setItem('rod.report_consent','0')}catch(e){}") + ("try{if(!sessionStorage.kayitli){sessionStorage.kayitli=1;localStorage.setItem('rod.choices','map=6')}}catch(e){}" if BOLUM == "canli" else "") + """
      for(const k of ['requestFullscreen','webkitRequestFullscreen']){const f=Element.prototype[k]; if(f) Element.prototype[k]=function(...a){const c=top.fsSay||={site:0,oyun:0}; c[window===top?'site':'oyun']++; return f.apply(this,a)}}
      if(window!==top) for(const k of ['pushState','replaceState']){const f=History.prototype[k]; History.prototype[k]=function(...a){top.hsSay=(top.hsSay||0)+1; return f.apply(this,a)}}
      if(window!==top) setInterval(()=>{const t=document.getElementById('load')?.textContent||''; if(/açamıyor|inmedi/.test(t)){const o=localStorage.olcHata||''; if(!o.includes(t)) localStorage.olcHata=o+t+' | '}},100);
      addEventListener('securitypolicyviolation',e=>{(top.cspSay||=[]).push(e.violatedDirective+' '+e.blockedURI)}); if(window===top) addEventListener('message',e=>{if(e.data?.src==='zp-game')(window.msj||=[]).push(e.data.type)})""")
    if BOLUM in ("engel", "engelcekirdek", "engelui", "engelliste", "bozuk"): call("Fetch.enable", patterns=[{"urlPattern": {"engel": "*/assets/map-frozen.pack*", "engelcekirdek": "*/assets/core.pack*", "engelui": "*/assets/ui.pack*", "engelliste": "*/assets/packs.json*", "bozuk": "*/rideordie/play/main.js*"}[BOLUM]}])
    if BOLUM in ("engel", "engelcekirdek", "engelui", "engelliste", "bozuk", "yavas"): call("Network.setCacheDisabled", cacheDisabled=True)
    if BOLUM == "yavas": call("Network.emulateNetworkConditions", offline=False, latency=300, downloadThroughput=250000, uploadThroughput=100000)
    if BOLUM == "sonuc": call("Fetch.enable", patterns=[{"urlPattern": "*/rideordie/play/*", "resourceType": "Document"}])
    if IP: call("Emulation.setUserAgentOverride", userAgent=MAC, platform="MacIntel")
    if BOLUM == "tani": call("Page.addScriptToEvaluateOnNewDocument", source="""if(window!==top){const L=window.__L=[],T=()=>Math.round(performance.now()),W=window.WebSocket;let no=0;window.__gelen=0;
      window.WebSocket=class extends W{constructor(...a){super(...a);this.__n=++no;L.push([T(),'yeni',no,String(a[0]).slice(-7)]);this.addEventListener('open',()=>L.push([T(),'acildi',this.__n]));this.addEventListener('message',()=>{window.__gelen++});this.addEventListener('error',()=>L.push([T(),'hata',this.__n]));this.addEventListener('close',e=>L.push([T(),'kapandi',this.__n,e.code,e.reason,e.wasClean]))}
      close(...a){L.push([T(),'istemci-kapatti',this.__n]);return super.close(...a)}};
      let p=performance.now();window.__G=[];(function f(t){if(t-p>600)window.__G.push([Math.round(t),Math.round(t-p)]);window.__say=(window.__say||0)+1;p=t;requestAnimationFrame(f)})(p)}""")
    boy(W, H); call("Emulation.setTouchEmulationEnabled", enabled=bool(TEL), maxTouchPoints=5); ac()
    ok("sayfa: üç harita metni, yana taşma yok", ev("document.documentElement.scrollWidth<=innerWidth&&!/TAPINAK|TEMPLE|dört harita|four maps/i.test(document.body.innerText+document.head.innerHTML)&&/" + ("Üç harita" if DIL == "tr" else "three maps") + "/.test(document.body.textContent)")); BOLUM or shot("sayfa")
    if BOLUM in ("engelui", "engelliste"):  # `ready` gittikten sonra dosya hatası: oyuncu mahsur mu
        tap_el("[data-play]"); ok("yazı çıktı: inmedi", bekle(lambda: "inmedi" in str(g("document.getElementById('load')?.textContent")), 40)); time.sleep(3); p = probe(); print("      engellenen", engellenen, "mesajlar", ev("window.msj"), "ekran", ek(), "site düğmesi", ev(TABS), "hedefler", [t["id"] for t in (p or {"t": []})["t"]], "yazılar", [x["s"] for x in (p or {"s": []})["s"]][:12]); shot("yazi")
        c = hedef("portal-exit"); ok("çıkış yolu var (oyunun ÇIKIŞ'ı ya da site düğmesi)", bool(c) or ev(TABS), c)
        if c: bas("portal-exit"); hedef("exit-yes") and bas("exit-yes"); ok("oyunun ÇIKIŞ'ı → kapandı", KAPALI())
        if ev(ACIK): ev("history.back()"); ok("Android Geri → site sorusu", bekle(lambda: ev("!!document.getElementById('cikis')?.open"))); shot("geri"); tap_el('[data-cikis="cik"]') or tap_el('#cikis button:not([data-cikis="kal"])'); ok("Çık → kapandı", KAPALI())
        raise Bitti
    if BOLUM in ("engelcekirdek", "bozuk"):
        tap_el("[data-play]"); bek = "açamıyor" if BOLUM == "bozuk" else "inmedi"
        ok(f"yazı çıktı: {bek}", bekle(lambda: bek in str(g("document.getElementById('load')?.textContent")), 40), g("document.getElementById('load')?.textContent")); time.sleep(1); yazi_olc()
        ok("çıkış yolu: site düğmesi görünüyor", TEL == 0 or ev(TABS), ev(TABS)); shot("yazi")
        if TEL: print("      site düğmesi", ev("[...document.querySelectorAll('.stage__tabs button,.stage__tabs a')].filter(e=>e.checkVisibility()).map(e=>{const r=e.getBoundingClientRect();return [e.id,Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)]})")); tap_el("#close"); ok("site × → oyun kapandı", KAPALI())
        print("      engellenen", engellenen); raise Bitti
    ok("Oyna → oyun menüsü", oyna(), ek()); print("      açılış", round(time.time() - t0), "sn, mesajlar", ev("window.msj"), "girdi", g("document.body.dataset.input"), "portal", g("document.body.dataset.portal"), flush=True)
    if TEL: ok("telefon kabuğu; tam ekran API " + ("0 (iPad/iPhone)" if IP else "kabukta istendi"), ev(FULL) and ((ev("window.fsSay") is None) if IP else (ev("window.fsSay?.site") or 0) >= 1), [ev(FULL), ev("window.fsSay")])
    if BOLUM == "ilk":
        time.sleep(2); shot("menu")
        m = g("(()=>{const b=document.getElementById('rod-consent'); if(!b) return null; const R=e=>{const r=e.getBoundingClientRect(); return [r.x,r.y,r.width,r.height].map(Math.round)}, ic=r=>r[0]>=0&&r[1]>=0&&r[0]+r[2]<=w.innerWidth&&r[1]+r[3]<=w.innerHeight; const o={kart:R(b.querySelector('.card')),baslik:R(b.querySelector('h2')),dugme:[...b.querySelectorAll('button')].filter(e=>e.checkVisibility()).map(e=>[e.textContent,...R(e)]),yazi:Math.min(...[...b.querySelectorAll('h2,p,a,button')].map(e=>parseFloat(w.getComputedStyle(e).fontSize)))}; o.icinde=ic(o.kart)&&ic(o.baslik)&&o.dugme.every(d=>ic(d.slice(1))); return o})()")
        print("      kutu", m); ok("rapor izni kutusu: kart, başlık ve düğmeler ekranda, düğme ≥48, yazı ≥12", isinstance(m, dict) and m["icinde"] and len(m["dugme"]) >= 2 and all(min(d[3:]) >= (48 if TEL else 24) for d in m["dugme"]) and m["yazi"] >= 12, m)
        ok("izin kutusunda çıkış " + ("var" if TEL else "yok (sayfa)"), isinstance(m, dict) and bool([d for d in m["dugme"] if d[0] == "ÇIKIŞ"]) == bool(TEL), m); print("      izin sorusu:", g("document.body.innerText.replace(/\\s+/g,' ').slice(0,400)"))
    elif DIK:
        cevir("cevirme"); tap_el("#rotate-exit", True); ok("çevirmede çıkış → oyun kapandı", KAPALI(), [ev(ACIK), ev(FULL), ev(FS)])
        ok("yeniden açılır", oyna()); boy(H, W); time.sleep(1); ok("maç başladı", mac(), ek()); boy(W, H); time.sleep(1); cevir("cevirme-macta"); tap_el("#rotate-exit", True); time.sleep(.6); q = g(SORU); ok("maçta dikey: çıkış önce sorar, düğmeler ≥48", isinstance(q, list) and len(q) == 2 and all(min(d[1:]) >= 48 for d in q) and ev(ACIK), q); shot("cevirme-soru")
        i = next((k for k, d in enumerate(q or []) if d[0].startswith("DEVAM")), 0); DUG(i); ok("DEVAM → soru kapanır, oyun açık", bekle(lambda: not g(SORU), 4) and ev(ACIK), [g(SORU), ev(ACIK)]); tap_el("#rotate-exit", True); time.sleep(.6); DUG(1 - i); ok("ÇIK → kapandı", KAPALI(), [ev(ACIK), ev(FULL)])
    elif BOLUM == "canli":
        ok("damga 643ea7df", "643ea7df" in str(ev("fetch('/rideordie/play/VERSION.json',{cache:'no-store'}).then(r=>r.text())"))[:200])
        if MOD == "fs": tamekran()
        olc("menu", "home"); bas("mode-0"); olur("solo"); olc("tekoyuncu", "solo"); m = olculen.get("tekoyuncu", {}).get("metin", [])
        ok("kayıtlı TAPINAK (map=6) → PARK; menüde TAPINAK/TEMPLE yok", "PARK" in m and not [x for x in m if "TAPINAK" in x or "TEMPLE" in x], m)
        goz = []
        for _ in range(3):
            bas("map+") or bas("map-plus") or bas("map-next"); time.sleep(.3); p = probe(); goz.append([x["s"] for x in p["s"] if x["s"] in ("PARK", "ÇÖL", "BUZUL", "TAPINAK")])
        print("      harita döngüsü", goz, "hedefler", [t["id"] for t in probe()["t"]]); bas("back"); olur("home")
        bas("mode-1"); t1 = time.time(); time.sleep(2); print("      hızlı maç ekranı", ek(), [x["s"] for x in (probe() or {"s": []})["s"]][:12]); shot("cevrimici-bekleme")
        r = olur("playing", 75); print("      eşleşme", round(time.time() - t1), "sn; ws:", [u for u in dis if u.startswith("ws")]); time.sleep(8)
        ok("ÇEVRİMİÇİ maç başladı (wss açık, 8 sn sonra hâlâ maçta)", r and ek() == "playing" and any(u.startswith("wss") for u in dis), [ek(), [u for u in dis if u.startswith("ws")]]); r and olc("cevrimici-mac", "playing")
        if TEL: bas("portal-exit"); ok("maçta çıkış önce sorar", hedef("exit-yes") and hedef("exit-no") and ev(ACIK), ek()); shot("cikis-soru"); bas("exit-yes"); ok("ÇIK → oyun kapandı, sayfa normal", KAPALI())
        elif MOD == "fs": bas("portal-exit"); ok("tam ekran çıkışı yalnız tam ekrandan çıkar", bekle(lambda: ev("!" + FS)) and ev(ACIK))
    elif BOLUM == "tani":  # bağlantı döngüsü: kim kapatıyor, kare aralığı kaç ms
        if os.environ.get("DUSUK"): bas("settings"); olur("settings"); bas("quality-0"); time.sleep(.5); bas("back"); olur("home")
        def kalib(): a = time.perf_counter(); sum(i * i for i in range(1500000)); return round((time.perf_counter() - a) * 1000)
        bas("mode-1"); ok("maç başladı", olur("playing", 90), ek()); t1 = time.time(); k0 = 0; oyunws = lambda: sum(v for u, v in dis.items() if "/u/777" in u)
        while time.time() - t1 < float(os.environ.get("SN", 240)) and ek() == "playing" and oyunws() <= 12:
            time.sleep(5); d = g("[w.__say,w.__gelen,w.__G.splice(0),w.__L.splice(0),Math.round(w.performance.now())]") or [0, 0, [], [], 0]
            print("      tanı", time.strftime("%H:%M:%S"), "sayfa ms", d[4], "kare", d[0], "gelen", d[1], "kalib", kalib(), "| >600 ms kareler", d[2][:8], "| ws", d[3], flush=True); g("(w.__say=0,w.__gelen=0)")
        shot("son"); print("      bağlantı sayısı", oyunws(), "harita/yazı", [x["s"] for x in (probe() or {"s": []})["s"]][:14])
    elif BOLUM == "hiz":  # kare hızı zamanla düşüyor mu (sunucular kapalı, ÇÖL tek oyuncu); kalib = sabit iş süresi, telefonun başka yükünü gösterir
        ok("maç başladı", harita("ÇÖL"), ek()); g("(w.__k=[],(function f(t){w.__k.push(t);w.requestAnimationFrame(f)})(w.performance.now()))"); t1 = time.time()
        def kalib(): a = time.perf_counter(); sum(i * i for i in range(1500000)); return round((time.perf_counter() - a) * 1000)
        while time.time() - t1 < float(os.environ.get("SN", 330)) and ek() == "playing":
            time.sleep(14); d = g("(k=>{w.__k=[k[k.length-1]];const a=k.slice(1).map((x,i)=>x-k[i]).sort((x,y)=>x-y);return [a.length,Math.round(a[a.length>>1]),Math.round(a[Math.floor(a.length*.95)]),Math.round(a[a.length-1]),a.filter(x=>x>1000).length]})(w.__k)")
            print("      hız", round(time.time() - t1), "sn [kare, ortanca, p95, en kötü ms, >1 sn]", d, "kalib", kalib(), "ms", [x["s"] for x in (probe() or {"s": []})["s"] if UY.search(x["s"])][:2], flush=True)
        shot("son")
    elif BOLUM == "cevrimici":  # stage: hızlı maç → sonuç, sonra ikinci maçta maç içinden çıkış (RoD şefi 1 Oca 12:57)
        saat = lambda: time.strftime("%H:%M:%S"); yol = lambda: [u[u.index("/u/"):] for u in dis if "/u/" in u]
        ok("damga 643ea7df", "643ea7df" in str(ev("fetch('/rideordie/play/VERSION.json',{cache:'no-store'}).then(r=>r.text())"))[:200])
        def ara(no):
            bas("mode-1"); t1 = time.time(); print(f"      HIZLI MAÇ {no} arama", saat(), ek(), flush=True)
            if no == 1: olc("arama")
            r = olur("playing|result", 90); print(f"      maç {no} başladı" if r else f"      maç {no} BAŞLAMADI", saat(), round(time.time() - t1), "sn", yol(), ek(), [x["s"] for x in (probe() or {"s": []})["s"]][:12], flush=True); return r
        if os.environ.get("DUSUK"): bas("settings"); olur("settings"); bas("quality-0"); time.sleep(.5); print("      görüntü DÜŞÜK", flush=True); shot("ayar-dusuk"); bas("back"); olur("home")
        r = ara(1); ok("1. hızlı maç başladı, yol /u/7778", r and "/u/7778" in yol() and "/u/7777" not in yol(), [ek(), yol()]); time.sleep(5); olc("mac", "playing"); t1 = time.time()
        if MOD == "page":
            tamekran(); ok("maçta tam ekran: KÜÇÜLT var", ev(FS) and bool(hedef("portal-exit")), ev(FS)); shot("kucult-once"); bas("portal-exit"); ok("KÜÇÜLT yalnız tam ekrandan çıkarır, maç sürer", bekle(lambda: ev("!" + FS)) and ev(ACIK) and ek() == "playing", [ev(FS), ek()]); time.sleep(.8); shot("kucult-sonra"); ev("document.getElementById('frame').scrollIntoView({block:'center'})")
        if os.environ.get("KUCUK"): boy(560, 420); print("      maç boyunca pencere 560x420 (yazılımla çizim hafiflesin), sonuçta geri", flush=True)
        son_s = olur("result", 590); os.environ.get("KUCUK") and (boy(W, H), time.sleep(2), ev("document.getElementById('frame').scrollIntoView({block:'center'})"), time.sleep(1)); print("      sonuç", saat(), "maç süresi yaklaşık", round(time.time() - t1) + 6, "sn", ek(), [x["s"] for x in (probe() or {"s": []})["s"]][:14], flush=True)
        ok("maç sonuç ekranına ulaştı", son_s, ek())
        if son_s: olc("sonuc", "result"); bas("result-menu"); ok("sonuç → menü", olur("home"), ek())
        if os.environ.get("TEKMAC"): print("      çıkış", saat(), yol()); raise Bitti
        r = ara(2); ok("2. hızlı maç başladı, yol /u/7778", r and "/u/7777" not in yol(), [ek(), yol()]); time.sleep(4)
        if TEL:
            bas("portal-exit"); ok("çevrimiçi maçta ÇIKIŞ önce sorar", hedef("exit-yes") and hedef("exit-no") and ev(ACIK), ek()); olc("cikis-soru"); bas("exit-no"); ok("DEVAM → maç sürer", olur("playing", 5), ek()); bas("portal-exit"); bas("exit-yes"); ok("ÇIK → oyun kapandı, sayfa normal", KAPALI()); shot("cikis-sonra")
        else:
            [call("Input.dispatchKeyEvent", type=t, code="Escape", key="Escape", windowsVirtualKeyCode=27) or time.sleep(.2) for t in ("keyDown", "keyUp")]
            ok("Esc → duraklat penceresi", bekle(lambda: hedef("pause-menu"), 5), ek()); olc("duraklat"); bas("pause-menu"); ok("ODADAN ÇIK → menü", olur("home", 8), ek()); time.sleep(1); shot("cikis-sonra")
        print("      çıkış", saat(), "yollar", yol(), flush=True)
    elif BOLUM == "kisa":  # canlı: PARK ve ÇÖL'de kısa TEK OYUNCU maçı, çıkış soruyla
        for i, h in enumerate(("PARK", "ÇÖL")):
            if i: ok("yeniden açılır", oyna(), ek())
            bas("mode-0"); olur("solo")
            for _ in range(4):
                if h in [x["s"] for x in probe()["s"]]: break
                bas("map-plus")
            ok(f"{h} seçili", h in [x["s"] for x in probe()["s"]]); bas("start"); r = olur("playing", 60); time.sleep(5); m = [x["s"] for x in (probe() or {"s": []})["s"]]; shot(f"{h}-1".replace("ÇÖL", "COL")); time.sleep(5); shot(f"{h}-2".replace("ÇÖL", "COL"))
            ok(f"{h} maçı 10 sn sonra sürüyor", r and ek() == "playing", [ek(), m[:12]]); bas("portal-exit"); ok(f"{h}: ÇIKIŞ önce sorar", hedef("exit-yes") and hedef("exit-no") and ev(ACIK), ek()); i or shot("cikis-soru"); bas("exit-yes"); ok(f"{h}: ÇIK → oyun kapandı", KAPALI())
    elif BOLUM == "engel":
        ok("yazı çıktı: inmedi", bekle(lambda: "inmedi" in str(g("document.getElementById('load')?.textContent")), 60), g("document.getElementById('load')?.textContent")); MOD == "fs" and tamekran(); time.sleep(1); yazi_olc(); shot("yazi-menu"); print("      engellenen", engellenen)
        ok("maç yine açılıyor", mac(), ek()); yazi_olc(); shot("yazi-mac")
        if TEL: bas("portal-exit"); bas("exit-yes"); ok("yazı varken ÇIKIŞ → kapandı", KAPALI())
    elif BOLUM == "yavas": ok("yavaş ağda maç", mac(), ek()); olc("yavas-mac", "playing"); time.sleep(20)
    elif BOLUM in ("col", "buzul", "park"):
        ad = {"col": "ÇÖL", "buzul": "BUZUL", "park": "PARK"}[BOLUM]; ok(f"{ad} maçı başladı", harita(ad), ek()); shot("1")
        for i, y in enumerate(["", "▶", "", "◀", "", "▶", ""]): sur(3 if not y else 1.2, y); shot(str(i + 2))
        ok("hâlâ maçta ya da sonuçta", ek() in ("playing", "result"), ek())
    elif BOLUM == "firtina":
        bas("settings"); olur("settings"); bas("quality-0"); bas("back"); olur("home"); ok("maç başladı", harita("ÇÖL"), ek()); gor = {}; t1 = time.time(); sur(7); sur(6, ""); 
        while time.time() - t1 < 190 and not ("sayim" in gor and "git" in gor):
            m = " ".join(x["s"] for x in (probe() or {"s": []})["s"]); a = "sayim" if re.search("SANİYE|SN", m) else "git" if "ALANINA GİT" in m or "DIŞARIDASIN" in m else "disari" if "DIŞINDASIN" in m else None
            if a and a not in gor: gor[a] = 1; uyari("firtina-" + a); H == 280 and a == "sayim" and (boy(W, 200), time.sleep(1), uyari("firtina-200-" + a), boy(W, H), time.sleep(.6))
            if not ({"git", "disari"} & set(gor)): sur(2.5)
            time.sleep(.4)
        print("      görülen", list(gor), ek()); ok("uyarının sayım ve dışarıda halleri görüldü", "sayim" in gor and ("git" in gor or "disari" in gor), list(gor))
    elif BOLUM == "kamera":
        ok("PARK maçı", harita("PARK"), ek()); sur(2, "▶")
        for i in range(5): sur(7); shot(f"gaz-{i}"); time.sleep(2.2); shot(f"birak-{i}"); sur(1.5, "◀▶"[i % 2], True)
    elif BOLUM == "yenile":
        if MOD == "fs": tamekran()
        ok("maç başladı", mac(), ek()); time.sleep(int(os.environ.get("BEKLE", 0))); print("      inen paketler", g("w.performance.getEntriesByType('resource').filter(r=>/pack/.test(r.name)&&r.responseEnd).map(r=>r.name.split('/').pop())")); g("(w.__eski=1)"); ev(G.replace("?.contentWindow", ".contentWindow") + ".location.reload()"); time.sleep(1)
        ok("çerçeve yeniden yüklendi → menü", bekle(lambda: g("!w.__eski") and ek() == "home", 100), ek()); time.sleep(1.5); olc("yenile-menu", "home"); print("      mesajlar", ev("window.msj"))
        ok("yenilemeden sonra maç", mac(), ek()); olc("yenile-mac", "playing"); bas("portal-exit")
        if TEL: ok("yenilemeden sonra maçta çıkış sorar", hedef("exit-yes") and ev(ACIK), ek()); bas("exit-yes"); ok("ÇIK → kapandı", KAPALI())
        else: ok("yenilemeden sonra KÜÇÜLT yalnız tam ekrandan çıkar", bekle(lambda: ev("!" + FS)) and ev(ACIK))
    elif BOLUM == "sonuc":
        ok("maç başladı", mac(), ek()); ok("maç bitti → sonuç", olur("result", 90), ek())
        if MOD == "fs": tamekran()
        olc("sonuc", "result")
        if TEL: bas("portal-exit"); ok("sonuçta çıkış → kapandı", KAPALI())
        elif MOD == "fs": bas("portal-exit"); ok("sonuçta çıkış yalnız tam ekrandan çıkar", bekle(lambda: ev("!" + FS)) and ev(ACIK))
        else: bas("result-menu"); ok("sonuç → menü", olur("home"), ek())
    else:
        if MOD == "fs": tamekran()
        olc("menu", "home"); bas("settings"); olur("settings"); olc("ayarlar", "settings"); bas("back"); olur("home"); bas("garage"); olur("garage"); olc("garaj", "garage"); bas("back"); olur("home"); bas("mode-2"); time.sleep(2.5); print("      oda ekranı", ek(), [t["id"] for t in (probe() or {"t": []})["t"]]); olc("oda"); bas("back"); olur("home"); bas("mode-0"); olur("solo"); olc("tekoyuncu", "solo")
        m = " ".join(olculen.get("tekoyuncu", {}).get("metin", [])); ok("haritalar: TAPINAK/TEMPLE yok", m and "TAPINAK" not in m and "TEMPLE" not in m, m)
        bas("start"); ok("maç başladı", olur("playing", 100), ek()); gs = probe(); print("      geri sayım", [[x["s"], round(x["x"]), round(x["y"]), round(x["w"]), round(x["px"])] for x in (gs or {"s": []})["s"]]); shot("gerisayim"); time.sleep(3); olc("mac", "playing")
        bas("pause") if TEL else [call("Input.dispatchKeyEvent", type=t, code="Escape" if MOD != "fs" else "KeyP", key="Escape" if MOD != "fs" else "p", windowsVirtualKeyCode=27 if MOD != "fs" else 80) or time.sleep(.2) for t in ("keyDown", "keyUp")]
        d = olur("paused", 5); ok("duraklat", d, ek()); d and olc("duraklat", "paused"); TEL and (ev("history.back()"), bekle(lambda: ev("!!document.getElementById('cikis')?.open")), time.sleep(.6), tap_el('[data-cikis="kal"]'), time.sleep(1), ok("oyuncunun kendi duraklatması, site sorusu kapanınca bozulmaz", ek() == "paused", ek())); bas("resume", 2); ok("sürer", olur("playing"), ek())
        if TEL:
            ev("history.back()"); ok("Android Geri → site sorusu, oyun açık", bekle(lambda: ev("!!document.getElementById('cikis')?.open")) and ev(ACIK), ek()); time.sleep(1); print("      soruda oyun ekranı", ek()); shot("geri-soru"); tap_el('[data-cikis="kal"]'); time.sleep(.8); ok("Kal → oyun açık, maç kendiliğinden sürer (portal resume)", ev(ACIK) and ev(FULL) and olur("playing", 4), ek())
            ev("window.iz=1; document.fullscreenElement&&document.exitFullscreen().catch(()=>{})"); time.sleep(.4); ev("location.href='/gizlilik/'"); bekle(lambda: ev("location.pathname==='/gizlilik/'&&document.readyState==='complete'"), 20)
            h = call("Page.getNavigationHistory"); call("Page.navigateToHistoryEntry", entryId=h["entries"][h["currentIndex"] - 1]["id"]); time.sleep(2.5); kal = ev(f"[window.iz===1,{ACIK}]"); print("      gerçek geri [önbellekten, oyun açık]", kal)
            if not (kal and kal[1]): bekle(lambda: ev("document.readyState==='complete'"), 20); oyna()
            ek() == "paused" and bas("resume", 2) and olur("playing"); e = ek(); ok("gerçek geri sonrası oyunun çıkışı var, site düğmesi yok", bekle(lambda: hedef("portal-exit")) and not ev(TABS), [kal, e])
            if e == "playing": bas("portal-exit"); ok("maçta çıkış önce sorar, oyun durur", hedef("exit-yes") and hedef("exit-no") and ev(ACIK), [ek(), ev(ACIK)]); olc("cikis-soru"); bas("exit-no"); ok("DEVAM → soru kapanır, maç sürer", not hedef("exit-no") and ev(ACIK) and olur("playing", 4), ek()); print("      DEVAM sonrası ekran", ek()); shot("portal-cikis-1-once"); bas("portal-exit"); shot("portal-cikis-2-soru"); bas("exit-yes"); time.sleep(1); shot("portal-cikis-3-sonra")
            else: ok("maçta çıkış sorusu", None, e); bas("portal-exit")
            time.sleep(.8); print("      çıkışa basılınca: ekran önce", e, "| oyun açık mı", ev(ACIK), "| soru var mı", ev("!!document.getElementById('cikis')?.open"), "| sonra", ek()); ok("çıkış → oyun kapandı, sayfa normal", KAPALI()); ok("adres aynı", ev("location.pathname") == SAYFA)
        elif MOD == "fs": shot("portal-kucult-once"); bas("portal-exit"); ok("tam ekran çıkışı yalnız tam ekrandan çıkar", bekle(lambda: ev("!" + FS)) and ev(ACIK), [ev(FS), ev(ACIK)]); time.sleep(.8); ok("sayfada oyunun çıkışı kalkar, site ×/ev yok", not hedef("portal-exit") and not ev(TABS)); shot("cikis-sonrasi")
    ok("oyunun Fullscreen / history çağrısı 0", not (ev("window.fsSay?.oyun||0") or ev("window.hsSay||0")), ev("[window.fsSay,window.hsSay]"))
    ok("CSP ihlali 0", not ev("window.cspSay") and not [l for l in log if "Content Security" in l], [ev("window.cspSay"), log[:3]])
    print("      dış istekler (oyun sunucuları kapalı):", dis); ok("beklenmeyen dış istek 0", os.environ.get("CANLI") or not [u for u in dis if "rod.zepleron.com" not in u and "164-90-213-64" not in u], dis)
    mud = [l for l in log if "Ignored attempt to cancel a touch" in l]; print("      tarayıcı uyarısı (dokunma iptali, JS hatası değil):", len(mud)); l2 = [l for l in log if "NAME_NOT_RESOLVED" not in l and l not in mud]; yavas = [l for l in l2 if l.startswith("KONSOL {") and '"kind":"slow"' in l]; l2 = [l[:400] for l in l2 if l not in yavas]; print("      oyunun kendi yavaş kare kaydı (yazılımla çizim, hata değil):", len(yavas)); BOLUM == "engel" or ok("konsol / JS hatası 0", not l2, l2[:5])
    bekle(lambda: False, .5); print("      istenen paketler", sorted({i for i in istek if ".pack" in i})) if BOLUM in ("col", "buzul", "park", "yavas") else None
    ok("eski map-desert_props / map-tumbleweed istenmiyor, 4xx/5xx yok", not [i for i in istek if "desert_props" in i or "tumbleweed" in i] and not kotuYanit, [kotuYanit, [i for i in istek if "tumbleweed" in i]])
    h = ev("localStorage.olcHata||''"); BOLUM == "engel" or ok("hata yazısı hiç çıkmadı (açamıyor / inmedi)", h == "", h)
except Bitti: pass
except Dustu as e: ok(f"TAM EKRAN DÜŞTÜ ({e}): koşu geçersiz", None)
except Exception as e: ok("betik durdu", None, repr(e)[:300])
finally:
    try: os.killpg(pr.pid, 9); pr.wait(10)
    except Exception: pass
    time.sleep(.4); shutil.rmtree(prof, ignore_errors=True)
SON = f"{AD}-{DIL}{'-' + BOLUM if BOLUM else ''}"
json.dump({"gorunum": SON, "adres": A, "ekran": olculen, "sonuc": son, "sure": round(time.time() - t0)}, open(f"{K}/olc-{SON}.json", "w"), ensure_ascii=False, indent=0)
json.dump(list(snap.values()), open(f"{K}/probe-{SON}.json", "w"), ensure_ascii=False)
print("SONUÇ", SON, sum(x[1] is True for x in son), "/", len(son), f"{time.time() - t0:.0f} sn"); sys.exit(any(x[1] is not True for x in son))
