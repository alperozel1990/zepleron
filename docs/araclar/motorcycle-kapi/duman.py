"""Hafif duman kontrolü (geçici paket): sayfa açılır, ready → site ×/ev kalkar, CSP ihlali / dış istek / konsol hatası 0. Yerleşim ölçümü DEĞİL.
kullanım: [OYUN=esik] [ADRES=...] python3 duman.py <masaustu|telefon|dikey> <tr|en> [kanıt klasörü]"""
import base64, json, os, shutil, signal, socket, subprocess, sys, tempfile, time, urllib.request
import websocket
A = os.environ.get("ADRES", "https://pr-stage.158-180-58-125.sslip.io"); O = os.environ.get("OYUN", "motorcycle"); G, D = sys.argv[1:3]; K = sys.argv[3] if len(sys.argv) > 3 else "/storage/emulated/0/Download/motorcycle-deneme/b4c8679"
W, H, TEL = {"masaustu": (1366, 768, 0), "telefon": (915, 412, 1), "dikey": (412, 915, 1)}[G]
for q in (signal.SIGTERM, signal.SIGHUP): signal.signal(q, lambda *a: sys.exit(143))
with socket.socket() as s: s.bind(("127.0.0.1", 0)); C = s.getsockname()[1]
prof = tempfile.mkdtemp(prefix="moto-p-"); pr = subprocess.Popen(["chromium-browser", "--headless=new", "--no-sandbox", "--use-gl=angle", "--use-angle=gl-egl", "--ignore-gpu-blocklist", f"--remote-debugging-port={C}", "--remote-allow-origins=*", "--no-first-run", "--mute-audio", "--user-data-dir=" + prof, f"--window-size={W},{H}"]
    + ([] if TEL else ["--blink-settings=primaryPointerType=4,availablePointerTypes=4,primaryHoverType=2,availableHoverTypes=2"]) + ["about:blank"], stdout=-3, stderr=-3, start_new_session=True)
n, log, dis, kotu, t0 = [0], [], set(), [0], time.time()
def call(m, bekle=True, **a):
    n[0] += 1; me = n[0]; ws.send(json.dumps({"id": me, "method": m, "params": a}))
    while bekle:
        x = json.loads(ws.recv()); y, p = x.get("method"), x.get("params", {})
        if x.get("id") == me: return x.get("result", {})
        if y == "Runtime.exceptionThrown": log.append("EXC " + (p["exceptionDetails"].get("exception", {}).get("description") or "")[:200])
        elif y == "Runtime.consoleAPICalled" and p["type"] == "error": log.append("KONSOL " + str([v.get("value") or v.get("description") for v in p["args"]])[:200])
        elif y == "Log.entryAdded" and p["entry"]["level"] == "error": log.append("LOG " + p["entry"]["text"][:160] + " " + p["entry"].get("url", "")[-80:])
        elif y == "Network.requestWillBeSent" and not p["request"]["url"].startswith((A, "data:", "blob:", "about:")): dis.add(p["request"]["url"][:100])
ev = lambda e: call("Runtime.evaluate", expression=e, returnByValue=True).get("result", {}).get("value")
def until(e, sn=10):
    t = time.time() + sn
    while time.time() < t:
        if ev(e): return True
        time.sleep(.15)
    return False
def ok(a, k, ek=""): kotu[0] += not k; print("ok  " if k else "FAIL", a, "" if k else ek, flush=True)
def tap(s):
    x, y = ev(f"(e=>{{e.scrollIntoView({{block:'center'}}); const r=e.getBoundingClientRect(); return [r.x+r.width/2,r.y+r.height/2]}})(document.querySelector('{s}'))")
    if TEL: call("Input.dispatchTouchEvent", False, type="touchStart", touchPoints=[{"x": x, "y": y}]); time.sleep(.05); call("Input.dispatchTouchEvent", False, type="touchEnd", touchPoints=[])
    else: [call("Input.dispatchMouseEvent", False, type=t, x=x, y=y, button="left", clickCount=1) for t in ("mousePressed", "mouseReleased")]
