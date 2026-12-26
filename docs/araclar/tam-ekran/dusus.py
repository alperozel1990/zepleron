"""Tam ekran neden düşüyor: temiz profille aç, Oyna'ya dokun, ~9 sn her olayı zamanıyla yaz.
kullanım: python3 dusus.py <url | kontrol> [ek]   ek (virgüllü): apisiz (/api kapalı) · oyunsuz (oyun paketi de kapalı) · uzun (14 sn izle) · arkasiz (tarayıcının arka plan işleri kapalı) · log · pushsuz (sitenin pushState çağrıları boş) · odaksiz (iframe.focus boş) · yalin (Oyna yalnız requestFullscreen çağırır: oyun, kabuk, geçmiş, kilit yok) · swsiz (service worker yok) · sicak (Oyna'dan önce 8 sn bekle) · pencere (metrik taklidi yok)"""
import base64, http.server, json, os, shutil, signal, socket, subprocess, sys, tempfile, threading, time, urllib.request
import websocket
U = sys.argv[1]; EK = set((sys.argv[2] if len(sys.argv) > 2 else "").split(","))
for q in (signal.SIGTERM, signal.SIGHUP): signal.signal(q, lambda *a: sys.exit(143))
if U == "kontrol":   # sitesiz kontrol: tek düğme, tek requestFullscreen
    class S(http.server.BaseHTTPRequestHandler):
        def do_GET(s):
            b = b"<!doctype html><meta name=viewport content='width=device-width'><button data-play style='width:200px;height:90px'>x</button><script>document.querySelector('button').onclick=()=>document.documentElement.requestFullscreen({navigationUI:'hide'})</script>"
            s.send_response(200); s.send_header("Content-Type", "text/html"); s.send_header("Content-Length", str(len(b))); s.end_headers(); s.wfile.write(b)
        def log_message(s, *a): pass
    sv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), S); threading.Thread(target=sv.serve_forever, daemon=True).start(); U = f"http://127.0.0.1:{sv.server_port}/"
with socket.socket() as s: s.bind(("127.0.0.1", 0)); C = s.getsockname()[1]
prof = tempfile.mkdtemp(prefix="te-p-"); W, H = 915, 412; T0 = time.time()
pr = subprocess.Popen(["chromium-browser", "--headless=new", "--no-sandbox", "--use-gl=angle", "--use-angle=gl-egl", "--ignore-gpu-blocklist", f"--remote-debugging-port={C}", "--remote-allow-origins=*",
    "--no-first-run", "--mute-audio", "--user-data-dir=" + prof, f"--window-size={W},{H}"] + (["--disable-background-networking", "--disable-component-update", "--disable-sync", "--disable-default-apps", "--disable-extensions"] if "arkasiz" in EK else []) + (["--enable-logging=stderr", "--v=1"] if "log" in EK else []) + ["about:blank"], stdout=-3, stderr=open(os.path.expanduser("~/.cache/panel-t/te/chrome.log"), "w") if "log" in EK else -3, start_new_session=True)
n = [0]; evs = []
def call(m, **a):
    n[0] += 1; me = n[0]; ws.send(json.dumps({"id": me, "method": m, "params": a}))
    while True:
        x = json.loads(ws.recv())
        if x.get("id") == me: return x.get("result", {"_h": x.get("error")})
        if x.get("method") in ("Page.frameNavigated", "Page.navigatedWithinDocument", "Page.windowOpen", "Page.javascriptDialogOpening", "Page.frameResized", "Inspector.targetCrashed"): evs.append((round(time.time() - T0, 1), x["method"], str(x["params"].get("url") or x["params"].get("frame", {}).get("url", ""))[:80]))
