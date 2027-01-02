#  name, W,H, touch, mode, ipad, beklenen çevirme
for v,c in ((("dik-820x1180-dokun-ipad",820,1180,1,"phone",1),True),(("dik-820x1180-dokun-android",820,1180,1,"phone",0),True),(("dik-768x1024-dokun-ipad",768,1024,1,"phone",1),True),(("dik-768x1024-dokun-android",768,1024,1,"phone",0),True),(("dik-390x844-dokun-ipad",390,844,1,"phone",1),True),(("dik-768x1024-fare",768,1024,0,"page",0),False),(("dik-768x1024-fare-tamekran",768,1024,0,"fs",0),False)):
    call("Storage.clearDataForOrigin",origin=R,storageTypes="all"); log.clear(); sayfa(v); ac(v); f=v[0]
    c2=g("getComputedStyle(document.getElementById('dd2-rotate')).display!=='none'"); ex=g(EXIT)
    print("ok  " if c2==c else "FAIL",f,"çevirme ekranı" if c2 else "oyun","çıkış",ex,"site düğmesi",ev(TABS),"iframe",g("[innerWidth,innerHeight]"),"fsSay",ev("window.fsSay||0"),"yazı",json.loads(g(json.load(open(D+"/ekran.json"))["DUMP"]))["texts"] and round(min(t["size"] for t in json.loads(g(json.load(open(D+"/ekran.json"))["DUMP"]))["texts"]),1),flush=True); shot("yon-"+f)
    if v[4]=="page": print("ok  " if tap_g("[data-ui=new-run]") and bekle(lambda: g("!!document.querySelector('[data-act=advance]')"),5) else "FAIL",f,"oynanıyor"); shot("yon-"+f+"-oyun"); tap_el("#bar-close")
    else: tap_g("#dd2-exit")
    print("ok  " if bekle(lambda: ev("!"+FS+"&&!"+FULL+("" if v[4]=="fs" else "&&!"+OPEN)),6) else "FAIL",f,"çıkış çalışır",[l for l in log if "/api/" not in l and "vibrate" not in l],flush=True)
