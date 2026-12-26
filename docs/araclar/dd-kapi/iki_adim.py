TUM=['combination.b','dice.a','economy.a','escalation.a','escalation.b','transformation.a','synergy.a','synergy.b']; SAY={0:[],5:TUM[:5],6:TUM[:6],8:TUM,12:TUM+TUM[:4]}
VV={v[0]:v for v in V}; bad=top_=0
def den(k,ad,ek): 
    global bad,top_; top_+=1; bad+=not k; print("ok  " if k else "FAIL",ad,ek,flush=True)
KES="""(()=>{const m=document.querySelector('main.screen'),H=innerHeight,W=innerWidth,o=[]; for(const e of m.querySelectorAll('button,h1,h2,h3,p,li,span')){const r=e.getBoundingClientRect(); if(!r.width||!e.textContent.trim())continue; if(r.top<-.5||r.bottom>H+.5||r.left<-.5||r.right>W+.5)o.push((e.dataset.ui||e.tagName)+' '+Math.round(r.top)+'-'+Math.round(r.bottom))}
 const ic=[...document.querySelectorAll('#app *')].filter(e=>/(auto|scroll)/.test(getComputedStyle(e).overflowY)&&e.scrollHeight>e.clientHeight+1).map(e=>(e.className||e.tagName)+' '+e.scrollHeight+'/'+e.clientHeight); const b=m.querySelector('[data-ui=back]').getBoundingClientRect(); return {ic,kesik:o.slice(0,5),geri:[Math.round(b.top),Math.round(b.bottom)]}})()"""
PK["dir"]=PAKET
if "yardim" in sys.argv[2]:
  for ad in ("sahne-830x467","sahne-873x491","sahne-1003x564","buyuk-pencere","tamekran-1366x768","tel-667x320","tel-844x340"):
    call("Storage.clearDataForOrigin",origin=R,storageTypes="all"); sayfa(VV[ad]); ac(VV[ad])
    for dil in ("tr","en"):
        tap_g("[data-ui=settings]"); time.sleep(.6); tap_g(f"[data-ui=set][data-key=lang][data-value={dil}]"); time.sleep(.4); tap_g("[data-ui=back]"); time.sleep(.6); tap_g("[data-ui=help]"); time.sleep(1.1)
        r=g(KES); den(isinstance(r,dict) and not r["ic"] and not r["kesik"],f"yardım {ad} {dil} {g('[innerWidth,innerHeight]')}",r); shot(f"yardim-{ad}-{dil}"); tap_g("[data-ui=back]"); time.sleep(.5)
if "sonda" in sys.argv[2]:
  PK["dir"]=DEPO+"/src/build/dd2-web-qa"
  for ad in (sys.argv[3].split(",") if len(sys.argv)>3 else ("tel-667x320","tel-844x340","tel-844x390","sahne-830x467")):
    call("Storage.clearDataForOrigin",origin=R,storageTypes="all"); sayfa(VV[ad]); ev("localStorage.setItem('dd2.qa.fee','old')"); ac(VV[ad]); g("(__ui.port.newRun(4n),__ui.app.ctx='game',__ui.driveTo('RUN_END',0,20000))"); ilk={}
    for dil in ("tr","en"):
        g(f"(__ui.app.handle({{ui:'set',key:'lang',value:'{dil}'}}),true)")
        for k,L in SAY.items():
            r=g("(async()=>{const P=__ui.port,A=__ui.app; P.s={...P.run,masteries:"+json.dumps(L)+"}; A.ctx='game'; A.render(); await new Promise(r=>setTimeout(r,250)); const m=document.querySelector('main.runend'); if(!m) return null; const b=[...m.querySelectorAll('[data-ui=menu],[data-ui=new-run]')].map(e=>{const r=e.getBoundingClientRect(),t=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2); return [Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom),e.contains(t)]});"
              "const s=[...m.querySelectorAll('*'),m].filter(e=>/(auto|scroll)/.test(getComputedStyle(e).overflowY)&&e.scrollHeight>e.clientHeight+1); let son=null; if(s.length){const e=s[0]; e.scrollTop=1e5; await new Promise(r=>setTimeout(r,60)); const w=document.createRange(); w.selectNodeContents(e); const y=w.getBoundingClientRect().bottom,z=e.getBoundingClientRect().bottom; son=[Math.round(e.scrollTop+e.clientHeight),e.scrollHeight,Math.round(y),Math.round(z)]}"
              "return {b,mt:[m.scrollHeight,m.clientHeight],ic:s.map(e=>(e.className||e.tagName)+' '+e.scrollHeight+'/'+e.clientHeight),son,h:innerHeight}})()")
            if not isinstance(r,dict): den(False,f"run bitti {ad} {dil} {k}",r); continue
            ilk.setdefault("b",[x[1:4:2] for x in r["b"]]); B=r["b"]
            den(len(B)==2 and all(x[3]<=r["h"] and x[1]>=0 and x[4] for x in B) and [x[1:4:2] for x in B]==ilk["b"] and r["mt"][0]<=r["mt"][1]+1 and (not r["son"] or (abs(r["son"][0]-r["son"][1])<=1 and r["son"][2]<=r["son"][3]+1)),f"run bitti {ad} {dil} {k} ustalık",r)
            if k in(6,12): shot(f"sonda-{ad}-{dil}-{k}")
print("SONUÇ",top_-bad,"/",top_)
