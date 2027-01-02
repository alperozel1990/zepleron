son=[]
def ok(a,k,ek=""):
    son.append([a,bool(k),str(ek)[:300]]); print("ok  " if k else "FAIL",a,ek if not k else "",flush=True)
VV={v[0]:v for v in V}; GR=sys.argv[2].split(",")
LS="JSON.stringify(Object.fromEntries(Object.keys(localStorage).filter(k=>k.startsWith('dd2')).sort().map(k=>[k,localStorage[k]])))"
YAZI="document.getElementById('app').innerText.replace(/\\s+/g,' ').slice(0,600)"
SUR="(document.body.innerText.match(/(Version|Sürüm)[^\\n]*/)||[''])[0]"
def oyna(nn):   # presses what moves the run on, with real taps
    b=[]
    for _ in range(nn):
        for s in ("[data-ui=confirm-yes]","[data-act=escalate]","[data-act=play]","[data-act=end-turn]","[data-act=advance]","[data-ui=market-continue]","[data-ui=continue]","[data-ui=new-run]"):
            if tap_g(s): b.append(s[9:-1]); break
        time.sleep(.9)
    return b
def temiz(): call("Storage.clearDataForOrigin",origin=R,storageTypes="all"); log.clear(); dis.clear()
def hatalar(): return [l for l in log if "/api/" not in l and "vibrate" not in l]
if "kayit" in GR:
    for ad in ("tel-844x390","sahne-873x491"):
        v=VV[ad]; nn="eski kayıt "+ad+": "; temiz(); PK["dir"]=DEPO+"/eski/site/dicedecks/play"; sayfa(v); ac(v); es=g(SUR)
        tap_g("[data-ui=settings]"); time.sleep(.7); a=g("[...document.querySelectorAll('[data-ui=set]')].map(e=>[e.dataset.key,e.dataset.value])"); tap_g("[data-ui=set][data-key=speed]:last-of-type"); tap_g("[data-ui=set][data-key=lang][data-value=tr]"); time.sleep(.5); tap_g("[data-ui=back]"); time.sleep(.7)
        b=oyna(14); time.sleep(1.5); e=json.loads(ev(LS)); y=g(YAZI); shot("kayit-eski-"+ad); print("   ",es,b,{k:len(x) for k,x in e.items()},"IDB",ev("indexedDB.databases().then(d=>d.map(x=>x.name))"))
        PK["dir"]=PAKET; sayfa(v); ac(v); ys=g(SUR); s=json.loads(ev(LS))
        ok(nn+"sürüm değişti",es!=ys and os.environ["SURUM"] in str(ys),[es,ys]); ok(nn+"ayarlar aynı",json.loads(e["dd2.settings"])==json.loads(s["dd2.settings"]),[e.get("dd2.settings"),s.get("dd2.settings")])
        ok(nn+"Devam et var, bozuk kayıt uyarısı yok",g("!!document.querySelector('[data-ui=continue]')") and "açılamıyor" not in str(g(YAZI)) and "cannot be opened" not in str(g(YAZI)),g(YAZI)); shot("kayit-menu-"+ad)
        tap_g("[data-ui=continue]"); time.sleep(1.8); y2=g(YAZI); shot("kayit-yeni-"+ad)
        ra,rb=re.findall(r"\d+",y),re.findall(r"\d+",y2); ok(nn+"aynı masa, aynı sayılar",ra[:8]==rb[:8],[y[:200],y2[:200]]); b=oyna(3); ok(nn+"oyun sürüyor",len(b)==3,b); ok(nn+"hata yok",not hatalar(),hatalar())
