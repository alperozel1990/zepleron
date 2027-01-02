"""STAGE, portal sayfasında: A (1003×564 çerçeve, fare) oda kurar, B (844×390, dokunmatik) kodla katılır, maç, B maç içinden çıkar, A sürer. kullanım: oda_stage.py <kanıt>"""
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
        if o and m2.startswith("Network.webSocket"):
            _i=p.get("requestId"); _n=globals().setdefault("_WS",{}); _t=p.get("timestamp",0)
            if m2.endswith("Created"): _n[_i]=[p["url"][-7:],time.time(),0]
            elif _i in _n and (m2.endswith("HandshakeResponseReceived") or m2.endswith("Closed") or (m2.endswith("FrameReceived") and not _n[_i][2])):
                if m2.endswith("FrameReceived"): _n[_i][2]=1
                print("      ·",o.ad,_n[_i][0],m2[17:],"+%.2f sn"%(time.time()-_n[_i][1]),flush=True)
        if o and m2=="Network.webSocketCreated":
            o.wss.append(p["url"]); print("      WS",time.strftime("%H:%M:%S"),o.ad,p["url"],flush=True)
            if "/u/7777" in p["url"]: print("FAIL YANLIŞ SUNUCU /u/7777, DURDURULDU",flush=True); sys.exit(9)
SITE="https://zepleron.com"; saat=lambda:time.strftime("%H:%M:%S"); bad=[]
MAC="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Safari/605.1.15"
ANA={"back","start","pause","settings","portal-exit","exit-yes","exit-no","pause-menu","resume","room-start"}
def ok(a,k,ek=""):
    print("ok  " if k else "FAIL",a,"" if k else ek,flush=True); k or bad.append(a)
class O:
    def __init__(s,ad,W,H,TEL):
        s.ad,s.TEL,s.js,s.wss=ad,TEL,[],[]; c=call("Target.createBrowserContext")["browserContextId"]
        t=call("Target.createTarget",url="about:blank",browserContextId=c,newWindow=True)["targetId"]; s.sid=call("Target.attachToTarget",targetId=t,flatten=True)["sessionId"]; ses[s.sid]=s
        for x in ("Page","Runtime","Network"): s.c(x+".enable")
        s.c("Page.addScriptToEvaluateOnNewDocument",source="try{localStorage.setItem('rod.report_consent','0')}catch(e){}")
        s.c("Emulation.setDeviceMetricsOverride",width=W,height=H,deviceScaleFactor=1,mobile=TEL)
        s.c("Emulation.setTouchEmulationEnabled",enabled=TEL,maxTouchPoints=5)
        if TEL: s.c("Emulation.setUserAgentOverride",userAgent=MAC,platform="MacIntel")
        else: s.c("Emulation.setEmulatedMedia",features=[{"name":"pointer","value":"fine"},{"name":"hover","value":"hover"}])
        s.c("Page.navigate",url=SITE+"/oyun/rideordie/"); s.bek(lambda:s.ev("document.readyState==='complete'&&!!document.querySelector('[data-play]')"),40,"sayfa"); time.sleep(.5)
        r=s.ev("(e=>{e.scrollIntoView({block:'center'});const r=e.getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]})([...document.querySelectorAll('[data-play]')].find(e=>e.getBoundingClientRect().width))"); time.sleep(.3); s.dok(*r)
        s.bek(lambda:s.ek()=="home",70,"menü"); TEL or s.ev("document.getElementById('frame').scrollIntoView({block:'center'})"); time.sleep(.6)
    def c(s,m,**a): return call(m,s.sid,**a)
    def ev(s,e): return s.c("Runtime.evaluate",expression=e,returnByValue=True).get("result",{}).get("value")
    def g(s,e): return s.ev("(w=>{if(!w||!w.document.body)return null;return "+e+"})(document.querySelector('#frame iframe')?.contentWindow)")
    def p(s): return s.g("w.__rod&&w.__rod.probe&&w.__rod.probe()")or{"targets":[],"texts":[],"scale":1}
    def ek(s): return s.g("w.document.body.dataset.screen")
    def k(s,q): return q["scale"]/float(s.g("w.document.body.dataset.dpr||1")or 1)
    def yazi(s): return [t["s"] for t in s.p()["texts"]]
    def var(s,i): return any(t["id"]==i for t in s.p()["targets"])
    def bek(s,f,sn,ne):
        e=time.time()+sn
        while time.time()<e:
            r=f()
            if r: return r
            time.sleep(.3)
        raise RuntimeError(f"{s.ad}: {ne} yok; ekran {s.ek()} {s.yazi()[:14]}")
    def dok(s,x,y):
        if s.TEL: s.c("Input.dispatchTouchEvent",type="touchStart",touchPoints=[{"x":x,"y":y}]); time.sleep(.12); s.c("Input.dispatchTouchEvent",type="touchEnd",touchPoints=[])
        else:
            s.c("Input.dispatchMouseEvent",type="mouseMoved",x=x,y=y); time.sleep(.08)
            for q in("mousePressed","mouseReleased"): s.c("Input.dispatchMouseEvent",type=q,x=x,y=y,button="left",clickCount=1); time.sleep(.15)
    def bas(s,i):
        t=s.bek(lambda:next((t for t in s.p()["targets"] if t["id"]==i),None),15,i); k=s.k(s.p()); f=s.ev("(r=>[r.x,r.y])(document.querySelector('#frame iframe').getBoundingClientRect())")
        s.dok(f[0]+(t["x"]+t["w"]/2)*k,f[1]+(t["y"]+t["h"]/2)*k); time.sleep(.5)
    def shot(s,a): open(f"{K}/oda-{s.ad}-{a}.jpg","wb").write(base64.b64decode(s.c("Page.captureScreenshot",format="jpeg",quality=82)["data"]))
    def olc(s,a):
        q=s.p(); k=s.k(q); w,h=s.g("[w.innerWidth,w.innerHeight]"); T=[(t["id"],t["x"]*k,t["y"]*k,t["w"]*k,t["h"]*k) for t in q["targets"] if not t["id"].endswith("backdrop")]; X=[(t["s"],t["x"]*k,t["w"]*k,t["size"]*k) for t in q["texts"]]
        kotu=[f"hedef {i} {W:.0f}x{H:.0f}" for i,x,y,W,H in T if min(W,H)<(48 if s.TEL else 44 if i in ANA else 24)-.5]+[f"taşan {i}" for i,x,y,W,H in T if x<-1 or y<-1 or x+W>w+1 or y+H>h+1]+[f"yazı {t} {z:.1f}" for t,x,W,z in X if z<11.95]+[f"taşan yazı {t}" for t,x,W,z in X if x<-1 or x+W>w+1]
        c=next((t for t in T if t[0]=="portal-exit"),None)
        if c: kotu+=[f"ÇIKIŞ×{i}" for i,x,y,W,H in T if i!="portal-exit" and min(c[1]+c[3],x+W)-max(c[1],x)>1 and min(c[2]+c[4],y+H)-max(c[2],y)>1]
        ok(f"{s.ad} {a} [{w}x{h}]: yazı, hedef, taşma; ÇIKIŞ "+("var" if s.TEL else "yok (sayfa)"),(T or a=="mac" and not s.TEL) and not kotu and (a=="cikis-soru" or bool(c)==s.TEL),[kotu,c]); print("     ",s.ad,a,"en küçük yazı",round(min([z for *_,z in X] or [0]),1),"hedef",round(min([min(t[3:]) for t in T] or [0])),flush=True); s.shot(a)
