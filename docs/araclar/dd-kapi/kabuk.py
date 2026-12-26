"""Dice & Decks 2.0.2 in the REAL portal page (site/ of the dd worktree + nginx CSP). usage: kabuk.py fit|akis [GROUP]
fit: the QA build of the same commit is served at /dicedecks/play/ (screens via __ui), ui-fit CHECK + uiq DUMP + exit button.
akis: the release package itself: real taps, exit, Back, pause/resume, save of 2.0.1."""
import base64,http.server,json,os,re,shutil,signal,socket,socketserver,subprocess,sys,tempfile,threading,time,urllib.request
from functools import partial
import websocket
D=os.path.dirname(os.path.abspath(__file__)); W_=os.path.expanduser(os.environ.get("KOK","~/projects/zepleron-website-dd")); DEPO=os.path.expanduser(os.environ.get("DEPO","~/.cache/panel-t/dd202")); K=os.environ.get("KANIT",DEPO+"/kanit"); os.makedirs(K,exist_ok=True); SITE=W_+"/site"
PAKET=os.environ.get("PAKET") or None; PK={"dir":PAKET}; conf=open(SITE+"/deploy/nginx/zepleron.conf").read(); i=conf.index("location ^~ /dicedecks/play/ {"); CSP_G=re.search(r'Content-Security-Policy "([^"]+)"',conf[i:]).group(1)
CSP_P=re.search(r'Content-Security-Policy "([^"]+)"',open(SITE+"/deploy/nginx/portal-page.conf").read()).group(1)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
    def translate_path(self,p):
        q=p.split("?")[0]
        if PK["dir"] and q.startswith("/dicedecks/play/") and "/legacy/" not in q: return os.path.join(PK["dir"],q[len("/dicedecks/play/"):] or "index.html")
        return super().translate_path(p)
    def end_headers(self):
        q=self.path.split("?")[0]
        if q.startswith("/dicedecks/play/"): self.send_header("Content-Security-Policy",CSP_G); self.send_header("Cache-Control","no-cache")
        elif q.endswith("/"): self.send_header("Content-Security-Policy",CSP_P)
        super().end_headers()
    def do_POST(self): self.rfile.read(int(self.headers.get("Content-Length")or 0)); self.send_response(204); self.end_headers()
    def do_GET(self):
        if os.environ.get("BOS") and "/play/" in self.path.split("?")[0]: b=b"<!doctype html><title>x</title><body>oyun"; self.send_response(200); self.send_header("Content-Type","text/html"); self.send_header("Content-Length",str(len(b))); http.server.BaseHTTPRequestHandler.end_headers(self); self.wfile.write(b); return
        try: super().do_GET()
        except (BrokenPipeError,ConnectionResetError): pass
socketserver.ThreadingTCPServer.daemon_threads=True
srv=socketserver.ThreadingTCPServer(("127.0.0.1",0),partial(Q,directory=SITE)); R=f"http://127.0.0.1:{srv.server_address[1]}"; threading.Thread(target=srv.serve_forever,daemon=True).start()
with socket.socket() as s: s.bind(("127.0.0.1",0)); C=s.getsockname()[1]
for q in(signal.SIGTERM,signal.SIGHUP): signal.signal(q,lambda *a: sys.exit(143))
prof=tempfile.mkdtemp(prefix="dd202-p-")
pr=subprocess.Popen(["chromium-browser","--headless=new",*os.environ.get("EK","--use-angle=swiftshader --enable-unsafe-swiftshader").split(),f"--remote-debugging-port={C}","--remote-allow-origins=*","--no-first-run","--mute-audio","--host-resolver-rules=MAP * ~NOTFOUND , EXCLUDE 127.0.0.1","--user-data-dir="+prof,
  "--blink-settings=primaryPointerType=4,availablePointerTypes=6,primaryHoverType=2,availableHoverTypes=3","about:blank"],stdout=-3,stderr=-3,start_new_session=True)
MAC="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Safari/605.1.15"
log=[]; dis=set(); ctx={}
#        name            W    H    touch  mode     ipad
V=[("sahne-1003x564",1366,768,0,"page",0),("sahne-873x491",1366,657,0,"page",0),("sahne-830x467",1280,633,0,"page",0),("buyuk-pencere",1366,768,0,"bp",0),
   ("tamekran-1366x768",1366,768,0,"fs",0),("tamekran-1920x1080",1920,1080,0,"fs",0),
   ("tel-915x412",915,412,1,"phone",0),("tel-844x390",844,390,1,"phone",0),("tel-844x340",844,340,1,"phone",0),("tel-667x320",667,320,1,"phone",0),
   ("dik-360x800",360,800,1,"phone",0),("dik-412x915",412,915,1,"phone",0),
   ("ipad-1180x820",1180,820,1,"phone",1),("ipad-1366x1024",1366,1024,1,"phone",1),("ipad-dik-820x1180",820,1180,1,"phone",1)]
