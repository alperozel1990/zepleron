# İş emri: Ride or Die web paketi `106488e0` (31 Ara) — HAZIRLIK + KAPI. main'e ve canlıya ALMA.
Yayın sözünü Ride or Die şefi verir (Codex denetimi + bizim kapı, iki PASS). Kapsam yalnız WEB; Android uygulamasına ve oyun sunucularına dokunma.
Paket `~/projects/rod-surum-a/build/release/rideordie-play-106488e0.zip`, sha256 `e8823f876e82a24e67f7965924a7c02b06f57612951835fc613d65168a415145` (doğrulandı; dosyalar kökte). Canlı: `334e74cc` (sha256 `42952fba…6ed64`, `~/projects/rod-web-tapinak/build/release/`; canlı index.html ile aynı). Protokol aynı (5).
334e74cc'ye göre değişen: wasm/js, index.html, `ui.pack`, `ui-hud.pack`, `map-desert.pack`, yeni `dar.woff2` ve `licenses/`; ses dosyaları yalnız yeniden paketlenmiş (iki örneğin çözülmüş sesi aynı).
Yeni: patlama ve füze yağmuru, ÇÖL'de kum izi/toz, menü (Yol Tabelası), garajda tekerlekler, alçak pencere kuralları, "Yeni sürüm var" ekranı.
Önceki iş ve dersler: `gorev-rod-tapinak-web.md`. Ölçüm aracı: `araclar/rod-kapi/`. Standart: `web-cikis-dugmesi-standardi.md` §6.

## A) Hazırlık (Zepleron site uygulayıcı) — ağır ölçüm yapma
1. Güncel origin/main'den (`86036ca3`) dal `rod-106488e0` + ayrı worktree. `portal/games.json`: yalnız RoD `build_updated` (2026-12-31) + üretilen sayfalar. RoD sayfasında "tapınak/temple" geçmediğini doğrula (Mermer İplik'inkine dokunma). Sayfada sürüm notu alanı yok, yeni alan EKLEME; not commit iletisine: "Yeni patlamalar, ÇÖL'de kum izleri ve toz, yeni menü". arc-implement + arc-check. Dalı push et.
2. pr-stage: önce oradaki RoD + site dosyalarının yedeği; sonra paket + bu dalın sitesi (yeni `portal.js?v=297a3642` dahil). Klasör izinleri: dün yanlış izin stage'i 403'e düşürdü, sonunda RoD, D&D ve bir bulmaca sayfasının 200 verdiğini denetle. Yeni dosya türleri (`dar.woff2`, `licenses/`) doğru MIME ile geliyor mu; `portal/rod_play_install.py` bu paketi sorunsuz kuruyor mu (yerel kopyada dene)?
3. Geri dönüş: 334e74cc zip'i sunucuda duruyor mu (yalnız BAK; `/var/www/rod-rollback`, `/root/rod-t402`)? Yoksa yayın adımına "önce 334e74cc'yi koy" yaz. Yayın ve geri dönüş komutlarını buraya "Yayın" başlığıyla yaz (yayında önce paket sonra site; dönüşte önce site sonra paket; `git revert` komutu gerçek commit'le).
Rapor ≤8 satır: commit, stage adresi, paketin stage'de bayt bayt doğrulandığı, komutların yeri.

