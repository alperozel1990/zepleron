# İş emri: Ride or Die web paketi `643ea7df` (1 Oca 2027) — HAZIRLIK + KAPI. main'e ve canlıya ALMA.
Yayın sözünü Ride or Die (RoD) şefi verir; şart: bizim kapı PASS + Codex PASS (var) + oyun sunucusu provası (T475, RoD masası) bitmiş olması. Dayanak: sahip 1 Oca 08:50 "Onaylıyorum devreye alın", yalnız bu commit. Kapsam yalnız WEB; oyun sunucusuna, lobiye, Android uygulamasına dokunma. Modal YOK; PC'de tarayıcı açma.
Paket `~/projects/rod-nesne-cila/build/release/rideordie-play-643ea7df.zip`, sha256 `d37a25bf4dbdd07d04fe7f6f0995aabfb9d8ae063f23c7299c85c0b55b36d9ab` (doğrulandı; kökte). Canlı `106488e0`, site main `03b720ae`. **Protokol 5 → 8.** Fark: `~/.cache/rodmsg/t474/rapor/dosya_farki.md` (yeni `old.js`; çıkan `map-desert_props.pack`, `map-tumbleweed.pack`).
Değişen: çöl (kırılan kaktüs, devrilen direk, çarpılan kayalar), çarpışmalar, kamera; fırtına uyarısı ayrı plakalarda, 160–239 px yükseklikte tek satır + küçük pusula; "Bazı dosyalar inmedi. Sayfayı yenile." ve "Bu tarayıcı oyunu açamıyor…" yazıları; tuval saydamsız. Menü, garaj, düğme yerleri aynı.
Önceki iş, düzen ve kabul edilenler: `gorev-rod-106488e0.md`. Standart: `web-cikis-dugmesi-standardi.md` §6. Araç: `araclar/rod-kapi/`.
**YASAK (RoD şefi, 1 Oca 10:3x): stage'deki RoD paketinde ÇEVRİMİÇİ maç DENENMEZ** (HIZLI MAÇ, ODA KUR, KODLA KATIL) — RoD şefi yazılı "sunucu hazır, 5 ve 8 yan yana açık" diyene kadar. Canlı lobi sürümleri ayırmıyor, gerçek oyuncuyla bozuk maç başlatabilir. ODA ekranını açıp bakmak serbest. Başsız ölçümde oyun sunucuları kapalı kalır (`CANLI=` verilmez). Çevrimiçi denemeyi RoD şefi ayrıca ister; denetçi hükmü ondan sonra kesinleşir.

## A) Hazırlık (Zepleron site uygulayıcı) — ağır ölçüm yapma, yaklaşık 30 dk
1. Güncel origin/main'den (`03b720ae`) dal `rod-643ea7df` + ayrı worktree. `portal/games.json`: yalnız RoD `build_updated` 2027-01-01 + üretilen iki sayfa. "Zepleron girişi" ve "tapınak" YAZMA. arc-implement + arc-check, dalı push et.
2. pr-stage: RoD oyun klasörü + site dosyalarının yedeği; sonra paket + dalın sitesi. Çıkan iki paket dosyası stage'de KALMAMIŞ olmalı. Bayt bayt HTTP denetimi; `old.js` 200 `text/javascript`, aynı CSP ile; canlının nginx ayarı da aynısını verecek mi (yalnız OKU)? RoD, D&D ve bir bulmaca sayfası 200.
3. Geri dönüş paketi sunucuda duruyor: `web:/root/rod-106488e0/` (zip + açılmış `pkt`); sha256 doğrula. Yayın ve geri dönüş komutlarını bu dosyaya "Yayın" başlığıyla yaz; 0. ön koşula ekle: RoD şefinin yazılı "sunucu hazır, 5 ve 8 yan yana açık" sözü. Dönüşü yerel kopyada dene (643ea7df → 106488e0; yeni gelen dosyalar siliniyor, çıkanlar geri geliyor mu).
Rapor ≤8 satır.