ev = lambda e: call("Runtime.evaluate", expression=e, returnByValue=True, awaitPromise=True).get("result", {}).get("value")
IZ = """if(window===top){const L=window.teL=[], y=(a,b='')=>L.push([Math.round(performance.now()),a,String(b).slice(0,160)]);
 for(const k of ['fullscreenchange','fullscreenerror','visibilitychange']) document.addEventListener(k,()=>y(k,k[0]=='f'?!!document.fullscreenElement:document.visibilityState),true);
 for(const k of ['resize','blur','focus','pagehide','popstate']) addEventListener(k,e=>e.target===window&&y(k,innerWidth+'x'+innerHeight));
 for(const [o,k] of [[Document.prototype,'exitFullscreen'],[Element.prototype,'requestFullscreen'],[History.prototype,'pushState'],[History.prototype,'back'],[History.prototype,'go'],[ScreenOrientation.prototype,'lock'],[window,'open'],[HTMLDialogElement.prototype,'showModal']]){const f=o[k]; if(f) o[k]=function(...a){y('ÇAĞRI '+k,k=='lock'?a[0]:''); const r=f.apply(this,a); r?.then?.(()=>y(k+' oldu'),e=>y(k+' RET',e)); return r}}}"""
try:
    for _ in range(150):
        try: pg = next(t for t in json.load(urllib.request.urlopen(f"http://127.0.0.1:{C}/json", timeout=1)) if t["type"] == "page"); break
        except Exception: time.sleep(.2)
    ws = websocket.create_connection(pg["webSocketDebuggerUrl"], timeout=60, suppress_origin=True)
    for x in ("Page", "Runtime", "Network"): call(x + ".enable")
    call("Page.addScriptToEvaluateOnNewDocument", source=IZ)
    if "apisiz" in EK: call("Network.setBlockedURLs", urls=["*/api/*"])
    if "oyunsuz" in EK: call("Network.setBlockedURLs", urls=["*/api/*", "*/play/*"])
    if "pushsuz" in EK: call("Page.addScriptToEvaluateOnNewDocument", source="if(window===top) History.prototype.pushState=()=>{}")
    if "odaksiz" in EK: call("Page.addScriptToEvaluateOnNewDocument", source="if(window===top) HTMLIFrameElement.prototype.focus=()=>{}")
    if "swsiz" in EK: call("Page.addScriptToEvaluateOnNewDocument", source="ServiceWorkerContainer.prototype.register=()=>new Promise(()=>{})")
    if "pencere" not in EK: call("Emulation.setDeviceMetricsOverride", width=W, height=H, deviceScaleFactor=1, mobile=True, screenOrientation={"type": "landscapePrimary", "angle": 90})
    call("Emulation.setTouchEmulationEnabled", enabled=True, maxTouchPoints=5)
    call("Page.navigate", url=U)
    t = time.time() + 30
    while time.time() < t and not ev("document.readyState==='complete'&&!!document.querySelector('[data-play]')"): time.sleep(.1)
    time.sleep(8 if "sicak" in EK else .5)
    r = ev("(e=>{e.scrollIntoView({block:'center'}); const r=e.getBoundingClientRect(); return [r.x+r.width/2,r.y+r.height/2]})(document.querySelector('[data-play]'))")
    if "yalin" in EK: ev("(()=>{const e=document.querySelector('[data-play]'), y=e.cloneNode(true); e.replaceWith(y); y.onclick=()=>document.documentElement.requestFullscreen({navigationUI:'hide'})})()")
    dok = ev("Math.round(performance.now())"); a = time.time() - T0
    call("Input.dispatchTouchEvent", type="touchStart", touchPoints=[{"x": r[0], "y": r[1]}]); time.sleep(.05); call("Input.dispatchTouchEvent", type="touchEnd", touchPoints=[])
    t = time.time() + (14 if "uzun" in EK else 9)
    while time.time() < t: time.sleep(.3); ev("1")
    L = ev("window.teL"); son = ev("!!document.fullscreenElement")
    d = [x[0] - dok for x in L if x[1] == "fullscreenchange" and x[2] == "false"]
    print(f"{'DÜŞTÜ' if d else 'kaldı'} {sys.argv[1]} [{','.join(EK)}] düşüş={d} ms (dokunuştan) · tarayıcı açılışından dokunuşa {a:.1f} sn · açılıştan düşüşe {[round(a + x / 1000, 1) for x in d]} sn · son fs={son}")
    if "sessiz" not in EK: print("  ", " | ".join(f"{x[0] - dok} {x[1]} {x[2]}" for x in L if x[0] > dok - 100)); print("   CDP", evs[-14:])
finally:
    try: os.killpg(pr.pid, signal.SIGKILL)
    except Exception: pass
    pr.wait(); time.sleep(.3); shutil.rmtree(prof, ignore_errors=True)
