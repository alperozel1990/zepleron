# Denetim — Totem Quest site dalı (SALT OKUNUR; dosya değiştirme, push etme)
Dal: totemquest-hazirlik (son commit 5e0a11d), çalışma ağacı ~/projects/zepleron-website-tq. Temel: origin/main 52ed050.
Kontrol et:
1. Paket site/totemquest/play/ (171 dosya): dış host yalnız tq.zepleron.com (https/wss); satır içi on*= yok; fx-demo.html/fx-demo.js yayın dışı olmalı (not düş).
2. nginx /totemquest/play/ bloğu: CSP connect-src yalnız self + https://tq.zepleron.com + wss://tq.zepleron.com; pr.zepleron.com kalmamış; /prensesinyolu/ 301'leri; try_files/index yolu; diğer bloklara dokunulmamış (git diff).
3. games.json/build çıktısı: oyun sayfaları TR/EN, canonical/hreflang/JSON-LD, sitemap, ana sayfa kartı + kapaklar (8c2b837), kırık iç bağlantı yok; dokunulmaz dosyalarda değişiklik yok.
4. Kabuk bandı: ?zone=1, 915x412 ve 412x915, üst orta 112x56 boş (kanıt: /storage/emulated/0/Download/totemquest-yayin/olcum.json ve görüntüler; gerçekten aç).
5. Prensesin Yolu paketi/sayfası silinmemiş olmalı (yayın sonrası temizlik ayrı).
Sınır: tq.zepleron.com 13 Ara itibarıyla NXDOMAIN; bu denetim DNS'ten bağımsız. Son satır: VERDICT: PASS veya VERDICT: FAIL (gerekçeli).
