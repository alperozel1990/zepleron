# The RELEASE package in the real portal page: every screen x view x language, release turn fee, real taps + saves from uret.
# usage: kabuk.py tara <view,...> [tr,en]   FAIL = gate fault, NOT = known/expected scrolling (named), UNKNOWN = not reached
E=json.load(open(D+"/ekran.json")); KY=json.load(open(D+"/kayitlar.json")); VV={v[0]:v for v in V}; DILLER=(sys.argv[3] if len(sys.argv)>3 else "tr,en").split(",")
SAY="""(async()=>{await document.fonts.ready; await new Promise(r=>setTimeout(r,150)); const W=innerWidth,o={yatay:[],dikey:[],tasan:[]},nm=e=>(e.className||e.tagName).toString().slice(0,40);
 const gz=e=>{const c=getComputedStyle(e),r=e.getBoundingClientRect(); return c.display!=='none'&&c.visibility!=='hidden'&&r.width>0&&r.height>0};
 for(const e of [document.scrollingElement,document.body,...document.querySelectorAll('#app,#app *')]){ if(!gz(e))continue; const c=getComputedStyle(e),kok=e===document.scrollingElement||e===document.body;
  if(e.scrollWidth>e.clientWidth+1&&e.clientWidth>0&&(kok||/(auto|scroll)/.test(c.overflowX))) o.yatay.push([nm(e),e.scrollWidth,e.clientWidth,[...e.querySelectorAll('*')].filter(x=>x.scrollWidth>x.clientWidth+1&&x.clientWidth>0).map(x=>x.textContent.trim().slice(0,30)).filter(Boolean).slice(-2)]);
  if(e.scrollHeight>e.clientHeight+2&&e.clientHeight>0&&(kok||/(auto|scroll)/.test(c.overflowY))) o.dikey.push([nm(e),e.scrollHeight,e.clientHeight]);}
 for(const e of document.querySelectorAll('#app button,#app .offer,#app .panel,#app h1,#app p,#app li')){ if(!gz(e)||e.closest('[aria-hidden=true]'))continue; const r=e.getBoundingClientRect(); if(r.right>W+1||r.left<-1) o.tasan.push([nm(e),Math.round(r.left),Math.round(r.right),W]);}
 const ex=document.getElementById('dd2-exit'),k=ex&&!ex.hidden?ex.getBoundingClientRect():null; o.cikis=k?[k.x,k.y,k.width,k.height]:null; o.bin=k?[...document.querySelectorAll('#app button,#app .card')].filter(gz).map(b=>[b.dataset.ui||nm(b),b.getBoundingClientRect()]).filter(([n,r])=>Math.min(k.right,r.right)-Math.max(k.left,r.left)>0&&Math.min(k.bottom,r.bottom)-Math.max(k.top,r.top)>0).map(x=>x[0]):[]; const q=document.getElementById('dd2-rotate'); o.cevir=!!q&&getComputedStyle(q).display!=='none'; return o})()"""
FZ={"06-brief":"!!document.querySelector('[data-act=advance],[data-ui=brief-deck]')"}
def yukle(kay):   # save into the release package, reload only the game frame, press Continue
    ev("localStorage.setItem('dd2.save',%s)"%json.dumps(kay)); g("(window.__eski=1)"); ev("document.querySelector('#frame iframe').contentWindow.location.reload()")
    return bekle(lambda: g("!window.__eski&&!!document.querySelector('[data-ui=continue]')"),12) and tap_g("[data-ui=continue]") and bekle(lambda: g("!document.querySelector('[data-ui=continue]')"),5)
