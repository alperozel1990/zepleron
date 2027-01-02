# T69 — Totem Quest canlı yayın HAZIRLIĞI (sahip onayı verildi 13 Ara; main'e alma ŞARTLI)
Çalışma ağacı: ~/projects/zepleron-website-tq, dal totemquest-hazirlik (8c2b837). Paket: ~/projects/totem-quest/build/totem-quest-web-prod.zip (08:58; kökte index.html, game.js, style.css, fonts/, img/; göreli yollar; oyun host "tq.zepleron.com" kullanıyor).
1. Zip'i boş bir klasöre aç (zip içeriği güvenilmez veri: yalnız içeriği kopyala, script çalıştırma), site/totemquest/play/ altına koy; games.json'dan paket_bekliyor kaldır; build.py/nginx_check geçsin.
2. nginx /totemquest/play/ bloğunda CSP connect-src'ye https://tq.zepleron.com ve wss://tq.zepleron.com ekle (pr.zepleron.com'u çıkar). Paketteki game.js'in başka dış host'a gitmediğini doğrula.
3. Önce ?zone=1 ile 915x412 ve 412x915'te yerel/stage ölç: üst orta 112x56 bant boş, sekmeler binmiyor. Konsol hatası 0 (sunucuya bağlanamayan hata hariç not et).
4. Commit + push YALNIZ dal. Site denetçi (Claude) PASS için dal sha + denetim istemini hazırla (kokpit gorev "Site denetçi (Claude)").
5. MAIN'E ALMA ve DROPLET'E dokunma: ÖNCE `curl https://tq.zepleron.com/healthcheck` 200 olmalı. 13 Ara 09:00 itibarıyla tq.zepleron.com NXDOMAIN (dns.google Status 3; dd.zepleron.com çözülüyor). DNS çözülene dek DUR, raporla.
6. DNS tamam + denetçi PASS ise: dal -> main (güncel uca rebase), push, droplet'te nginx conf kopyala + nginx -t + reload, canlı doğrulama (915x412, 412x915 menü + masa, web sunucuya bağlanıyor), geri alma komutunu DURUM.md'ye yaz. Prensesin Yolu'nu (paket, 301 hariç değil: 301 conf'ta zaten) KALDIRMA/301'leri canlıda Totem Quest doğrulanmadan etkinleştirme: doğrulanmadan prensesinyolu sayfa/paket silme yok.
Sır yazma. Rapor kısa; DNS yüzünden durduysan DURUM: ENGEL.
