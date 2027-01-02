# İş emri: Dice & Decks web 2.0.2 + dd-yatay yayını (öncelikli)
Paket: `/storage/emulated/0/Download/dd2-web-2.0.2-d8a65a1d.zip`, sha256 `91376d3d35f34e43316d329651a4ca246541b158ba164c0338aa90dcbc121e69` (doğruladım: 82 dosya, requestFullscreen yok, dış adres yok, `history` yok, sözleşme `web-boot.js`de). D&D denetçisi tur 4 PASS: `~/projects/dice-decks/docs/dd2/prosedur/proc/kanit/T248-gorsel-denetim.md`.
1. `dd-yatay`e main'i birleştir (iPad `fs-page` dahil), `site/dicedecks/play`i paketle DEĞİŞTİR (eski, pakette olmayan dosyalar kalmasın; bizim eklediğimiz dosya varsa önce listele). Canlı sürümün geri alınabilirliğini koru. CSP/başlıklar yeni dosya adlarına (worker.js, web-boot.js, boot-fail.js) uygun mu.
2. **Kapı, gerçek portal kabuğunda** (yalnız /play/ değil), menü + masa hazırlığı + oyun + sonuç + ayarlar/yardım:
   - Masaüstü fare: 1000×564, 873×491, 830×467, Büyük pencere, 1366×768 ve 1920×1080 tam ekran. Yazı ≥ 12 px, kaydırma/taşma yok, hedef ≥ 24 (ana ≥ 44).
   - Telefon yatay: 915×412, 844×390, 844×340, 667×320. Dikey 360×800, 412×915: çevirme ekranı + ÇALIŞAN çıkış.
   - iPad taklidi (`fs-page`): 1180×820, 1366×1024 ve dikey 820×1180. Sahip iPad'de DİKEY oynuyordu: orada ne oluyor (oyun mu, çevirme ekranı mı) yaz; SSS metni aynı şeyi söylesin.
   - `uiq probe`.
3. Çıkış standardı §6 (`web-cikis-dugmesi-standardi.md`): site ×/ev yok, oyunun düğmesi her ekranda ve hiçbir şeye binmiyor; `close`, tam ekrandan çıkış, Android Geri sorusu, gerçek geri dönüşü, `pause/resume`. iPad'de Fullscreen API çağrısı 0.
4. Eski kayıt: canlı sürümle oluşmuş yerel ilerleme/ayar yeni sürümde açılıyor mu (localStorage anahtarları).
5. SSS, kontroller, `orientation`, sürüm/tarih; `arc_check.py`; köprü testleri.
6. Görüntüler + rapor → Site denetçi (görüntüleri kendisi açar) PASS → main → canlı kontrol (sha256, konsol hatası 0) → DURUM.md + denenmiş geri alma.
7. Bana: main commit, canlı game.js sha256 ve sürüm yazısı, UNKNOWN listesi. FAIL olursa yayınlama, bulguyu yaz.
