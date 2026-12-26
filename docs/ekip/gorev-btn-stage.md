# T44 — BTN ↔ Zepleron bağlama uçtan uca testi için STAGE portal (canlı zepleron.com'a YAYIN YOK, canlı sunucuya dokunma)
Depo: ~/projects/zepleron-website, dal btn-zp-link (beb5d43; T94 çıktısı). Stage portal: https://pr-stage.158-180-58-125.sslip.io
(stage portalın nasıl dağıtıldığını docs / studio-ops skill'i / registry.md'den bul; yalnız stage'e yaz).
1. btn-zp-link dalını stage portala koy (build + stage sunucusuna yükleme; stage'in kendi SDK'sı /assets/portal/zepleron-sdk.js ve stage zp host/anahtarı).
2. BTN stage web paketini yerleştir: kaynak ~/projects/buynumbers/build/web-stage/buynumbers/play/ (index.html, boot.js, game.js, icon.png,
   fonts/*, art/*.webp; ayrıntı ~/projects/buynumbers/docs/mp_release_plan.md 'MPDEV2'). Stage'de /buynumbers/play/ yolunda açılsın.
   Paketi DEĞİŞTİRME; yalnız kopyala (sha kaydet).
3. CSP: yalnız stage'de /buynumbers/play/ connect-src'ye https://btn-stage.158-180-58-125.sslip.io ve wss://btn-stage.158-180-58-125.sslip.io.
   Canlı nginx/CSP ve games.json canlı değerlerine dokunma.
4. Stage portalda hesap panelindeki 'Oyun hesabı bağla → Buy the Numbers' bağlantısı /buynumbers/play/#zp-link'i açsın.
Smoke (tarayıcı, headless Chromium ya da PC/telefon kurallarına göre telefona dokunma): sayfa açılıyor; BTN btn-stage'e misafir girişle bağlanıyor;
Ayarlar > Zepleron hesabı açılıyor (BTN paketinde varsa; yoksa raporla). Sır yazma.
Rapor: stage portal URL'leri, değişen şeyler/commit, smoke kanıtı, sahibin izleyeceği adımlar (stage portalda Google ile giriş → /buynumbers/play/#zp-link → telefondaki Dev APK kodu).
Google girişi stage'de çalışıyor mu (GIS yetkili kaynaklar listesinde stage origin var mı) MUTLAKA kontrol et; yoksa ENGEL/ONAY olarak yaz (konsol değişikliği sahibe sorulur).
