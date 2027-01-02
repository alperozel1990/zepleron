# İş emri: yeni oyun Eşik / Threshold (`esik`) — entegrasyon ve deneme adresi (25 Ara)
Sahip "yayınla" dedi (yalnız zepleron.com). **CANLIYA ALMA.** Dal `esik-web`, güncel origin/main'den. arc-implement + arc-check.

## Girdiler (hepsi hazır)
- Paket: `/storage/emulated/0/Download/esik-web-358ecc3.zip`, sha256 `198b915900125bc71e8170f9d85582845aed81cd1e27901bdf7f82012e4f2205` (Orkestratör doğruladı). Elle değiştirme; kusur çıkarsa bana yaz, Random2 düzeltir.
- Sayfa: `~/projects/random2/docs/site/esik.json`, görseller `docs/site/gorsel/`, notlar `docs/site/README.md`.
- Paketin denetçi raporu (PASS): `~/projects/random2/docs/kanit/sitepaket/denetim.md`.
- Kapı: `docs/yayin-kontrol-listesi.md` + `~/projects/zepleron/docs/web-cikis-dugmesi-standardi.md` §6.

## İş
1. `site/esik/play/` (zip ile `diff -r` temiz), games.json kaydı (`shell.game_exit` + `confirm_exit`, `orientation: landscape`, `app_legal:false`, `en.name` Threshold), kapak ve kareler.
2. nginx `location ^~ /esik/play/`: CSP `default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; media-src 'self' data: blob:; font-src 'self' data:; worker-src 'self'; connect-src 'self' blob:; frame-ancestors 'self'; base-uri 'self'; object-src 'none'` + diğer play bloklarındaki güvenlik başlıkları + `Cache-Control: no-cache`. `gzip_types`'a `model/gltf-binary` (yalnız ekleme). `/esik/` yönlendirmesi öbür oyunlar gibi.
3. Çerez sayfasına (TR/EN) `localStorage` anahtarı `esik.v1`.
4. Deneme adresine koy (önceki gibi pr-stage; G1'de `docker logs --tail` yok). Canlıyı etkileme.
5. Deneme adresinde ölç: portal çerçevesi 1366x768, Büyük pencere, 1920x1080, 360x800, 412x915, 915x412, 844x390/340, 667x320, tablet 820x1180 ve 1180x820; menü + oyun içi; s01 açılıp oynanıyor (yeni kayıtta yalnız 1. seviye açık: doğru); çıkış düğmesi (§6 1-6); Android Geri sorusu; telefon kabuğu; yön kilidi; sunulan CSP + no-cache; CSP ihlali 0; dış istek 0 (site sayacı hariç).
6. Gerçek fare/Esc ve gerçek iPhone/iPad ölçülemezse **UNKNOWN** yaz, PASS sayma. PC bağlıysa (`pc status`) sahibin mevcut Chrome'unda uzantıyla dene.
7. Site denetçi (Claude) bağımsız denetim.

Telefon belleği: aynı anda tek ağır iş; ölçümü 1-2 dk'lık parçalara böl, sonucu dosyaya yaz, önce commit et, tarayıcı/sunucuyu kapat.

## Rapor
Deneme adresi, dal ve commit, denetçi sonucu, ölçüm tablosu, kanıt yolu (`/storage/emulated/0/Download/esik-yayin/`), UNKNOWN listesi. Canlı, sahibin görsel onayı ayrıca iletilince.

## Ek (25 Ara, Portal Master): görseller onaylı
- Sahip: "Görselleri onayladım". Yalnız `docs/site/gorsel/` içindeki SEKİZ PNG: kapak-kare, kapak-genis, oynanis-tr/en, menu-tr/en, ikinci-tr/en. Küçük boylar ve WebP bunlardan üretilir.
- `gorsel/kare/` altındaki apartman, otopark, sarnic YAYINLANMAZ.
- Canlıyı tutan tek şart: Site denetçi gerçek sayfa PASS. Gerçek fare/Esc/iPhone UNKNOWN kalabilir, canlıyı durdurmaz (sahibe Portal Master söyler). Deneme adresi hazır olunca canlıyı beklemeden hemen bildir.
