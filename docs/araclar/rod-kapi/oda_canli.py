"""Canlı: tek Chromium, iki ayrı oturum; A oda kurar, B kodla katılır, A başlatır, ikisi de aynı maçta mı."""
import base64,json,os,re,signal,shutil,socket,subprocess,sys,tempfile,time,urllib.request,websocket
K=sys.argv[1]; T0=time.time()
with socket.socket() as s: s.bind(("127.0.0.1",0)); C=s.getsockname()[1]
prof=tempfile.mkdtemp(prefix="rod-o-")
pr=subprocess.Popen(["chromium-browser","--headless=new","--no-sandbox","--use-gl=angle","--use-angle=vulkan","--enable-features=Vulkan,VulkanFromANGLE,DefaultANGLEVulkan","--ignore-gpu-blocklist","--disable-gpu-compositing","--disable-background-timer-throttling","--disable-backgrounding-occluded-windows","--disable-renderer-backgrounding",f"--remote-debugging-port={C}","--remote-allow-origins=*","--no-first-run","--mute-audio","--user-data-dir="+prof,"about:blank"],stdout=-3,stderr=-3,start_new_session=True,env=dict(os.environ,VK_ICD_FILENAMES=os.environ["PREFIX"]+"/share/vulkan/icd.d/lvp_icd.aarch64.json"))
signal.signal(signal.SIGTERM,lambda *a:sys.exit(143)); n=[0]; ses={}
def call(m,sid=None,**a):
    n[0]+=1; me=n[0]; ws.send(json.dumps({"id":me,"method":m,"params":a,**({"sessionId":sid} if sid else {})}))
    while True:
        x=json.loads(ws.recv())
        if x.get("id")==me: return x.get("result",{"_hata":x.get("error")})
        m2,p=x.get("method"),x.get("params",{}); o=ses.get(x.get("sessionId"))
        if o and m2=="Runtime.exceptionThrown": o.js.append(str(p["exceptionDetails"])[:200])
        if o and m2=="Network.webSocketCreated": o.wss.append(p["url"])
class O:
    def __init__(s,ad):
        s.ad,s.js,s.wss=ad,[],[]; c=call("Target.createBrowserContext")["browserContextId"]
        t=call("Target.createTarget",url="about:blank",browserContextId=c,newWindow=True)["targetId"]; s.sid=call("Target.attachToTarget",targetId=t,flatten=True)["sessionId"]; ses[s.sid]=s
        for x in ("Page","Runtime","Network"): s.c(x+".enable")
        s.c("Page.addScriptToEvaluateOnNewDocument",source="try{localStorage.setItem('rod.report_consent','0')}catch(e){}")
        s.c("Emulation.setDeviceMetricsOverride",width=667,height=320,deviceScaleFactor=1,mobile=False)
        s.c("Page.navigate",url="https://zepleron.com/rideordie/play/")
    def c(s,m,**a): return call(m,s.sid,**a)
    def ev(s,e): return s.c("Runtime.evaluate",expression=e,returnByValue=True).get("result",{}).get("value")
    def p(s): return s.ev("window.__rod&&__rod.probe&&__rod.probe()")or{"targets":[],"texts":[],"scale":1}
    def ek(s): return s.ev("document.body&&document.body.dataset.screen")
    def yazi(s): return [t["s"] for t in s.p()["texts"]]
    def bek(s,f,sn,ne):
        e=time.time()+sn
        while time.time()<e:
            r=f()
            if r: return r
            time.sleep(.3)
        raise RuntimeError(f"{s.ad}: {ne} yok; ekran {s.ek()} {s.yazi()[:14]}")
    def bas(s,i):
        t=s.bek(lambda:next((t for t in s.p()["targets"] if t["id"]==i),None),15,i); k=s.p()["scale"]/(float(s.ev("document.body.dataset.dpr||1")))
        x,y=(t["x"]+t["w"]/2)*k,(t["y"]+t["h"]/2)*k; s.c("Input.dispatchMouseEvent",type="mouseMoved",x=x,y=y); time.sleep(.08)
        for q in("mousePressed","mouseReleased"): s.c("Input.dispatchMouseEvent",type=q,x=x,y=y,button="left",clickCount=1); time.sleep(.15)
        time.sleep(.4)
    def shot(s,a): open(f"{K}/oda-{s.ad}-{a}.jpg","wb").write(base64.b64decode(s.c("Page.captureScreenshot",format="jpeg",quality=82)["data"]))
rc=1
try:
    for _ in range(100):
        try: u=json.load(urllib.request.urlopen(f"http://127.0.0.1:{C}/json/version",timeout=1))["webSocketDebuggerUrl"]; break
        except Exception: time.sleep(.2)
    ws=websocket.create_connection(u,timeout=60,suppress_origin=True)
    A=O("A"); A.bek(lambda:A.ek()=="home",60,"menü"); B=O("B"); B.bek(lambda:B.ek()=="home",60,"menü")
    A.bas("mode-2"); time.sleep(1); A.bas("room-start")
    kod=A.bek(lambda:next((m[1] for x in A.yazi() if (m:=re.fullmatch(r"KOD: ([A-Z]{4})",x))),None),25,"oda kodu"); print("oda kodu",len(kod),"harf",A.yazi()[:16],flush=True)
    B.bas("mode-2"); time.sleep(1); B.bas("room-join")
    for h in kod:
        for q in("keyDown","keyUp"): B.c("Input.dispatchKeyEvent",type=q,code="Key"+h,key=h.lower(),windowsVirtualKeyCode=ord(h)); time.sleep(.15)
    print("B kod",B.yazi()[:8],flush=True)
    B.bas("code-ok"); time.sleep(4); print("A oda",A.yazi()[:20]); print("B oda",B.ek(),B.yazi()[:20],flush=True); A.shot("oda"); B.shot("oda")
    A.bas("room-start"); A.bek(lambda:A.ek()=="playing",60,"maç"); B.bek(lambda:B.ek()=="playing",60,"maç"); time.sleep(6)
    print("A",A.ek(),A.yazi()[:16],A.wss); print("B",B.ek(),B.yazi()[:16],B.wss); A.shot("mac"); B.shot("mac")
    print("JS",A.js,B.js); rc=0 if A.ek()==B.ek()=="playing" and not A.js+B.js else 1
except Exception as e:
    print("DURDU",repr(e)[:500])
    for o in ses.values(): o.shot("hata"); print(o.ad,o.ek(),o.wss,o.js)
finally:
    try: os.killpg(pr.pid,9); pr.wait(10)
    except Exception: pass
    time.sleep(.4); shutil.rmtree(prof,ignore_errors=True)
print("SONUÇ","PASS" if rc==0 else "FAIL",round(time.time()-T0),"sn"); sys.exit(rc)