## B) Kapı ölçümü (Zepleron masaüstü layout) — A bitince şef ayrı iş açar. Kod, dal, main, canlı, stage içeriği DEĞİŞTİRME
Kanıt `/storage/emulated/0/Download/rod-yayin/106488e0/` (kareler + `sonuc.md`, her parça bitince yaz). Tek ağır iş: `kapi.sh` kilidi + `~/projects/puzzle-1/.tmp/agir.lock`. Aracın eski varsayılanları 334e74cc'ye göre: klasörü (`K=`) ver; yeni menüde sonda adları değiştiyse aracı düzelt, eşiği GEVŞETME.
1. **Masaüstü (TR, menü+maçta ayrıca EN):** portal çerçevesi 1000×564, 873×491, 830×467; Büyük pencere; 1920×1080 tam ekran. Ekranlar: menü, garaj, oda, ayarlar, maç, duraklat, sonuç. Kaydırma yok, yazı ≥12 CSS px, taşma/kırpılma yok, fare hedefi ≥24 (32 altı uyarı listesi), ana eylem + kabuk düğmeleri ≥44.
2. **Telefon/tablet:** 360×800 ve 412×915 (çevir ekranı), 740×360, 667×320, 844×390, 844×340, 915×412, 820×1180, 1180×820. ÇIKIŞ her ekranda (sonuç, çevir dahil) var, ≥48 dp, hiçbir şeye binmiyor, kırpılmıyor; maçta basınca soruyor; onayda `close` oyunu kapatıyor; site ×/ev görünmüyor; Android Geri soruyor; başka sayfaya gidip dönünce düğme çalışıyor. iPad'de Fullscreen API çağrısı 0.
   Bak: 334e74cc'de yükseklik <300 px iken ÇIKIŞ FÜZE'ye biniyordu (740×280 ile dene); geri sayım "PARK"a değiyordu. Oyuncunun kendi duraklatması portal `resume` ile kalkmıyor.
3. **ÇIKIŞ ve KÜÇÜLT'ün portal İÇİNDEKİ kareleri** (RoD masası ve Codex özellikle bekliyor): telefon kabuğunda ÇIKIŞ; masaüstü tam ekranında KÜÇÜLT; basmadan önce ve sonra. Adları `portal-cikis-*.jpg`, `portal-kucult-*.jpg`.
4. "Yeni sürüm var" YENİLE oyunun çerçevesini yeniden yüklüyor: portalda oyun çerçevesini `location.reload()` ile yükle, sonra ÇIKIŞ görünüyor ve çalışıyor mu?
5. **Gerçek Android telefon** (`mobile-worker`, `mwlock`; kurallar `gorev-telefon-olcum-30ara.md` başındaki gibi; Alper'in açık uygulamasını ele geçirme): Chrome ve Opera'da stage adresi: TEK OYUNCU kısa maç, patlama ve ÇÖL kum izi görünüyor, 30 sn sonra tam ekran sürüyor, uygulama değiştirip dönünce ilk dokunuşta geri geliyor, Android Geri soruyor, ÇIKIŞ çalışıyor, sayfa aşağı kaymıyor (Opera yatay, 5 açılış). Çevrimiçi maç stage'den bağlanmıyorsa UNKNOWN. iPhone/iPad UNKNOWN.
Kabul edilmiş (FAIL sayma): ÇÖL kare süresi ortanca 16,7 / p95 16,8–33,4 / en kötü 50,1 ms; 240–299 px yükseklikte menünün topluca küçülmesi.
Rapor: ekran × boy tablosu PASS/FAIL/UNKNOWN; her FAIL için ekran, boy, ölçü, kare yolu. FAIL çıkarsa ölçümü bitir, hepsini tek listede ver.

## Yayın (hazırlık T196; yalnız Ride or Die şefinin "yayınla" sözüyle; iki PASS şart)
Site commit'i `03b720ae` (dal `rod-106488e0`, taban `86036ca3`). Canlıdaki 334e74cc sunucuda hazır: `/root/rod-t402/rideordie-play-334e74cc.zip` (sha256 `42952fba…6ed64`, 31 Ara'da doğrulandı), açılmışı `/root/rod-t402/334e74cc`. Bu komutlar canlıda DENENMEDİ; kurulum ve geri dönüş yerel kopyada, kurulum stage'de denendi.

**0. Ön koşul:** `git -C ~/projects/zepleron-website fetch origin && git -C ~/projects/zepleron-website rev-parse origin/main` → `86036ca3…` olmalı. İlerlediyse DUR: dal güncellenir, denetçi farka bakar, aşağıdaki commit değişir.

