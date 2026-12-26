"""Gerçek oyunlar: telefon kabuğunda aç, tam ekranı zorla düşür, oyuna gerçek dokunuş → geri geldi mi, sonra Geri → Çık → tam ekranda kalmadı mı.
kullanım: [ADRES=https://zepleron.com] python3 oyunlar.py [oyun,oyun...]"""
import json, os, shutil, signal, socket, subprocess, sys, tempfile, time, urllib.request
import websocket
A = os.environ.get("ADRES", "https://pr-stage.158-180-58-125.sslip.io")
O = sys.argv[1].split(",") if len(sys.argv) > 1 else "esik capyknots dicedecks rideordie quiver buynumbers burnnotice totemquest snowyslide aspava mermeriplik".split()
for q in (signal.SIGTERM, signal.SIGHUP): signal.signal(q, lambda *a: sys.exit(143))
with socket.socket() as s: s.bind(("127.0.0.1", 0)); C = s.getsockname()[1]
prof = tempfile.mkdtemp(prefix="te-o-")
pr = subprocess.Popen(["chromium-browser", "--headless=new", "--no-sandbox", "--use-gl=angle", "--use-angle=gl-egl", "--ignore-gpu-blocklist", f"--remote-debugging-port={C}", "--remote-allow-origins=*", "--no-first-run", "--mute-audio", "--user-data-dir=" + prof, "about:blank"], stdout=-3, stderr=-3, start_new_session=True)
n = [0]; kotu = 0
def call(m, **a):
    n[0] += 1; me = n[0]; ws.send(json.dumps({"id": me, "method": m, "params": a}))
    while True:
        x = json.loads(ws.recv())
        if x.get("id") == me: return x.get("result", {})
        if x.get("method") == "Runtime.exceptionThrown": exc.append(x["params"]["exceptionDetails"].get("exception", {}).get("description", "")[:160])
ev = lambda e: call("Runtime.evaluate", expression=e, returnByValue=True).get("result", {}).get("value")
def until(e, sn=8):
    t = time.time() + sn
    while time.time() < t:
        if ev(e): return True
        time.sleep(.1)
    return False
def yolla(m, **a): n[0] += 1; ws.send(json.dumps({"id": n[0], "method": m, "params": a}))   # yanıt beklenmez: Capy Knots'ta soru açıkken dokunuşun CDP onayı gelmiyor (eski canlı kodda da)
def tap(x, y): yolla("Input.dispatchTouchEvent", type="touchStart", touchPoints=[{"x": x, "y": y}]); time.sleep(.05); yolla("Input.dispatchTouchEvent", type="touchEnd", touchPoints=[])
def tap_el(s): r = ev(f"(e=>{{if(!e) return null; e.scrollIntoView({{block:'center'}}); const r=e.getBoundingClientRect(); return [r.x+r.width/2,r.y+r.height/2]}})(document.querySelector({json.dumps(s)}))"); r and tap(*r)
FS, OYUN = "!!document.fullscreenElement", "document.querySelector('#frame iframe')"
try:
    for _ in range(150):
        try: pg = next(t for t in json.load(urllib.request.urlopen(f"http://127.0.0.1:{C}/json", timeout=1)) if t["type"] == "page"); break
        except Exception: time.sleep(.2)
    ws = websocket.create_connection(pg["webSocketDebuggerUrl"], timeout=20, suppress_origin=True)
    for x in ("Page", "Runtime"): call(x + ".enable")
    call("Emulation.setTouchEmulationEnabled", enabled=True, maxTouchPoints=5)
    call("Page.addScriptToEvaluateOnNewDocument", source="{const o=Element.prototype.requestFullscreen; Element.prototype.requestFullscreen=function(...a){const c=top.teSay||={site:0,oyun:0}; c[window===top?'site':'oyun']++; return o.apply(this,a)}}")
    for o in O:
        exc = []; t0 = time.time()
        call("Emulation.setDeviceMetricsOverride", width=412, height=915, deviceScaleFactor=1, mobile=True)
        call("Page.navigate", url=f"{A}/oyun/{o}/"); until("document.readyState==='complete'&&!!document.querySelector('[data-play]')", 25)
        if ev("document.getElementById('stage').classList.contains('stage--landscape')"): W, H = 915, 412; call("Emulation.setDeviceMetricsOverride", width=W, height=H, deviceScaleFactor=1, mobile=True); time.sleep(.3)
        else: W, H = 412, 915
        tap_el("[data-play]"); a = until(FS); y = until(f"{OYUN}?.contentDocument?.readyState==='complete'", 30); time.sleep(1.5)
        ev("document.fullscreenElement&&void document.exitFullscreen()"); d = until("!" + FS); time.sleep(.3); kendi = ev(FS)
        ev(f"window.izle=[]; {OYUN}.contentWindow.addEventListener('pointerup',e=>izle.push(e.isTrusted),true)")
        ev("window.teSay={site:0,oyun:0}"); tap(W / 2, H * float(os.environ.get("Y", ".5"))); t1 = time.time(); u = until("izle.length>0", 25); t2 = time.time(); g = until(FS, 6); t3 = time.time()   # yavaş çizimde dokunuş oyuna saniyeler sonra varır
        say = ev("teSay"); acik = ev("!!" + OYUN)
        ev("history.back()"); time.sleep(.4)
        if ev("!!document.getElementById('cikis')?.open"): tap_el('[data-cikis="cik"]')
        k = until(f"!{OYUN}&&!{FS}&&!document.body.classList.contains('is-full')")
        iyi = a and y and d and u and not kendi and g and acik and k and say == {"site": 1, "oyun": 0} and not exc; kotu += not iyi
        print("ok  " if iyi else "FAIL", o, f"{W}x{H}", dict(acildi=a, yuklendi=y, dustu=d, dokunus_oyunda=u and f"{t2 - t1:.1f} sn", geldi=g and f"+{t3 - t2:.1f} sn", istek=say, kapandi=k), exc[:2], f"{time.time() - t0:.0f} sn", flush=True)
finally:
    try: os.killpg(pr.pid, signal.SIGKILL)
    except Exception: pass
    pr.wait(); time.sleep(.3); shutil.rmtree(prof, ignore_errors=True)
print("SONUÇ", len(O) - kotu, "/", len(O)); sys.exit(bool(kotu))