## B) Kapı ölçümü (Zepleron masaüstü layout) — A bitince şef ayrı iş açar. Yalnız ölç
Kanıt `/storage/emulated/0/Download/rod-yayin/643ea7df/` (kareler + `sonuc.md`, her parça bitince yaz). Kilitler ve ÇEVRE dünkü gibi. Koşuları ayrı arka plan işi yap (`job run`), bir turda 1 saati aşma. Eşiği GEVŞETME.
1. **Masaüstü ve telefon/tablet tablosu dünkü bölüm B 1–4'ün AYNISI** (1000×564, 873×491, 830×467, Büyük pencere, 1920×1080; 360×800, 412×915, 740×360, 667×320, 844×390, 844×340, 915×412, 820×1180, 1180×820; ÇIKIŞ standardı; portal içi ÇIKIŞ/KÜÇÜLT kareleri; çerçeve yenileme).
2. **Dünkü bulgular:** (a) 740×280'de ÇIKIŞ 46 dp idi: şimdi kaç? (b) paketler inerken çerçeve yenilenince main.js TypeError: gitti mi? (c) PARK'ta araç duvarda dik kalınca kamera: birkaç kez duvara sür, araca yapışıyor mu? (d) fırtına uyarısı: 830×467, 844×390, 667×320, 740×280 ve 740×200'de karesi; satırlar ayrı, yazı ≥12, düğmelere binmiyor.
3. **Yeni hata yazıları (portal çerçevesinde):** normal açılışların HİÇBİRİNDE "Bu tarayıcı oyunu açamıyor" ya da "Bazı dosyalar inmedi" görünmemeli (yenileme ve yavaş ağ dahil; otomatik denetim ekle). Ters yönde: bir `.pack` isteğini engelleyince "Bazı dosyalar inmedi" çıkıyor, okunuyor ve oyuncu çıkabiliyor (telefon kabuğunda ÇIKIŞ ya da site düğmesi); main.js yerine bozuk sözdizimi verilince "açamıyor" çıkıyor.
4. ÇÖL'de kısa maç: kaktüs/direk/kaya çarpması, eksik doku ya da 404 yok (eski `map-desert_props`, `map-tumbleweed` istenmiyor). PARK ve BUZUL da birer kısa maç.
5. Çevrimiçi: RoD şefi deneme yolunu yazana kadar UNKNOWN; oyun sunucuları ölçümde kapalı kalsın.
6. **Gerçek Android telefon: BU BÖLÜM C'DE, başka uzmanda (T479, 1 Oca 09:20). Layout uzmanı YAPMAZ**, telefona dokunmaz; raporuna "telefon: C" yazar.
Kabul edilmiş: ÇÖL kare süresi, 240–299 px'te menünün küçülmesi.
Rapor: ekran × boy tablosu + dünkü bulguların şimdiki hali + tek FAIL listesi.

## Yayın (hazırlık T199; yalnız RoD şefinin "yayınla" sözüyle)
Site commit'i `7ddf5e90` (dal `rod-643ea7df`, taban `03b720ae`). Bu komutlar canlıda DENENMEDİ; kurulum stage'de, kurulum + geri dönüş yerel kopyada denendi.

**0. Ön koşullar (biri eksikse DUR)**
- RoD şefinin yazılı sözü: "sunucu hazır, protokol 5 ve 8 yan yana açık". 5 açık kalmalı: sekmesi açık oyuncular ve geri dönüş paketi 5 kullanıyor.
- Kapı PASS + Codex PASS.
- `git -C ~/projects/zepleron-website fetch origin && git -C ~/projects/zepleron-website rev-parse origin/main` → `03b720ae…`. İlerlediyse dal güncellenir, denetçi farka bakar, aşağıdaki commit değişir.

**1. Paket (ÖNCE)**
```
ssh web 'mkdir -p /root/rod-643ea7df'
scp ~/projects/rod-nesne-cila/build/release/rideordie-play-643ea7df.zip web:/root/rod-643ea7df/
git -C ~/projects/zepleron-website show 7ddf5e90:portal/rod_play_install.py | ssh web 'cat > /root/rod-643ea7df/rod_play_install.py'
ssh web 'set -e; umask 022; cd /root/rod-643ea7df
echo "d37a25bf4dbdd07d04fe7f6f0995aabfb9d8ae063f23c7299c85c0b55b36d9ab  rideordie-play-643ea7df.zip" | sha256sum -c
echo "e8823f876e82a24e67f7965924a7c02b06f57612951835fc613d65168a415145  /root/rod-106488e0/rideordie-play-106488e0.zip" | sha256sum -c
python3 -c "import zipfile; zipfile.ZipFile(\"rideordie-play-643ea7df.zip\").extractall(\"pkt\")"
D=/var/www/zepleron/site/rideordie/play
python3 -I rod_play_install.py pkt --dest $D --dry-run
python3 -I rod_play_install.py pkt --dest $D --prev /var/www/rod-rollback/play.prev-106488e0
chown -R www-data:www-data $D; head -c 30 $D/VERSION.json'
```
**2. Site (hemen SONRA)**
```
git -C ~/projects/zepleron-website push origin 7ddf5e90:main
ssh web /usr/local/bin/zepleron-autopull.sh
```
**3. Canlıda bak:** VERSION.json → 643ea7df; `old.js` 200; `assets/map-desert_props.pack` ve `assets/map-tumbleweed.pack` 404; TR+EN sayfada 1 Ocak 2027; ÇEVRİMİÇİ maç başlıyor; ÇIKIŞ çalışıyor; konsol hatası 0.