**1. Paket (ÖNCE)**
```
ssh web 'mkdir -p /root/rod-106488e0'
scp ~/projects/rod-surum-a/build/release/rideordie-play-106488e0.zip web:/root/rod-106488e0/
git -C ~/projects/zepleron-website show 03b720ae:portal/rod_play_install.py | ssh web 'cat > /root/rod-106488e0/rod_play_install.py'
ssh web 'set -e; umask 022; cd /root/rod-106488e0
echo "e8823f876e82a24e67f7965924a7c02b06f57612951835fc613d65168a415145  rideordie-play-106488e0.zip" | sha256sum -c
echo "42952fba897bcdbfe8299a1017d8b476f7c87e891a009e4b2a1c75d001e6ed64  /root/rod-t402/rideordie-play-334e74cc.zip" | sha256sum -c
python3 -c "import zipfile; zipfile.ZipFile(\"rideordie-play-106488e0.zip\").extractall(\"pkt\")"
D=/var/www/zepleron/site/rideordie/play
python3 -I rod_play_install.py pkt --dest $D --dry-run
python3 -I rod_play_install.py pkt --dest $D --prev /var/www/rod-rollback/play.prev-334e74cc
chown -R www-data:www-data $D; head -c 30 $D/VERSION.json'
```
**2. Site (hemen SONRA)**
```
git -C ~/projects/zepleron-website push origin 03b720ae:main
ssh web /usr/local/bin/zepleron-autopull.sh
```
**3. Canlıda bak:** `/rideordie/play/VERSION.json` → 106488e0; `dar.woff2` 200 `font/woff2`; TR+EN sayfada 31 Aralık 2026; ÇEVRİMİÇİ maç başlıyor; ÇIKIŞ çalışıyor; konsol hatası 0.

### Geri dönüş (ÖNCE site, SONRA paket)
```
W=~/projects/zepleron-website-rodgeri
git -C ~/projects/zepleron-website fetch origin && git -C ~/projects/zepleron-website worktree add $W -b rod-geri origin/main
git -C $W revert --no-edit 03b720ae && git -C $W push origin rod-geri:main
ssh web /usr/local/bin/zepleron-autopull.sh
ssh web 'set -e; umask 022; D=/var/www/zepleron/site/rideordie/play
python3 -I /root/rod-106488e0/rod_play_install.py /root/rod-t402/334e74cc --dest $D
chown -R www-data:www-data $D; head -c 30 $D/VERSION.json'
```

### Stage'i eski haline alma (gerekirse; denenmedi)
```
ssh games 'cd ~/games/pr-stage && umask 022 && tar --no-overwrite-dir -xf yedek-t196/onceki-site.tar && python3 -I yedek-t196/rod_play_install.py yedek-t196/play.prev --dest site/rideordie/play'
```
DÜZELTME (1 Oca): bu komutun paket kısmı ÇALIŞMAZ (`play.prev` eksik dosyalı, kurucu reddediyor). Yerine `rideordie-play-334e74cc.zip` açılıp kurulur.

## Durum (31 Ara): KAPI PASS, "yayınla" bekleniyor
Ölçüm T197 + site denetçisi PASS (`106488e0` + site `03b720ae`), Codex kod denetimi PASS (RoD masası). Engel olmayan: paket inerken yenilemede main.js:25 TypeError (canlıda da var), PARK'ta kamera araca yapışması (1 kez), fırtına uyarısı iki satırı bitişik, 740×280'de ÇIKIŞ 46 dp. Yayından hemen sonra canlıda ÇEVRİMİÇİ maç denenecek.

## YAYINDA (31 Ara 2026, 14:02)
Paket `106488e0` + site main `03b720ae` (önceki `86036ca3`). Geri dönüş yukarıdaki bölümde; önceki paket ayrıca `web:/var/www/rod-rollback/play.prev-334e74cc` (README/nginx örneği eksik olduğundan geri kurulum zip açılımından: `/root/rod-t402/334e74cc`).
Canlı kontrol PASS (başsız): hızlı maç 1366×768 tam ekran 16/16, telefon boyu PARK+ÇÖL 16/16, iki istemci aynı odada (`araclar/rod-kapi/oda_canli.py`), JS hatası 0. Kanıt `/storage/emulated/0/Download/rod-yayin/canli-106488e0/`.
UNKNOWN: gerçek telefonda canlı adres (stage'de ölçüldü), iPhone/iPad, ses.