def olc(v,dil,s,vardi):
    ad=f"{dil}-{v[0]}-{s}"
    if not vardi: print("UNKNOWN",ad,"ekrana ulaşılamadı"); son.append({"ad":ad,"durum":"UNKNOWN"}); return
    time.sleep(1.7 if s=="10-result" else .9); o=g(SAY); f=g(E["CHECK"]); d=json.loads(g(E["DUMP"])or"{}"); shot("tara-"+ad); F=[]; N=[]
    if not isinstance(o,dict) or not isinstance(f,list): print("FAIL",ad,"ölçüm hatası",str(o)[:200],str(f)[:200]); son.append({"ad":ad,"durum":"FAIL"}); return
    pen=g("(()=>{const q=[...document.querySelectorAll('.sheet-bg')].pop(); if(!q) return null; return {ust:[...document.querySelectorAll('#app button,#app [data-card],#app .card')].filter(e=>!q.contains(e)).filter(e=>{const z=e.getBoundingClientRect(); return z.width>0&&[[.5,.5],[.1,.5],[.9,.5],[.5,.1],[.5,.9]].some(([a,b])=>{const t=document.elementFromPoint(z.x+z.width*a,z.y+z.height*b); return t&&e.contains(t)})}).map(e=>e.dataset.ui||e.className).slice(0,5),ic:[...q.querySelectorAll('button,[data-ui]')].map(e=>{const z=e.getBoundingClientRect(); return [z.x,z.y]})}})()")
    if pen:   # open dialog: only its own buttons are targets, once it is proven that nothing behind it can be hit (5 points each)
        if pen["ust"]: F.append(("pencere arkası tıklanabilir",pen["ust"]))
        else: d["targets"]=[t for t in d.get("targets",[]) if t["id"].startswith("dd2-exit") or any(abs(t["x"]-x)<1 and abs(t["y"]-y)<1 for x,y in pen["ic"])]
    ince=not v[3]; yz=min([t["size"] for t in d.get("texts",[])]or[0]); hd=min([(min(t["w"],t["h"]),t["id"]) for t in d.get("targets",[])]or[(99,"")])
    if o["yatay"]: F.append(("yatay taşma",o["yatay"][:2]))
    if o["tasan"]: F.append(("ekran dışı",o["tasan"][:3]))
    for x in o["dikey"]:
        kucuk=v[0]=="tel-667x320" and s in("03-help","17-run-end"); (N if "catalog" in x[0] or kucuk else F).append(("dikey kaydırma",x))
    for x in f:
        if x["level"]=="FAIL" and not(ince and x["rule"]=="target<48"): (N if v[0]=="tel-667x320" and s=="17-run-end" and x["rule"]=="below-fold-in-scroll" else F).append((x["rule"],x["at"][:60],x.get("detail","")[:60]))
    if yz<12: F.append(("yazı <12",yz))
    if hd[0]<(24 if ince else 47.5): F.append(("hedef",hd))
    if o["bin"]: F.append(("çıkışa binme",o["bin"][:3]))
    if v[4]!="page" and v[4]!="bp" and (not o["cikis"] or min(o["cikis"][2:])<48): F.append(("çıkış yok/küçük",o["cikis"]))
    if o["cevir"]!=("dik" in v[0]): F.append(("çevirme ekranı",o["cevir"]))
    json.dump({"screen":f"{v[0]}-{s}-{dil}","state":"default","platform":"web","viewport":{"w":g("innerWidth"),"h":g("innerHeight")},"scale":1,"insets":dict(top=0,right=0,bottom=0,left=0),"dpr":1,"t":0,**d},open(f"{K}/tara-uiq-{ad}.json","w"))
    son.append({"ad":ad,"durum":"FAIL" if F else "ok","fail":F,"not":N,"yazi":round(yz,1),"hedef":hd}); print("FAIL" if F else "ok  ",ad,"yazı",round(yz,1),"hedef",round(hd[0],1),F or "",("NOT",N) if N else "",flush=True)
for ad in sys.argv[2].split(","):
  v=VV[ad]
  for dil in DILLER:
    son=[]; log.clear(); dis.clear(); call("Storage.clearDataForOrigin",origin=R,storageTypes="all"); sayfa(v); ac(v); t0=time.time(); dik="dik" in ad
    assert not g("'__ui' in window"),"QA derlemesi, yayın paketi değil"
    if dik:   # upright: the rotate note covers the game (language: the device's); table: sat down in landscape, then turned upright
        boy=lambda w,h: (call("Emulation.setDeviceMetricsOverride",width=w,height=h,deviceScaleFactor=1,mobile=True),time.sleep(.6))
        olc(v,dil,"01-menu",True); boy(v[2],v[1]); var=yukle(KY["08-table"]["kayit"]); boy(v[1],v[2]); olc(v,dil,"08-table",var)
    else:
        tap_g("[data-ui=settings]"); time.sleep(.5); tap_g(f"[data-ui=set][data-key=lang][data-value={dil}]"); time.sleep(.3); dl=g("document.documentElement.lang"); olc(v,dil,"02-settings",dl==dil or dl); tap_g("[data-ui=back]"); time.sleep(.5); olc(v,dil,"01-menu",bool(g("!!document.querySelector('[data-ui=new-run]')")))
        tap_g("[data-ui=help]"); time.sleep(.5); olc(v,dil,"03-help",bool(g("!!document.querySelector('[data-ui=tab-help]')"))); tap_g("[data-ui=back]"); time.sleep(.4); tap_g("[data-ui=catalog]"); time.sleep(.5); olc(v,dil,"04-catalog",bool(g("!!document.querySelector('.grid.catalog')")))
        for s,k in KY.items():
            var=yukle(k["kayit"]); olc(v,dil,s,var)
            if s=="08-table": tap_g("[data-ui=pause]"); time.sleep(.5); olc(v,dil,"15-pause",bool(g("!!document.querySelector('.sheet-bg [data-ui=menu]')")))
            if s=="10-result":   # this save is a lost table: Continue leads to the real run end
                for _ in range(4):
                    if g("!!document.querySelector('main.runend')"): break
                    tap_g("[data-act=advance]"); time.sleep(.9)
                olc(v,dil,"17-run-end",bool(g("!!document.querySelector('main.runend')")))
    h=[l for l in log if "/api/" not in l and "vibrate" not in l]
    if h or dis: son.append({"ad":f"{dil}-{ad}-hata","durum":"FAIL","fail":[h[:5],sorted(dis)[:5]]}); print("FAIL",ad,dil,"konsol/dış istek",h[:3],sorted(dis)[:3])
    json.dump(son,open(f"{K}/tara-{dil}-{ad}.json","w"),ensure_ascii=False,indent=1); print("  --",ad,dil,round(time.time()-t0,1),"sn",flush=True)