try:
    for _ in range(150):
        try: pg=next(t for t in json.load(urllib.request.urlopen(f"http://127.0.0.1:{C}/json",timeout=1)) if t["type"]=="page"); break
        except Exception: time.sleep(.2)
    ws=websocket.create_connection(pg["webSocketDebuggerUrl"],timeout=60,suppress_origin=True); n=[0]
    def olay(x):
        m,p=x.get("method",""),x.get("params",{})
        if m=="Runtime.executionContextCreated":
            c=p["context"]; a=c.get("auxData",{})
            if a.get("isDefault"): ctx[a["frameId"]]=c["id"]
        elif m=="Runtime.exceptionThrown": log.append("EXC "+p["exceptionDetails"].get("exception",{}).get("description",p["exceptionDetails"].get("text",""))[:300])
        elif m=="Runtime.consoleAPICalled" and p["type"]=="error": log.append("KONSOL "+" ".join(str(v.get("value",v.get("description","")))for v in p["args"])[:200])
        elif m=="Log.entryAdded" and p["entry"]["level"]=="error": log.append("LOG "+p["entry"].get("text","")[:200]+" "+p["entry"].get("url","")[-80:])
        elif m=="Network.requestWillBeSent":
            u=p["request"]["url"]
            if not u.startswith((R,"data:","blob:","about:")): dis.add(u[:90])
    def call(m,**a):
        n[0]+=1; me=n[0]; ws.send(json.dumps({"id":me,"method":m,"params":a}))
        while True:
            x=json.loads(ws.recv())
            if x.get("id")==me: return x.get("result",{"_hata":x.get("error")})
            olay(x)
    def ev(e,f=False):
        a={}
        if f:
            t=call("Page.getFrameTree")["frameTree"].get("childFrames",[]); t=[c["frame"]["id"] for c in t if "/dicedecks/play" in c["frame"]["url"]]
            if not t or t[0] not in ctx: return None
            a={"contextId":ctx[t[0]]}
        r=call("Runtime.evaluate",expression=e,returnByValue=True,awaitPromise=True,**a)
        if "exceptionDetails" in r: return "HATA "+r["exceptionDetails"].get("exception",{}).get("description","")[:200]
        return r.get("result",{}).get("value")
    g=lambda e: ev(e,True)
    def bekle(fn,sn=12):
        t=time.time()+sn
        while time.time()<t:
            r=fn()
            if r and not str(r).startswith("HATA"): return True
            time.sleep(.08)
        return False
    dok=[0]
    def tap(x,y):
        if dok[0]: call("Input.dispatchTouchEvent",type="touchStart",touchPoints=[{"x":x,"y":y}]); time.sleep(.04); call("Input.dispatchTouchEvent",type="touchEnd",touchPoints=[])
        else:
            for t in("mousePressed","mouseReleased"): call("Input.dispatchMouseEvent",type=t,x=x,y=y,button="left",clickCount=1)
    def tap_el(s):
        r=ev(f"(()=>{{const e=document.querySelector({json.dumps(s)}); if(!e) return null; if(!document.body.classList.contains('is-full')) e.scrollIntoView({{block:'center'}}); const r=e.getBoundingClientRect(); return [r.x+r.width/2,r.y+r.height/2]}})()"); r and tap(*r); return bool(r)
    def tap_g(s):
        r=g(f"(()=>{{const e=[...document.querySelectorAll({json.dumps(s)})].find(e=>e.getBoundingClientRect().width&&!e.disabled); if(!e) return null; const r=e.getBoundingClientRect(); return [r.x+r.width/2,r.y+r.height/2]}})()")
        if not isinstance(r,list): return False
        f=ev("(r=>[r.x,r.y])(document.querySelector('#frame iframe').getBoundingClientRect())"); tap(f[0]+r[0],f[1]+r[1]); return True
    def shot(n): open(f"{K}/{n}.png","wb").write(base64.b64decode(call("Page.captureScreenshot",format="png")["data"]))
    for x in("Page","Runtime","Log","Network"): call(x+".enable")
    call("Page.addScriptToEvaluateOnNewDocument",source="for(const k of ['requestFullscreen','webkitRequestFullscreen']){const o=Element.prototype[k]; if(o) Element.prototype[k]=function(...a){top.fsSay=(top.fsSay||0)+1; return o.apply(this,a)}}")
    TABS="(t=>!!t&&getComputedStyle(t).display!=='none'&&document.getElementById('close').getBoundingClientRect().width>0)(document.querySelector('.stage__tabs'))"
    OPEN="!!document.querySelector('#frame iframe')"; FULL="document.body.classList.contains('is-full')"; FS="!!document.fullscreenElement"
    EXIT="(b=>b&&!b.hidden?(r=>[r.x,r.y,r.width,r.height].map(v=>Math.round(v*10)/10))(b.getBoundingClientRect()):null)(document.getElementById('dd2-exit'))"
    def sayfa(v,yol="/oyun/dicedecks/"):
        _,w,h,t,mod,ip=v; dok[0]=t; call("Page.navigate",url="about:blank"); time.sleep(.15)
        call("Emulation.setUserAgentOverride",userAgent=MAC if ip else "",platform="MacIntel" if ip else "")
        call("Emulation.setDeviceMetricsOverride",width=w,height=h,deviceScaleFactor=1,mobile=bool(t)); call("Emulation.setTouchEmulationEnabled",enabled=bool(t),maxTouchPoints=5)
        call("Page.navigate",url=R+yol); bekle(lambda: ev("document.readyState==='complete'&&!!document.querySelector('[data-play]')"),30)
    def ac(v):
        tap_el("[data-play]"); bekle(lambda: g("!!document.querySelector('[data-ui=new-run],[data-ui=continue]')"),20)
        if v[4]=="fs": tap_el("#fs"); bekle(lambda: ev(FS))
        if v[4]=="bp": tap_el(".bp-btn")
        ev("document.fullscreenElement || scrollTo(0,0)"); time.sleep(1)
    exec(open(D+"/"+sys.argv[1]+"_adim.py").read())
finally:
    try: os.killpg(pr.pid,15); pr.wait(10)
    except Exception: pass
    srv.shutdown(); time.sleep(.5); shutil.rmtree(prof,ignore_errors=True)
