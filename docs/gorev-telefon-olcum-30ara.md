# İş emri: gerçek telefon ölçümü (T7/T302/T311, 30 Ara) — önce D&D, sonra yedi bulmaca
`mobile-worker` skill'ini oku. Telefon sahibin; Mobile Worker 13:2x'te açıldı, her an kapanabilir: **en önemli madde önce, her adımın sonucunu hemen dosyaya yaz.** Kod, dal, main, canlı ve stage'e DOKUNMA; yalnız ölç.
Adres: https://pr-stage.158-180-58-125.sslip.io . Kanıt: `/storage/emulated/0/Download/telefon-30ara/` (jpg + `sonuc.md`).

Kurallar
- Önce `mwlock al "zepleron/telefon-olcum" 60`, uzun işte `mwlock tazele`, bitince `mwlock birak`. Sahip telefonu kullanıyorsa (ön plan beklenmedik değişirse) dur, yaz. Erişilebilirlik ayarına dokunma, uygulama kurma, oturum açma. Yalnız kendi açtığın sekmeleri kapat; bitince Kokpit'i (`local.kokpit`) öne getir.
- **Uygulama değiştirme denemesi telefon boşken yapılır:** ağır koşular `flock ~/projects/puzzle-1/.tmp/agir.lock` ile durur. Kilidi yalnız D&D ölçümü süresince tut (süreç kapanınca bırakıldığını doğrula); çalışan koşuyu öldürme.
- `mw` "connection refused" verirse 2 dk bekle, dönmezse o ana kadarki tabloyla ENGEL yaz.

A) Dice & Decks 2.0.2 (stage `/oyun/dicedecks/`, damga `0e7febe8`)
 1. **Chrome:** Oyna → tam ekran yatay; 30 sn duruyor; başka uygulamaya geçip dönme ×5 (çökme? kayıt sağlam? ilk dokunuş tam ekranı geri getiriyor mu); Android Geri (soruyor mu, "Oyunda kal" çalışıyor mu); oyunun kendi ✕'i; yatayda düğmeler bir şeye binmiyor; site ×/ev düğmesi yok.
 2. **Opera:** yalnız uygulama değiştirip dönme ×5 stage 2.0.2'de, sonra ×5 canlı https://zepleron.com/oyun/dicedecks/ (2.0.1). Sabah 4'te 1 sayfa çökmesi vardı. Öbür Opera maddeleri geçti, tekrarlama.
 Her çökmede: hangi deneme, ekran görüntüsü, `free -m`, Termux'ta ağır iş var mıydı.
B) Yedi bulmaca: stage'e yükleme bitince ayrı söylenir; şimdi yapma.

Rapor (kısa): tablo (tarayıcı × madde: PASS/FAIL/UNKNOWN), çökme sayıları 2.0.2 ve 2.0.1, görüntü yolu, telefonun bırakıldığı hal.

## B) Yedi bulmaca (stage `olcum-stage` yüklendikten ve site kapısı koşusu bittikten sonra; şef ayrı iş açar)
Oyunlar: tekrota, sontas, fener, korbuz, kilim, sozyolu, merdiven (`/oyun/<id>/`). Kod `4fe8db4`. Aynı kurallar, kanıt `telefon-30ara/bulmaca/`, **sonucu oyun oyun yaz** (geçen oyun ötekileri beklemeden çıkar).
Her oyun × Chrome ve Opera: Oyna → tam ekran, site ×/ev yok; dikey ve yatayda oyunun çıkışı yerinde, hiçbir düğmeye binmiyor; bir hamle (sürükleme/dokunma/harf) çalışıyor; uygulama değiştirip dönme ×1 (çökme yok, tahta aynı, ilk dokunuş tam ekranı geri getiriyor); Android Geri soruyor, "Oyunda kal" çalışıyor; oyunun çıkışı sayfaya döndürüyor, yeniden Oyna → kaldığı yerden.
Tek oyunda (tekrota) iki tarayıcıda 30 sn tam ekran ve uygulama değiştirme ×5. Ses duyulmaz: UNKNOWN.

### B ekleri (Koordinasyon T317, 30 Ara) — aynı oturumda
- **Kilit sırası:** Analitik masası yeni Report kurulumu için `mwlock`'u kısa süre alacak; doluysa bekle, uzun aralarda bırak. Alper'in açık uygulamasını ele geçirme.
- **Kilim akıcılığı:** başka ağır iş yokken (ortak kilit sende) gerçek telefonda Opera ve Chrome'da sürüklerken kare süresi: medyan, p95, 33 ms üstü kare sayısı; ≥3 tekrar. Tarayıcıya dışarıdan betik verilemiyorsa yalnız stage'e konan aynı kökenli küçük bir ölçüm sayfası kullanılabilir (oyunu iframe'de açar, `requestAnimationFrame` aralıklarını ekrana yazar); depoya/main'e girmez, iş bitince stage'den silinir. Sınır: p95 ≤33 ms. Karşılaştırma için bir oyunu da (sontas) ölç.
- **BTN-TELEFON (canlı, 2 dk):** https://zepleron.com/oyun/buynumbers/ ve /en/game/buynumbers/ : oyun açılıyor; Android düğmesi → Play'de `com.zepleron.buynumbers`. Yaz: açılan sayfanın dili, adresi (`listing=web-zepleron` var mı; görünmüyorsa UNKNOWN), saat, sayfada 17 geçen cümleler aynen. **Kurulum YAPMA, hesap değiştirme.**
- **DD-TELEFON (canlı, Chrome, 2 dk; T318):** https://zepleron.com/en/game/dicedecks/ : sayfadaki güncelleme tarihini aynen yaz; oyunu başlat, ilk turu bitir (kart oyna ya da zar at, TURU BİTİR). **Menüde DEVAM ET varsa bu Alper'in kaydı olabilir: dokunma, yeni run başlatma, yalnız açılışı yaz.**

## C) Opera yatay kayma denemesi (30 Ara 15:10; yayın bunu bekliyor, ≤10 dk)
Merdiven Opera yatayda 3 açılıştan 1'inde ~56 px aşağı kaydı, alt düğmeler kesildi. Soru: ne sıklıkta, yalnız Merdiven'de mi, kendiliğinden düzeliyor mu?
Opera, yatay, "Oyna" ile açılış: merdiven ×10, tekrota ×10 (stage), canlı Capy Knots ×5 (https://zepleron.com, kontrol). Betikle sür; ekran görüntüsünü yalnız kayma olunca AÇ (gösterge: oyunun alt düğmelerinin `mw tree` sınırları ekranın dışında/kesik ya da adres çubuğu görünür). Kayma olursa: görüntü sakla, 5 sn bekle, sonra bir dokunuş yap: düzeldi mi.
Rapor 5 satır: oyun başına kayma/deneme, düzelme, görüntü yolu.
