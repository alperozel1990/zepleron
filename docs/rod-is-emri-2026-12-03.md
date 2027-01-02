# Ride or Die — web yayın hazırlığı + gizlilik v2 (iş emri, 2026-12-03)

Sahip onayı 3 Ara 2026 (ROD geliştirme şefi). Repo: ~/projects/zepleron-website, origin/main'den YENİ dal `rod-web`.
Çalışma kuralı: uygulama/test aiteam ile Codex'e; sen planla ve kontrol et. main'e itme, canlıya yükleme YOK — denetçi PASS'tan sonra.

## A) Site yapısını hazırla (paket henüz yok; ROD masası `tools/web/package.sh` → `dist/rideordie-play/` üretecek)
Kaynak: ~/projects/ride-or-die/docs/rod_golive.md §E.
1. `site/rideordie/play/` yeri: paket gelene dek yayına çıkmayacak bir yer tutucu (ör. "yakında" sayfası, noindex) ya da hiç dosya — hangisi mevcut kalıba uyuyorsa (/dicedecks/play/ kalıbına bak).
2. `site/deploy/nginx/zepleron.conf`'a `location /rideordie/play/`:
   - `application/wasm` türü; önceden sıkıştırılmış `.br/.gz` kopyaları servis (brotli_static varsa onu, yoksa gzip_static; sunucuda brotli modülü yüklü mü kontrol et, yoksa yaz — uydurma). `Content-Encoding br` doğru türle.
   - CSP: `connect-src 'self' wss://rod.zepleron.com https://rod.zepleron.com` (+ portal SDK'nın gereken zp/olay uçları — /dicedecks/play/ CSP'sinden al), `script-src 'self' 'wasm-unsafe-eval'`.
   - `VERSION.json` ve `index.html` önbelleğe alınmaz; hash'li dosyalar uzun önbellek.
3. Paket gelince kullanılacak yerleştirme betiği/adımı: VERSION.json'daki her dosyanın sha256'sını doğrula, uymazsa dur.
4. `nginx -t` ile sözdizimi kontrolü (yerelde mümkünse).

## B) Gizlilik sayfası v2: `site/rideordie/privacy/` (canlı URL aynı kalır)
Kaynak metin (TR+EN, birebir): ~/projects/ride-or-die/docs/rod_privacy_v2.md §2 ve §3. Kanıt tablosu §1, Play Data safety §4.
- Yürürlük tarihi yer tutucusunu yayın günü doldur (dalda şimdilik bugünün tarihi, yayında güncellenir).
- Veri sorumlusu: Alper Özel (Zepleron), 611. Sk. No:23, Küçükçekmece, İstanbul, Türkiye; başvuru support@zepleron.com.
- Diğer ROD sayfalarındaki eski bağlantıları/iletişim adresini (therideordiegame@gmail.com) yalnız bu sayfada değiştir; başka sayfa gerekiyorsa listele, dokunma.
- **Metne kendi başına ekleme yapma.** Aşağıdaki belirsizlikler Orkestratör'de; çözülünce ek gelecek.

## Açık (Orkestratör takip ediyor — uygulayıcı dokunmaz)
1. Web sürümü metinde yok: metin "mobil oyun", "yalnız telefonunuzda", Android izinleri diyor. Web'de ilerleme tarayıcıda (localStorage), portal SDK `Zepleron.init/track` → zp anonim cihaz hesabı + çerezsiz olay sayacı. "Analitik/hesap yok" cümlesi web için doğru değil.
2. "Zepleron Studios" başlığı ile veri sorumlusu "Alper Özel (Zepleron)" tutarlılığı.
3. Paket adı com.zepleron.rideordie planlanan; kod hâlâ local.rideordie.
4. Play Billing gelince sayfa güncellenmeli.

## Rapor
Dal + commit, değişen dosyalar, nginx -t çıktısı, sayfanın yerel önizleme ekran görüntüsü (mobil+masaüstü, kırpılmış).