def shot(a): open(f"{K}/{G}-{D}-{a}.jpg", "wb").write(base64.b64decode(call("Page.captureScreenshot", format="jpeg", quality=82)["data"]))
F = "document.querySelector('#frame iframe')"; TABS = "getComputedStyle(document.querySelector('.stage__tabs')).display!=='none'"
try:
    for _ in range(150):
        try: pg = next(t for t in json.load(urllib.request.urlopen(f"http://127.0.0.1:{C}/json", timeout=1)) if t["type"] == "page"); break
        except Exception: time.sleep(.2)
    ws = websocket.create_connection(pg["webSocketDebuggerUrl"], timeout=40, suppress_origin=True)
    for x in ("Page", "Runtime", "Log", "Network"): call(x + ".enable")
    call("Page.addScriptToEvaluateOnNewDocument", source="addEventListener('securitypolicyviolation',e=>{(top.cspSay||=[]).push(e.violatedDirective+' '+e.blockedURI)}); if(window===top){window.oyunMsj=[]; window.fsL=[]; document.addEventListener('fullscreenchange',()=>fsL.push([Math.round(performance.now()),!!document.fullscreenElement])); addEventListener('pointerdown',()=>window.dokT??=Math.round(performance.now()),true); for(const [o,k] of [[Document.prototype,'exitFullscreen'],[History.prototype,'back']]){const f=o[k]; o[k]=function(...a){fsL.push([Math.round(performance.now()),'ÇAĞRI '+k]); return f.apply(this,a)}} addEventListener('message',e=>{if(e.data?.src==='zp-game') oyunMsj.push(e.data)})}")
    call("Emulation.setDeviceMetricsOverride", width=W, height=H, deviceScaleFactor=1, mobile=bool(TEL)); call("Emulation.setTouchEmulationEnabled", enabled=bool(TEL), maxTouchPoints=5)
    call("Page.navigate", url=A + (f"/oyun/{O}/" if D == "tr" else f"/en/game/{O}/")); until("document.readyState==='complete'&&!!document.querySelector('[data-play]')", 30); time.sleep(.6)
    ok("sayfa açıldı, yana taşma ve kırık görsel yok", ev("document.title.length>3&&document.documentElement.scrollWidth<=innerWidth&&![...document.images].some(i=>i.complete&&!i.naturalWidth&&i.currentSrc)"), ev("[document.title,document.documentElement.scrollWidth,innerWidth]")); shot("sayfa")
    tap("[data-play]"); ok("Oyna → oyun ready", until("oyunMsj.some(m=>m.type==='ready')", 40)); print("     ", ev("JSON.stringify(oyunMsj)"))
    ok("ready sonrası site ×/ev kalktı", until("!(" + TABS + ")")); time.sleep(4)
    ok("oyun çizildi (canvas + metin)", ev(f"!!{F}.contentDocument.querySelector('canvas')&&{F}.contentDocument.body.innerText.trim().length>5")); print("     ", ev(f"{F}.contentDocument.body.innerText.replace(/\\s+/g,' ').slice(0,200)"), ev(f"{F}.contentDocument.documentElement.lang")); shot("oyun")
    if TEL: ok("telefon kabuğu + tam ekran", ev("document.body.classList.contains('is-full')&&!!document.fullscreenElement"), ev("[document.body.className,!!document.fullscreenElement]"))
    if TEL: print("      tam ekran (Oyna dokunuşundan sn):", ev("JSON.stringify(fsL.map(x=>[(x[0]-dokT)/1000,x[1]]))"), "ölçüm anı", ev("(performance.now()-dokT)/1000"))
    ok("CSP ihlali 0", not ev("(window.cspSay||[]).length"), ev("window.cspSay")); ok("dış istek 0", not dis, sorted(dis)); ok("konsol / JS hatası 0", not log, log[:5])
finally:
    try: os.killpg(pr.pid, signal.SIGKILL)
    except Exception: pass
    pr.wait(); time.sleep(.3); shutil.rmtree(prof, ignore_errors=True)
print("SONUÇ", G, D, "GEÇTİ" if not kotu[0] else f"{kotu[0]} FAIL", f"{time.time() - t0:.0f} sn"); sys.exit(bool(kotu[0]))
