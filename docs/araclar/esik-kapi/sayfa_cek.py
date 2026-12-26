"""Deneme adresindeki site sayfalarının görüntüsü + yana taşma, konsol hatası. python3 sayfa_cek.py [kanıt klasörü]  (tek Chromium, ~1 dk)"""
import base64, json, os, shutil, socket, subprocess, sys, tempfile, time, urllib.request, websocket
A = os.environ.get("ADRES", "https://pr-stage.158-180-58-125.sslip.io"); K = sys.argv[1] if len(sys.argv) > 1 else "/storage/emulated/0/Download/esik-yayin/358ecc3"
L = [("ana-390-tr", 390, 844, "/", 0), ("ana-1366-tr", 1366, 768, "/", 0), ("ana-390-en", 390, 844, "/en/", 0), ("ana-1366-en", 1366, 768, "/en/", 0), ("oyun-uzun-390-tr", 390, 844, "/oyun/esik/", 1),
     ("oyun-uzun-1366-en", 1366, 768, "/en/game/esik/", 1), ("cerez-390-tr", 390, 844, "/cerez/", 0), ("cookies-1366-en", 1366, 768, "/en/cookies/", 0)]
with socket.socket() as s: s.bind(("127.0.0.1", 0)); C = s.getsockname()[1]
prof = tempfile.mkdtemp(prefix="esik-s-"); kotu = 0
pr = subprocess.Popen(["chromium-browser", "--headless=new", "--no-sandbox", "--hide-scrollbars", f"--remote-debugging-port={C}", "--remote-allow-origins=*", "--no-first-run", "--user-data-dir=" + prof, "about:blank"], stdout=-3, stderr=-3, start_new_session=True)
try:
    for _ in range(100):
        try: pg = next(t for t in json.load(urllib.request.urlopen(f"http://127.0.0.1:{C}/json", timeout=1)) if t["type"] == "page"); break
        except Exception: time.sleep(.2)
    ws = websocket.create_connection(pg["webSocketDebuggerUrl"], timeout=40, suppress_origin=True); n = 0; log = []
    def call(m, **a):
        global n; n += 1; me = n; ws.send(json.dumps({"id": me, "method": m, "params": a}))
        while True:
            x = json.loads(ws.recv())
            if x.get("id") == me: return x.get("result", {})
            if x.get("method") == "Log.entryAdded" and x["params"]["entry"]["level"] == "error": log.append(x["params"]["entry"]["text"][:120] + " " + x["params"]["entry"].get("url", "")[-70:])
    ev = lambda e: call("Runtime.evaluate", expression=e, returnByValue=True, awaitPromise=True).get("result", {}).get("value")
    call("Page.enable"); call("Log.enable")
    for ad, w, h, yol, uzun in L:
        log.clear(); call("Emulation.setDeviceMetricsOverride", width=w, height=h, deviceScaleFactor=1, mobile=w < 600); call("Page.navigate", url=A + yol); time.sleep(.5)
        for _ in range(60):
            if ev("document.readyState") == "complete": break
            time.sleep(.2)
        if uzun: ev("(async()=>{for(let y=0;y<document.body.scrollHeight;y+=600){scrollTo(0,y);await new Promise(r=>setTimeout(r,60))}scrollTo(0,0)})()")
        elif "ana" in ad: ev("document.querySelector('.tile[data-id=esik],[data-id=esik]')?.scrollIntoView({block:'center'})")
        else: ev("[...document.querySelectorAll('code')].find(e=>e.textContent==='esik.v1')?.scrollIntoView({block:'center'})")
        time.sleep(1); t = ev("[document.documentElement.scrollWidth,innerWidth,[...document.images].filter(i=>i.complete&&!i.naturalWidth).length,document.documentElement.scrollHeight]")
        clip = {"clip": {"x": 0, "y": 0, "width": w, "height": min(t[3], 5200), "scale": 1}, "captureBeyondViewport": True} if uzun else {}
        open(f"{K}/{ad}.jpg", "wb").write(base64.b64decode(call("Page.captureScreenshot", format="jpeg", quality=80, **clip)["data"])); iyi = t[0] <= t[1] and not t[2] and not log; kotu += not iyi
        print("ok  " if iyi else "FAIL", ad, "[genişlik, pencere, kırık görsel, boy]", t, log[:3], flush=True)
finally:
    os.killpg(pr.pid, 15); pr.wait(10); time.sleep(.3); shutil.rmtree(prof, ignore_errors=True)
sys.exit(bool(kotu))