### Geri dönüş (ÖNCE site, SONRA paket)
```
W=~/projects/zepleron-website-rodgeri
git -C ~/projects/zepleron-website fetch origin && git -C ~/projects/zepleron-website worktree add $W -b rod-geri-643 origin/main
git -C $W revert --no-edit 7ddf5e90 && git -C $W push origin rod-geri-643:main
ssh web /usr/local/bin/zepleron-autopull.sh
ssh web 'set -e; umask 022; D=/var/www/zepleron/site/rideordie/play
python3 -I /root/rod-106488e0/rod_play_install.py /root/rod-106488e0/pkt --dest $D
chown -R www-data:www-data $D; head -c 30 $D/VERSION.json'
```

### Stage'i eski haline alma (gerekirse; denenmedi)
```
ssh games 'cd ~/games/pr-stage && umask 022 && tar --no-overwrite-dir -xf yedek-t199/onceki-site.tar && python3 -I yedek-t199/rod_play_install.py yedek-t196/pkt --dest site/rideordie/play'
```
`yedek-t196/pkt` = açılmış tam 106488e0 paketi. `play.prev` ile OLMAZ: README/nginx örneği eksik, kurucu reddediyor.

## C) Gerçek telefon (Zepleron site uygulayıcı; adb 09:20'de AÇIK, kapanabilir: en önemli madde önce)
`mobile-worker` skill'i. Yalnız ölç. Adres stage `/oyun/rideordie/`. Kanıt `/storage/emulated/0/Download/rod-yayin/643ea7df/telefon/` (`sonuc.md`, her maddeden sonra yaz; B'nin `sonuc.md`'sine yazma).
Telefonu ROD Görsel masası da kullanıyor: `mwlock al "zepleron/rod-telefon" 300`, **en çok 10 dakikalık parça**, sonra `mwlock birak` ve en az 1 dk ara. Aynı parçada `flock -w 900 ~/.cache/moto-agir.lock` tut (başsız ölçüm dursun; kare süresi ve uygulama değiştirme temiz olsun), parça bitince bırak; çalışan koşuyu öldürme. Alper'in açık uygulamasını ele geçirme, ayar değiştirme, kurulum yok; yalnız kendi sekmelerini kapat; bildirim görünen kareleri sil.
1. **Parça 1, Chrome:** Oyna → yatay tam ekran; TEK OYUNCU ÇÖL maçı (kaktüs/direk/kaya çarpması, patlama, kum izi; eksik doku yok); 30 sn sonra tam ekran sürüyor; uygulama değiştirip dönme ×2 (çökme yok, ilk dokunuşta tam ekran); Android Geri soruyor; ÇIKIŞ → soru → kapanıyor. "Bu tarayıcı oyunu açamıyor" / "Bazı dosyalar inmedi" görünmüyor.
2. **Parça 2, Opera:** aynısı + yatayda 5 açılış, sayfa aşağı kayıyor mu.
3. **Parça 3, PARK kamerası:** dün Opera'da araç duvara tırmanıp dik kalınca kamera tavana yapışmıştı (`../106488e0/telefon-opera-kamera-tavanda.jpg`). Araç hangi açıdan olursa olsun ~10 kez duvara sür, gazı bırak; yapışıyor mu, kaç denemede?
4. Zaman kalırsa BUZUL kısa maç; oynarken gözle görülen takılma var mı.
Çevrimiçi maç DENEME (deneme yolu gelmedi). Rapor: madde × tarayıcı tablosu PASS/FAIL/UNKNOWN + kare yolları, ≤12 satır.

