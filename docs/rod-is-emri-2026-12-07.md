# ROD — iki iş (2026-12-07, ROD şefi; A sahip isteği)

## A) Portal oyun sayfası: 'Oyunu kapat' (X) ve 'Ana sayfa' (#backto, gp-nav.js) üst iki köşeye
- Dal: origin/main'den `oyun-kontrol-kose`. Yanlışlıkla dokunmayı azaltmak için iki kutucuk ekranın ÜST iki köşesine (hangisi sol/sağ: mevcut düzene ve oyunların HUD'una bak, öner; sağ üstte çoğu oyunda duraklat var).
- Kurallar: güvenli alan (env(safe-area-inset-*)), hedef ≥48 dp, kontrast ≥4.5:1, oyunun HUD'unun üstüne binmesin. ROD yatay ve sağ üstte oyun içi DURAKLAT var → çakışma olmamalı.
- Tüm oyunlar için ortak denetim → REGRESYON YOK: her web oyununu (ana sayfa listesindeki status=web hepsi) yatay ve dikey telefon (915x412, 412x915) + masaüstü (1366x768) aç, köşelerdeki kutucukların oyun düğmeleriyle çakışmadığını ekran görüntüsüyle göster; çakışan oyun varsa listele (oyun başına konum ayarı gerekiyorsa öner).
- ui-standard: `uiq lint` / mümkünse `uiq probe`; ölçülemeyeni UNKNOWN yaz.

## B) ROD web paketi 690c73d + gizlilik güncellemesi — HAZIRLA, YAYINLAMA
- Paket: ~/projects/ride-or-die/dist/rideordie-play-690c73d.zip, sha256 1a4b1e45162423100cbb931fac3e0b2f99679fd98071fd626915f8f23fd8d1b3 (Orkestratör doğruladı). rod_play_install.py --dry-run (yerelde) sonucu.
- Gizlilik: site/rideordie/privacy/index.html'e ride-or-die commit 3f38440 değişikliği (docs/rod_privacy_v2.md TR §4 / EN §3: rapor varsayılan kapalı, ilk açılışta bir kez sorulur, 'Gönder/Send' sonrası gider; nota kişisel bilgi yazmayın). Yalnız bu fark; `git -C ~/projects/ride-or-die diff 4f6900b 3f38440 -- docs/rod_privacy_v2.md`. Yürürlük tarihi yayın günü. Dal `rod-gizlilik-v2b`.
- Yayın sırası: ROD 'rod-base /v1/consent açıldı' deyince → denetçi PASS → gizlilik main + paket sunucuya (önceki paket --prev'e) AYNI ANDA. Sunucu SSH öncesi bana yaz (sahip bildirimi).
Rapor: A ve B ayrı; dal+commit+kanıt yolu.