rc=1
try:
    for _ in range(100):
        try: u=json.load(urllib.request.urlopen(f"http://127.0.0.1:{C}/json/version",timeout=1))["webSocketDebuggerUrl"]; break
        except Exception: time.sleep(.2)
    ws=websocket.create_connection(u,timeout=60,suppress_origin=True)
    A=O("A",1366,768,False); B=O("B",844,390,True); print("      menüler hazır",saat(),flush=True)
    A.bas("mode-2"); time.sleep(1); A.olc("oda-once"); A.bas("room-start")
    kod=A.bek(lambda:next((m[1] for x in A.yazi() if (m:=re.fullmatch(r"KOD: ([A-Z]{4})",x))),None),25,"oda kodu"); print("      ODA KODU",kod,saat(),flush=True)
    B.bas("mode-2"); time.sleep(1); B.olc("oda-once"); B.bas("room-join"); time.sleep(.5); B.olc("kod-tuslari")
    for h in kod: B.bas("key-"+h)
    B.bas("code-ok"); B.bek(lambda:any("2 oyuncu" in x for x in B.yazi()),25,"2 oyuncu"); print("      B katıldı",saat(),flush=True); A.olc("oda"); B.olc("oda"); ok("iki istemci aynı kodda, 2 oyuncu",any("2 oyuncu" in x for x in A.yazi()) and f"KOD: {kod}" in B.yazi(),[A.yazi(),B.yazi()])
    A.bas("room-start"); A.bek(lambda:A.ek()=="playing",70,"maç"); B.bek(lambda:B.ek()=="playing",70,"maç"); print("      maç başladı",saat(),flush=True); time.sleep(6)
    A.olc("mac"); B.olc("mac"); ok("ikisi de maçta, yol /u/7778",A.ek()==B.ek()=="playing" and all(any("/u/7778" in u for u in o.wss) for o in(A,B)),[A.ek(),B.ek(),A.wss,B.wss])
    B.bas("portal-exit"); ok("B: ÇIKIŞ önce sorar",B.var("exit-yes") and B.var("exit-no")); B.olc("cikis-soru"); B.bas("exit-yes"); time.sleep(1.5); ok("B: ÇIK → oyun kapandı",not B.ev("!!document.querySelector('#frame iframe')||document.body.classList.contains('is-full')")); B.shot("cikis-sonra"); print("      B çıktı",saat(),flush=True)
    time.sleep(8); ok("A: öbürü çıkınca maç sürüyor",A.ek()=="playing",A.ek()); A.shot("b-ciktiktan-sonra")
    for q in("keyDown","keyUp"): A.c("Input.dispatchKeyEvent",type=q,code="Escape",key="Escape",windowsVirtualKeyCode=27); time.sleep(.2)
    A.bas("pause-menu"); time.sleep(2); ok("A: ODADAN ÇIK → menü",A.ek()=="home",A.ek()); print("      A çıktı",saat(),flush=True)
    ok("JS hatası 0",not A.js+B.js,[A.js,B.js]); rc=1 if bad else 0
except Exception as e:
    print("DURDU",repr(e)[:500])
    for o in ses.values(): o.shot("hata"); print(o.ad,o.ek(),o.wss,o.js)
finally:
    try: os.killpg(pr.pid,9); pr.wait(10)
    except Exception: pass
    time.sleep(.4); shutil.rmtree(prof,ignore_errors=True)
print("SONUÇ","PASS" if rc==0 else "FAIL",round(time.time()-T0),"sn"); sys.exit(rc)
