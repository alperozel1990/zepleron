# Görev: Capy Knots ilk web yayını, TELEMETRİSİZ (2026-12-23) — SAHİP BUGÜN İSTİYOR, EN ÖNDE
Sahip onayı: Random1 şefi üzerinden, 23 Ara. Kapı atlanmaz (CLAUDE.md "Web'e yayın kapısı").
Kaynak: ~/projects/capy-knots-v24/release/web/ (paket+metin+görsel+kanıt; yolu/sha256'sı ayrıca yazılacak). ROD dışı, küçük paket: git'e girer.
Dal `capyknots-web`: origin/main + `portal-game-exit` 19f68660. `site-izin` ve `tel-v1` GİRMEZ.
Paket gelmeden yapılacaklar:
1. games.json `capyknots`: status web, play /capyknots/play/, langs en (play_lang yok), shell {confirm_exit:true, game_exit:true}, app_legal false, players max 1, etiketler (puzzle, solo), released yayın günü. TR sayfada "oyun İngilizce" notu.
2. nginx `location ^~ /capyknots/play/`: mermeriplik kalıbı, CSP `connect-src 'none'`, script hash'leri paketten, noindex, no-cache, eksik dosyada 404. access/error log kapalı ŞART DEĞİL (telemetri yok).
3. `release/web`'deki 404, sitemap, kart/kapak yolları; nginx -t; diğer oyun sayfalarında yalnız beklenen fark (listeye yeni oyun).
Paket gelince:
4. sha256, dış adres taraması, uç adresi YOK, ağ isteği 0, konsol hatası 0; localStorage yalnız `ck.*`.
5. KAPI: docs/yayin-kontrol-listesi.md: 360x800, 412x915, 915x412, 820x1180, 1180x820, iframe 1000x564/873x491/830x467, Büyük pencere, 1920x1080; menü + oyun içi; uiq probe. Oyun masasının kanıtını kullan, kendi koşunla doğrula.
6. GERÇEK TELEFON, yayından ÖNCE: yerel sunucu + Chrome, `mwlock al` ile: oyun içi kapat düğmesi, Geri → soru, hızlı çift Geri, tam ekrandan çıkış, sekmelerin gizlenmesi, güvenli alan. iPad/iPhone UNKNOWN yaz.
7. zp: test_zp/test_profil listesi capyknots yüzünden kırmızı olur; canlı zp (72d5dcc) biçime baktığı için yayın engeli DEĞİL. Ayrı commit: `zp-oyun-listesi`'ye capyknots ekle (yeni zp adayı, studio-ops'a ben veririm).
Sonra denetçi PASS → benim "main'e al" mesajım → canlı ölçüm + DURUM.md geri alma satırı.
