# İş emri: telefonda tam ekran düşüyor, tarayıcının kendi düğmesi oyuna biniyor (Backlog esik #1, 25 Ara)
Sahip, aynen: "O da olmasın. Çıkma butonu zaten var, buna elegant bi çözüm olsun, bizim kontrol edemediğimiz hiçbir tuş oyunda olmasın. Zepleron standardı."
Bütün web oyunları, site tarafı. Görseller: `~/projects/.backlog/esik/img/1-1.jpg`, `1-2.jpg`. arc-implement + arc-check; dal `tam-ekran-geri`, güncel main'den. Oyun paketleri DEĞİŞMEZ.

## Kök neden (Random2 masası, Opera 105 APK'sinden okudu; telefonda üretilmedi)
Görünen düğme Opera Android'in kendi `exit_fullscreen_button`'ı: yalnız Opera'nın tam ekran kipi açık VE sayfanın Fullscreen API tam ekranı KAPALIYKEN görünür (klavyede gizli). Yani sayfa tam ekranı düşmüş. T151'deki "ilk açılışta ~4 sn sonra kapanıyor" büyük olasılıkla aynı zincir.

## İş
1. Tam ekranın neden düştüğünü ölçerek bul ve gider (adaylar, tahmin: ilk açılıştaki izin/reklam/yönlendirme akışı, yön kilidi, pushState). Capy Knots'ta da oluyor.
2. Emniyet: telefon kabuğu açık, `canFs` true, `fullscreenElement` yok ise oyuncunun oyundaki sonraki dokunuşunda (aynı köken iframe, `pointerup`, kullanıcı etkinliği içinde) `documentElement.requestFullscreen({navigationUI:'hide'})` + yatay oyunda yön kilidi. Görünür yeni düğme YOK; dokunuş oyuna normal gider. İstenmez: "Oyundan çıkılsın mı?" açıkken, çıkışta, `canFs` false (iPhone/iPad). Ret sessiz, döngü yok.
3. `web-cikis-dugmesi-standardi.md`'ye madde: tarayıcının kendi tam ekran düğmesi oyunun üstünde kalmaz. Kapı: Opera + Chrome Android, 30 sn oynadıktan sonra `fullscreenElement` var.
4. Kanıt: başsız test (tam ekran zorla düşürülür, ilk dokunuşta geri gelir; yukarıdaki istisnalar), köprü testleri, iPad'de `requestFullscreen` sayacı 0.

## Telefon
Sahip telefonu kullanıyor: `mw` İZİNSİZ KULLANILMAZ. Deneme adresini (pr-stage) hazır edip bana yaz; gerçek Opera denemesini sahibe Portal Master yaptıracak. Gerçek cihaz ölçülmeden UNKNOWN.

## Kapanış
Site denetçi PASS → main → canlı kontrol → DURUM.md + geri alma satırı. Deneme adresi hazır olunca ayrıca hemen bildir. Aynı anda tek ağır iş (telefon belleği).