## Durum (1 Oca): KAPI PASS, ÇEVRİMİÇİ HARİÇ (ŞARTLI)
Ölçüm T200 + telefon T201 + site denetçisi PASS (`643ea7df`, site `7ddf5e90`). Kalan: RoD şefinin yazılı "sunucu hazır, 5 ve 8 yan yana açık" sözü → stage'de hızlı maç + iki istemcili oda → denetçi bakar → "yayınla".
Ek deneme (844×340, şef): `ui.pack` inmeyince uyarı çıkıyor, ÇIKIŞ yazı olarak görünüyor ve kapatıyor. `packs.json` inmeyince uyarı GÖRÜNMÜYOR, menü görselsiz açılıyor; ÇIKIŞ çalışıyor. Muhtemel neden: `fail` yazıyı var olan `#load`'a yazıyor, ilk kare `#load`'u siliyor. Engel değil, RoD masasına bildirildi.

## Durum (1 Oca 14:00): KAPI PASS, ÇEVRİMİÇİ DAHİL — yalnız RoD şefinin "yayınla" sözü bekleniyor
Site denetçisi PASS (`643ea7df` + `7ddf5e90`). Çevrimiçi kanıt `.../643ea7df/cevrimici/`, tanı `.../tani/log-1.txt`, kare hızı `.../hiz/`.
Denetçiden SONRA şef koştu (denetçi görmedi): 1003×564 çevrimiçi sonuç ekranı PASS (`log-1003x564-hizli-3.txt`, maç sırasında pencere 560×420); bağlantı döngüsünün nedeni: kare aralığı >1 sn olunca istemci kendi soketini kapatıp yeniden açıyor (kod `106488e0` ile aynı).
Yayından hemen sonra ek adım (denetçi): gerçek cihazda bir çevrimiçi maç + RoD masası sunucu günlüğüne bakar; sorun varsa 106488e0'a dön.
Not: 1003×564 çevrimiçi sonuç ekranının ölçümü günlükte var (`log-1003x564-hizli-3.txt`), KARESİ YOK (koruma kare yazılırken durdurdu). Aynı pencerenin tek oyunculu karesi: `../sahne-1366x768-tr-sonuc-sonuc.jpg`.

## YAYINDA — 1 Oca 2027 14:03
- Canlı VERSION.json `643ea7df`, main `7ddf5e90` (önceki `106488e0` / `03b720ae`).
- Canlı hızlı maç (1366×768 tam ekran): 18/18; 14:12:13'te arandı, 32 sn'de başladı, tek bağlantı `/u/7778`, JS hatası 0. Bir önceki koşu (14:06) maç başlamadan 190 sn sınırıma takıldı: açılış 93 sn.
- Canlı oda (1003×564 + 844×390): 1. deneme FAIL (BJSC, 14:16: katılan oyuncu lobiden 5 sn'de yanıt alamadı, "Sunucuya ulaşılamadı"); 2. deneme PASS (PKPS, 14:19–14:20; lobi yanıtı 1,3–2,8 sn). 1. denemede bağlantı anları kaydedilmedi; yavaş hat + telefon yükü (~20) olası neden, kanıtlı değil.
- Açılış bu koşularda 53 ve 93 sn (önceki koşularda 9–26). Telefondan bizim sunuculara 60–190 KB/sn, deneme sitesi de aynı; games-1'den canlı wasm 0,16 sn. Paket değil, telefonun hattı.
- Yeniden bağlanma (PAUSE_GAP 1 sn) canlıda da görüldü: iki istemcili odada toplam 9 `/u/7778` bağlantısı, maç sürdü.
- Not: sunucu .br dosyalarını vermiyor (wasm gzip 2,6 MB iner, br 1,7 MB olurdu). Eski durum, iş açılmadı.
- Gerçek telefon canlı maçı (Chrome, Wi-Fi, 14:57–15:09): PASS. Hızlı maç 22 sn'de başladı, 14:59–15:06 sonuç ekranına kadar (2/6), kopma görülmedi; ÇÖL tek oyuncu, kenar kumuluna çarpma + takla, toparlandı. Bulgu: harita kenarının dışında karelajlı düz zemin görünüyor (ÇÖL, BUZUL). Ses kulakla denenmedi. Kanıt: telefon/
- Kanıt: `/storage/emulated/0/Download/rod-yayin/canli-643ea7df`
- Telefon maçı ek koşulları (RoD şefi, T490): yalnız Wi-Fi'de (önce ve sonra ağ türünü yaz), mobil veride başlatma; bir çevrimiçi maç + mümkünse ÇÖL'de bir çarpma; ses duyulamıyorsa "denenmedi"; yeni ağır ölçüm yok; tek mesajla yaz.
