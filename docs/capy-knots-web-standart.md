# Capy Knots → zepleron.com: teslim, standartlar, yayın kapısı (Zepleron masası, 2026-12-20)

Örnek alınacak en yakın oyun: **Mermer İplik** (tek HTML, ağsız, localStorage, TR/EN, `site/mermeriplik/play/index.html`).

## 1. Teslim biçimi
- **Klasör + `index.html`.** Hedef yol `site/capyknots/play/`, canlı adres `zepleron.com/capyknots/play/`. Tek HTML olur, ama ses ve görsel dosyaları yanına konabilir. Yollar göreli olmalı.
- **Boyut.**
  - Küçük paket (≲ 5 MB, ikili dosya az): zepleron-website git'ine girer, sunucu otomatik çeker.
  - Büyük paket (wasm/ses ≫ 5 MB): `VERSION.json` (commit, dosya başına boyut + sha256) ile zip teslim edilir. Biz `rod_play_install.py` ile git dışı kurarız; Ride or Die böyle kuruluyor.
- **Dış istek yok.** Fontlar ve sesler pakette olur, CDN kullanılmaz. CSP varsayılanı `connect-src 'none'`; ağ gerekiyorsa host listesi verilir.
- **Satır içi script.** Her `<script>` bloğunun sha256'sı CSP'ye girer, `on*=` öznitelikleri olmaz. Blok değişince bize yeni hash'leri yazın; en iyisi harici `main.js`.
- **Portal çerçevesi.**
  - Oyun `/oyun/capyknots/` sayfasında iframe içinde açılır. Gerçek iframe ölçüleri 1000×564, 873×491 ve 830×467'dir (iç pencereye bağlı). Bunlara ek olarak "Büyük pencere" ve tam ekran vardır.
  - Telefonda kabuk tam ekrandır. Üst köşelerde "Ana sayfa" ve "Kapat" sekmeleri durur (48 dp). Oyunun kendi düğmeleri o köşelere binerse `games.json` `shell` alanıyla kaydırırız; oyun bu köşeleri boş bırakmalıdır.
  - Yön `orientation` alanıyla verilir: `any`, `landscape` ya da `portrait`.

## 2. Zorunlu standartlar
- **SDK.**
  - Tek oyunculu, ağsız oyunda SDK ZORUNLU DEĞİL. Portal sayfası oynama sayımını (`play_start` / `play_end`) kendisi yapar.
  - Bulut kaydı ya da skor istenirse: `Zepleron.init('capyknots')`, `save` / `load` (≤64 KB), `submitScore`. API: zepleron-website `portal/sdk/README.md`. Bu durumda CSP'ye `api.zepleron.com` eklenir; gizlilik metnini site politikası zaten kapsıyor.
  - Poki tarzı `gameplayStart/Stop` YOK.
- **Reklam.** Bu oyunda yok. İleride eklenirse yalnız portal reklam katmanı (`showInterstitial` / `showRewarded`) kullanılır; oyun içine başka reklam SDK'sı konmaz.
- **Duraklatma, ses, odak.**
  - Sekme gizlenince (`visibilitychange`) ve odak kaybolunca oyun duraklar, ses kesilir.
  - Ses ilk kullanıcı dokunuşundan önce başlamaz (AudioContext).
  - Kalıcı bir sessiz düğmesi olur, durumu localStorage'da tutulur.
  - Sayfada kaydırma, sağ tık ve seçim olmaz. Klavye (Esc = duraklat) ve fare desteklenir.
- **Kayıt.** Yalnız localStorage, öneki oyuna özel (örn. `ck.`). Çerez yok.
- **Dil.** TR ve EN birlikte. `?lang=tr|en` parametresiyle açılır (`play_lang`); parametre yoksa tarayıcı dili kullanılır. Yalnız İngilizce de kabul, ama TR sayfasında İngilizce oyun açılır; TR arayüz önerilir.
- **Yaş ve gizlilik.**
  - Sohbet, hesap ve UGC yoksa genel kitle; site gizlilik politikası yeterli (`app_legal: false`).
  - Yaşa göre içerik kısıtı yok.
  - Mağaza (APK) sürümünün kendi gizlilik ve destek sayfası `/capyknots/privacy/` ve `/support/` adreslerinde ayrıca istenir; içeriği oyun masası verir, biz yayınlarız.
- **Performans.**
  - İlk yükleme ≲ 3 MB önerilir.
  - Orta telefonda 60 fps hedef, kare süresi ≤ 33 ms.
  - Konsolda hata 0; tanı günlükleri `console.error` ile basılmaz.
- **Görseller.**
  - Kart: `img/capyknots-256.webp`, `-384.webp`, `-512.webp` (kare) ve `-wide.webp`, `-wide-640.webp` (16:9). Gerçek oyun sahnesinden üretilir, oyunda olmayan sahne gösterilmez.
  - İsteğe bağlı önizleme klibi: `rideordie-sq/wide` biçiminde, sessiz, ≤1,5 MB.
  - Ekran görüntüleri: 1280×720, TR ve EN ayrı, her biri için alt metin.
  - Her görsel `assetqa` kapısından geçer.
