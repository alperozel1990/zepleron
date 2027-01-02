# ROD ana sayfa kartı + oyun sayfası — iş emri (2026-12-04, sahip isteği ROD şefi üzerinden)

Repo ~/projects/zepleron-website, origin/main'den YENİ dal `rod-kart`. Uygulama/test aiteam ile Codex; sen kontrol et. main'e itme; denetçi PASS'tan sonra.
ESKİ `rod-portal` dalını KULLANMA (eski paket + SDK'lı gizlilik metni; geçersiz).

## 1. Durum ve rozet
- portal/games.json `rideordie`: `status` "beta" → "web" (oyun https://zepleron.com/rideordie/play/ canlı, paket d4a332c). Oyun sayfası /oyun/rideordie/ ve /en/game/rideordie/ oyunu /rideordie/play/'den oynatmalı (diğer web oyunlarının kalıbı; yatay).
- Kartta "Mobil beta" rozeti KALKAR. Rozetler: "Çok oyunculu" (tag "online" zaten var) + gerekiyorsa "Yeni" (diğer yeni oyunların mekanizması: released/build_updated alanları — `released` 2026-12-04).
- Eski mağaza bağlantıları YANLIŞ (eski Unity oyunu): `com.alphagames.RideOrDie` Play test linki ve TestFlight linki KALDIR. Native Android Play kapalı testte → bağlantı yok; isterse kısa "Yakında Android / Android coming soon" metni (bağlantısız). Play düğmesi koyma.
- Reklam: main'de AdSense yok; adsense-hazirlik dalındaki NO_AD_GAMES'e dokunma (rideordie zaten orada).

## 2. Metinler (tr/en: tagline, desc, how, story, faq, updated)
"Tarayıcı sürümü yolda", "Android ve iOS beta", "20'ye kadar sürücü" gibi eski iddiaları kaldır. Yalnız doğrulanmış olgular:
web'de tarayıcıda oynanır (klavye + dokunmatik), tek oyuncu (botlara karşı) ve çevrimiçi hızlı maç, 4 harita (PARK, ÇÖL, BUZUL, TAPINAK),
hesap gerekmez, ilerleme tarayıcıda. Oyuncu sayısı gibi bir sayı yazacaksan ~/projects/ride-or-die/docs/ içinden kaynak göster; bulamazsan yazma.
Kısa, sade; diğer oyun kayıtlarının üslubu. Taslağı rapora koy (ROD masası görecek).

## 3. Önizleme videosu
Mevcut `ride-or-die.webm/mp4` gerçek oyun değil (mağazada olmayan neon şehir/kubbe haritası) → KALDIR, kartta/oyun sayfasında video oynamasın.
Yerine statik poster: ~/projects/ride-or-die/store/screenshots/09-tapinak.png (ya da 04-shield-skill-park.png). Kalıp için Quiver'ın `preview` biçimine bak
(sq/wide poster); kart oranlarına göre kırp/ölçekle, jpg/webp, makul boyut (<150 KB). ROD deposunda dosya değiştirme, kopyala.
Gerçek klip (store/promo/rod-hero.mp4+webm+poster) sonra gelecek; o zaman video geri eklenecek — yapıyı buna hazır bırak.
Kullanılmayan eski video dosyalarını repodan sil (başka yerde referans yoksa).

## 4. Kontroller
build.py temiz; check script'leri; sitemap'e /oyun/rideordie/ girdi mi; ana sayfa kartı TR+EN ekran görüntüsü (390 ve 1366, kırpılmış) — rozetler ve poster;
oyun sayfası iframe /rideordie/play/ açılıyor (CSP çakışması yok). Kanıt: /storage/emulated/0/Download/rod-kart/.
Rapor: dal + commit + metin taslağı + görüntüler.