PK["dir"]=PAKET
if "cikis" in GR:
    for ad in ("tel-915x412","tel-844x340","tel-667x320","ipad-1180x820","ipad-1366x1024","dik-360x800","dik-412x915","ipad-dik-820x1180"):
        v=VV[ad]; dik="dik" in ad; ip=v[5]; nn=ad+": "; temiz(); sayfa(v); tap_el("[data-play]"); bekle(lambda: g(EXIT))
        ok(nn+"kabuk; site ×/ev yok; oyunun çıkışı var",ev(FULL) and not ev(TABS) and g(EXIT),[ev(FULL),ev(TABS),g(EXIT)]); ok(nn+("tam ekran API 0" if ip else "API tam ekran"),(ev("window.fsSay||0")==0 and not ev(FS)) if ip else ev(FS),ev("window.fsSay"))
        c=g("(e=>getComputedStyle(e).display!=='none')(document.getElementById('dd2-rotate'))"); ok(nn+("çevirme ekranı var" if dik else "çevirme ekranı yok"),c==dik)
        ok(nn+"çıkış en üstte, ≥48",g("(b=>{const r=b.getBoundingClientRect(),t=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2); return r.width>=48&&r.height>=48&&b.contains(t)})(document.getElementById('dd2-exit'))")); shot("cikis-"+ad)
        if dik:
            call("Emulation.setDeviceMetricsOverride",width=v[2],height=v[1],deviceScaleFactor=1,mobile=True); time.sleep(.8); ok(nn+"yan çevirince oyun",g("getComputedStyle(document.getElementById('dd2-rotate')).display")=="none" and g(EXIT)); shot("cevrildi-"+ad)
            call("Emulation.setDeviceMetricsOverride",width=v[1],height=v[2],deviceScaleFactor=1,mobile=True); time.sleep(.8)
        else:
            b=oyna(3); ok(nn+"oyun içinde çıkış var, site düğmesi yok",g(EXIT) and not ev(TABS),b); shot("oyunda-"+ad)
            g("(()=>{window.__o=[]; for(const t of ['dd2-pause','dd2-resume']) addEventListener(t,()=>__o.push(t))})()")
            ev("history.back()"); ok(nn+"Geri → soru, oyun durdu",bekle(lambda: ev("document.getElementById('cikis').open")) and bekle(lambda: g("__o.join()")=="dd2-pause"),g("__o")); shot("soru-"+ad)
            tap_el('[data-cikis="kal"]'); ok(nn+"Kal → sürüyor",bekle(lambda: g("__o.join()")=="dd2-pause,dd2-resume") and ev(OPEN),g("__o"))
        tap_g("#dd2-exit"); ok(nn+"çıkışa bas → kapanır, sayfa normal",bekle(lambda: ev(f"!{OPEN}&&!{FULL}&&!{FS}"),6)); ok(nn+"adres aynı",ev("location.pathname")=="/oyun/dicedecks/")
        if not dik: time.sleep(.5); tap_el("[data-play]"); ok(nn+"yeniden aç → Devam et (ilerleme durur)",bekle(lambda: g("!!document.querySelector('[data-ui=continue]')")))
        ok(nn+"hata / dış istek yok",not hatalar() and not dis,[hatalar(),dis])
if "masa" in GR:
    for ad in ("tamekran-1366x768","tamekran-1920x1080","sahne-873x491"):
        v=VV[ad]; nn=ad+": "; temiz(); sayfa(v); ac(v); oyna(3); fs=v[4]=="fs"
        ok(nn+("oyunun çıkışı var, site düğmesi yok" if fs else "çıkış düğmesi yok"),(bool(g(EXIT))==fs) and not ev(TABS),[g(EXIT),ev(TABS)]); shot("masa-"+ad)
        if fs: y=g(YAZI); tap_g("#dd2-exit"); ok(nn+"basınca yalnız tam ekrandan çıkar, oyun açık",bekle(lambda: ev("!"+FS)) and ev(OPEN) and bekle(lambda: g(EXIT) is None)); time.sleep(.5); ok(nn+"masa aynı",re.findall(r"\d+",y)[:6]==re.findall(r"\d+",g(YAZI))[:6])
        ok(nn+"hata / dış istek yok",not hatalar() and not dis,[hatalar(),dis])
if "geri" in GR:
    v=VV["tel-844x390"]; nn="gerçek geri dönüş: "; temiz(); sayfa(v); tap_el("[data-play]"); bekle(lambda: g(EXIT)); oyna(3); ev("document.exitFullscreen().catch(()=>{})"); time.sleep(.6); ev("window.iz=1; window.kal=null; addEventListener('pageshow',e=>window.kal=e.persisted)")
    ev("location.href='/gizlilik/'"); bekle(lambda: ev("location.pathname==='/gizlilik/'&&document.readyState==='complete'")); h=call("Page.getNavigationHistory"); call("Page.navigateToHistoryEntry",entryId=h["entries"][h["currentIndex"]-1]["id"]); time.sleep(1.5)
    ok(nn+"önbellekten döndü, oyun açık",ev("window.iz===1&&window.kal===true") and ev(OPEN),ev("[window.iz,window.kal]")); ok(nn+"site düğmesi yok, oyunun çıkışı var",not ev(TABS) and g(EXIT)); tap_g("#dd2-exit"); ok(nn+"çıkış çalışır",bekle(lambda: ev("!"+OPEN)))
json.dump(son,open(K+"/akis-"+"_".join(GR)+".json","w"),ensure_ascii=False,indent=0); print("SONUÇ",sum(x[1] for x in son),"/",len(son))