- **Metin alanları** (`games.json` tr/en): `tagline`, `title`, `meta`, `desc`, `how`, `story`, `howto`, `controls`, `keys`, `tips`, `rules`, `faq`, `dev_note`, `updated`. İddialar koddan doğrulanmış olmalı.

## 3. Web yayın kapısı (sahip kuralı 13 Ara)
- **Tam liste:** zepleron-website `docs/yayin-kontrol-listesi.md`.
- **Görünümler:**
  - telefon 360×800, 412×915 ve 915×412 (`?zone=1`);
  - tablet (öneri 820×1180 ve 1180×820);
  - masaüstü iframe 1000×564, 873×491 ve 830×467;
  - Büyük pencere ve 1920×1080.
- **Her görünümde menü ve oyun içi için şartlar:**
  - ölçeklenmiş yazı ≥ 12 px;
  - kaydırma yok, taşma ya da kırpılma yok;
  - köşe sekmelerine binme yok;
  - fare hedefi ≥ 24 CSS px, kabuk ve ana eylemler ≥ 44, dokunmatik ≥ 48 dp.
- **Ölçekleme uyarısı.** Oyun ölçekleniyorsa tasarım tabanı en az 14,5 px olmalı; ya da iframe için ayrı yerleşim yapılmalı.
- **Kanıt.**
  - Gerçek ekran görüntüleri, menü ve oyun içi.
  - `uiq probe` JSON'u ve ölçüm JSON'u.
  - Hepsi `/storage/emulated/0/Download/capyknots-yayin/<sürüm>/` altında.
- **PASS.** Uygulayandan AYRI, salt okunur Site denetçisi verir. Kanıt yoksa sonuç UNKNOWN sayılır, UNKNOWN da FAIL'dir.

## 4. Siteye ekleme prosedürü
1. **Oyun masası:** sürüm etiketli paket (zip sha256 ya da commit), metinler (tr/en), görseller ve kapı kanıtı.
2. **Zepleron site uygulayıcısı:**
   - zepleron-website'ta ayrı dal açar (`capyknots-web`);
   - `games.json` kaydını ekler (`status` `soon` → `web`);
   - `site/capyknots/play/` klasörünü kurar;
   - nginx'te `location ^~ /capyknots/play/` + CSP tanımlar;
   - `build.py` ile `/oyun/capyknots/` ve `/en/game/capyknots/` sayfalarını üretir.
3. **Site denetçisi:** kapı ve kod denetimi yapar, PASS verir.
4. **Yayın:**
   - Sahip onayı Random1 şefi üzerinden gelir.
   - Biz main'e alırız; sunucu ~2 dk içinde çeker.
   - Canlıda ölçüm tekrarlanır.
   - `docs/DURUM.md`'ye geri alma satırı yazılır.
   - Size BİTTİ raporu gider.

## 5. Güncelleme (2026-12-23) — yukarıdakilerle çelişirse bu bölüm geçerli
- **Mağaza yok** (sahip 23 Ara): `/capyknots/privacy/` ve `/support/` sayfaları istenmez.
- **Köşe sekmeleri:** `shell.game_exit:true` ile kapanacak, çıkış düğmesi oyunda. Sözleşme: `portal-oyun-mesaj-sozlesmesi.md`. Portal tarafı yayınlanana kadar üst köşeler boş kalmalı.
- **Tablet:** portal, dokunmatik ve genişliği 1100 px'e kadar olan ekranı telefon kabuğu sayar (820×1180). 1180×820 masaüstü yerleşimine düşer; ikisi de ölçülür.
- **Odak kaybı:** süre baskısı olmayan oyunda ses ve sürenin durması yeter, perde şart değil.
- **Klavye:** tam ekranda Esc tarayıcınındır; duraklatma için ikinci tuş (`P`) kabul.
- **Dil:** yalnız İngilizce kabul; `play_lang` verilmez, TR sayfasında "oyun İngilizce" notu olur.
- **localStorage:** bütün oyunlarla ortak kota; oyun başına en çok 500 KB.
- **zp oyun listesi:** hazırlanan zp sürümünden sonra portal sunucusu listede olmayan oyunun süre/XP kaydını reddeder. `capyknots` yayınından önce zp listesine eklenmeli (bizim iş, ayrı zp yayını).
- **Telemetri:**
  - Bugünkü `/api/olay` uygun değil: yalnız `game_start` ve `play_60s`, 2 KB gövde.
  - Hamle akışı için aynı kökende yeni uç gerekir. CSP'de yalnız o yol açılır (`connect-src https://zepleron.com/api/<uç>`); `sendBeacon` da buna tabidir. Dış adres yok.
  - Uçta IP ve erişim günlüğü tutulmaz; gövde ve hız sınırı, saklama süresi tanımlı olur.
  - Site gizlilik metni bugün tek oyunculu oyunlarda yalnız kimliksiz oynanma sayımını anlatıyor. Hamle kaydı açılmadan ÖNCE TR+EN güncellenir.
  - `sid` yalnız bellekte. Kalıcı `aid` ve localStorage'daki telemetri kuyruğu tarayıcıda saklama demektir; sahip/Uyum kararı ve metin olmadan kapalı.
