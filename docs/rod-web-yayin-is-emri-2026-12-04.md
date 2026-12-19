# ROD web yayını — iş emri (2026-12-04)

ROD masası talebi: https://zepleron.com/rideordie/play/ yayını. Talimat: ~/projects/ride-or-die/docs/rod_web_publish.md
Paket: ~/projects/ride-or-die/dist/rideordie-play-5123161.zip — sha256 2e3bc1044cce68fc420bc1451f20caf606c72d4b70c66cb936e72160b4964b86 (Orkestratör doğruladı).
Paket commit 5123161, portal ölü kodu silinmiş f9d5272'yi içeriyor. ROD deposunda hiçbir dosyayı değiştirme.

## 1. rod-web dalını pakete uyarla (origin/rod-web 8a23d96 üstüne)
- CSP connect-src = 'self' wss://rod.zepleron.com https://rod.zepleron.com wss://164-90-213-64.sslip.io https://164-90-213-64.sslip.io
  (oyun önce rod.zepleron.com, yedek sslip.io; hata raporu services.js:117-122 `fetch(https://<host>/v1/report)` iki host da → https şart.
  Paketteki nginx.conf.example https'i unutmuş; bizim blok doğru olanı.)
- nginx.conf.example'daki diğer başlıklarla karşılaştır: img/media 'self' data: blob:, style 'unsafe-inline', font data:, frame-ancestors 'self',
  base-uri, object-src 'none', `.pack` → application/octet-stream, nosniff. Bizde eksik olanı ekle; noindex ve güvenlik başlıkları kalsın.
- Önbellek: dosya adları hash'li değil → hepsi no-cache (ETag). Hash'li dosya kuralı varsa bu pakette etkisiz, zararsız.
- Kapı (zepleron-sdk / Zepleron.init / adBreak / /assets/portal/) olduğu gibi.

## 2. Kuru çalıştırma
`rod_play_install.py --dry-run` zip üzerinde: zip sha256, VERSION.json'daki 235 dosyanın boyut+sha256'sı, SDK kapısı. Çıktıyı rapora koy.

## 3. Denetim
rod-web son hali + dry-run çıktısı → Orkestratör denetçiye verir. PASS'tan önce sunucuya hiçbir şey yükleme.

## 4. Yayın (PASS sonrası)
- Yayın yolu: siteye normal akış (main + otomatik çekme) paket boyutu (~42 MB zip, 235 dosya, .br/.gz kopyaları) yüzünden uygun mu, yoksa
  betikle doğrudan /var/www/zepleron/site/rideordie/play/ mi? Önerini ve gerekçeni rapora yaz; git'e 40 MB ikili koymadan önce bana sor.
- Sunucuya SSH ile bağlanman gerekiyorsa (nginx -V gzip_static kontrolü, paket yükleme, nginx reload): ÖNCE bana yaz, sahibe bildirim
  ben yaparım (güvenlik kuralı). Yeni anahtar/token/hesap oluşturma YOK; sır yazma.
- Geri alma: önceki klasör play.prev olarak saklanır.
- nginx -t + reload.

## 5. Canlı kontroller
- https://zepleron.com/rideordie/play/ 200, menü açılıyor (headless Chromium ekran görüntüsü, kırpılmış), konsolda CSP ihlali 0, favicon.ico 200.
- curl -sI: Content-Type wasm = application/wasm, `Accept-Encoding: gzip` ile .wasm'da Content-Encoding: gzip, CSP başlığı tek ve yukarıdaki gibi.
- TEK OYUNCU maç başlıyor; HIZLI MAÇ wss ile bağlanıyor (headless'ta mümkünse; değilse UNKNOWN yaz, uydurma).
- Bitince: main commit + canlı kanıt dosyası yolu.
