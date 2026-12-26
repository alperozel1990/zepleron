# İş emri: yeni oyun Motorcycle (`motorcycle`) — YALNIZ HAZIRLIK (26 Ara)
Sahip (12:23): "sitede yayına alın. Zepleron standartlarını uygulayın layouta dikkat edin browserda uyguladığımız çözümleri uygulayın ghost button istemiyorum".
**main'e ALMA, canlıya çıkma.** Dal `motorcycle-web`, güncel origin/main'den. arc-implement + arc-check.

## Girdiler
- `~/projects/motorcycle/docs/site/motorcycle.json`, `docs/site/gorsel/`, `docs/site/README.md` (yol `/motorcycle/play/`, CSP, `no-cache`, `model/gltf-binary` gzip).
- GEÇİCİ paket: `~/projects/motorcycle/build/motorcycle-web-b4c8679.zip`. **Yayınlanmayacak** (düğme zeminleri ve büyük ekran ölçeği düzeltiliyor). Yalnız deneme için.
- Görseller henüz sahip onaylı DEĞİL ve assetqa kararı yok: dalda/denemede kullan, canlıya çıkmaz.

## İş
1. Eşik'teki gibi: games.json kaydı (`shell.game_exit` + `confirm_exit`, `orientation: landscape`, `app_legal:false`), sayfalar, görseller, nginx play bloğu (README'deki CSP + no-cache), çerez sayfasına `motorcycle.v1`.
2. Deneme adresine (pr-stage) koy. Geçici pakette YALNIZ hafif duman kontrolü: sayfa açılıyor, `ready` sonrası site ×/ev kalkıyor, CSP ihlali 0. Tam ölçüm matrisi YOK (yeni paket gelince).
3. Alanlarda/görsellerde eksik ya da uymayan varsa listele.

Telefon belleği: aynı anda tek ağır iş; tarayıcı/sunucuyu kapat.

## Rapor
Dal + commit, deneme adresi, eksik alan listesi.

## Ek (26 Ara, T64)
- Denemede `b4c8679` yerine `~/projects/motorcycle/build/motorcycle-web-1b83cf9.zip` kullan, sha256 `efd5603bf2f176e6a4c0b1de88a0c73a1bfd248ff2bc7de65ef8614a6fe72be6`. Web kapısı PASS'i henüz yok: main'e ALMA.
- Görseller yenileniyor (80afade: menü kareleri; geniş kapak yeniden çekiliyor): güncel `docs/site/gorsel/` dosyalarını al.

## Ek (26 Ara, T67)
- `1b83cf9` YAYIN ADAYI DEĞİL (P1: yarışta dikeye çevrilince çevirme ekranındaki çıkış düğmesi oyunu kapatmıyor; düzeltiliyor). Deneme hazırlığında kullanılabilir, main'e ALINMAZ. Tam kapıda bu durum (yarış içinde dikeye çevir → çıkış) ayrıca ölçülecek.

## Durum (26 Ara, T162 sonu; oturum sıfırlandı, sonraki iş için devir)
- Worktree `~/projects/zepleron-website-moto`, dal `motorcycle-web` (043e7f47 görseller, 5b6acb41 GEÇİCİ 1b83cf9 paketi: main'e gitmez). Kanıt `/storage/emulated/0/Download/motorcycle-deneme/`.
- Açık: telefon yatayda başsız tarayıcıda tam ekran ~4 sn sonra kapanıyor (dokunuşla geliyor, neden UNKNOWN): tam kapıda bak. `zp.js` oyun listesinde Totem Quest, Capy Knots, Eşik, Motorcycle yok (özellik kapalı; açılmadan eklenmeli).

## Ek (26 Ara, T71)
- `bcfe5fa` ALINMAYACAK ("Ekranı yan çevir" metniyle son paket gelecek; adı, sha256'sı, denetçi hükmüyle).
- Şimdi: (1) alt metinler ve görseller `297e304`'ten dala + denemeye (oyun paketi değişmez); (2) tam ekranın ~4 sn sonra kapanması: AYNI başsız kontrolü canlıdaki yatay bir oyunda (Eşik) koş ve yan yana yaz. Orada da kapanıyorsa neden oyun paketi değil, kabuk ya da ölçüm ortamı.
- arc-implement + arc-check. main'e ve canlıya dokunma. Aynı anda tek ağır iş.

## Ek (26 Ara, T74) — SON ADAY
- Paket: `~/projects/motorcycle/build/motorcycle-web-8bb9b70.zip`, sha256 `9fed35fda40e22f1c5da4ba1ab3e09dcaa323a66262c2a074ce4a3eb33985b1a`. Önce sha'yı doğrula, dala koy (GEÇİCİ paket commit'i main'e gitmesin: temiz geçmişle hazırla), denemeye koy, Motorcycle'a haber ver (gerçek telefon tam ekran ölçümü onlarda).
- Sahip 8 görseli onayladı (13:36: "Görseller ok bu qrada"), kaynak `297e304`. `assetqa decide` kaydı Motorcycle'da işleniyor.
- Motorcycle denetçisinin web kapısı bu zip'te koşuyor; PASS'i gelmeden main'e ALMA.
- Sonra tam site kapısı: 1000×564 (ve 873×491, 830×467), "Büyük pencere", 1920×1080, telefon 360×800 ve yatay; kendi çıkış düğmesi; yarış içinde dikeye çevir → çıkış; duraklat ayarlarından çıkış önce sorar; yarı saydam ×/ev yok; yazı ≥12 px; kaydırmasız; CSP 0. Ölçümü 1–2 dk'lık parçalara böl, başka ağır iş koşarken başlatma.

## Durum (26 Ara, T163)
- Dal `motorcycle-web` @ `06959c0c`: görseller + alt metinler `297e304`'ten; oyun paketi hâlâ GEÇİCİ `1b83cf9` (main'e gitmez). Denemede.
- Tam ekran düşüşü Eşik'te de var (canlı + deneme), ara sıra; `dusus.py ... uzun` ile Motorcycle 1/5, Eşik 3/10, boş sayfa 0/5; `duman.py telefon en` Motorcycle 0/3, Eşik 1/3 (`OYUN=esik`). Pakete özgü değil; kök neden UNKNOWN. Kayıt: `/storage/emulated/0/Download/motorcycle-deneme/tam-ekran-297e304/`.

## BEKLEME (26 Ara, sahip, Motorcycle notu)
Sahip: "son işlerden sonra beklemeye geçin bem devam diyene kadar". **Sahip "devam" diyene kadar CANLIYA ALMA, main'e merge ETME.** Süren stage işi (T164) bitebilir; yeni iş açma. `8bb9b70` web kapısı hükmü henüz yok ("devam" gelince Motorcycle yazacak). Görseller assetqa ACCEPTED (`24797fd`).

## Durum (26 Ara, T164): site kapısı 8bb9b70
- Dal `motorcycle-yayin` @ `39af13f2` (9acacb42 site + 39af13f2 paket; temiz geçmiş, geçici paket yok). Eski dal `motorcycle-web` kullanılmaz. Denemede, 147 dosya aynı.
- Kapı koştu, kanıt `/storage/emulated/0/Download/motorcycle-yayin/8bb9b70/`; betik `docs/araclar/motorcycle-kapi/kapi.sh` + `olc.py`.
- main için kalan: sahibin "devam"ı, Motorcycle denetçisi PASS'i, Site denetçi PASS'i. Worktree `~/projects/zepleron-website-moto` yayına kadar kalır.

## Durum (26 Ara, T164 BİTTİ)
- Aday `8bb9b70` denemede; dal `motorcycle-yayin` (`9acacb42` site, `39af13f2` paket). `motorcycle-web` dalı KULLANILMAZ (geçici paketler). Site kapısı: ölçülen görünümlerde FAIL yok; gerçek telefon tam ekran, iOS/Safari/Firefox UNKNOWN. Kanıt `/storage/emulated/0/Download/motorcycle-yayin/8bb9b70/`, betik `docs/araclar/motorcycle-kapi/kapi.sh`.
- "devam" gelince: Motorcycle denetçisinin PASS'i + gerçek telefon ölçümü (Motorcycle) → Site denetçi → main/canlı → canlıda oynama kontrolü.

## Ek (26 Ara, T76) — sahip "Devam" dedi
Motorcycle oyun kapısı PASS (d414b03). Site denetçi turu verildi (`docs/ekip/gorev-motorcycle-denetim.md`); dal güncel main'in üstünde. CANLIYA ALMA: Motorcycle'ın telefon ölçümü (tam ekran 30 sn, uygulama değiştirip dönme, Android Geri, sonuç ekranında çıkış) gelmeden main'e merge yok.

## Durum (26 Ara 15:24, denetim bitti)
- Site denetçi VERDICT PASS `39af13f2` (`docs/ekip/motorcycle-denetim-1.md`). Kalan tek şart: Motorcycle'ın gerçek telefon ölçümü.
- Ölçüm PASS yazınca: origin/main ilerlemediyse `motorcycle-yayin` main'e düz ilerletme (ilerlediyse rebase + build + denetçi delta); sunucuda nginx ayarı AYRICA uygulanıp yeniden yüklenmeli; canlıda oynama kontrolü (yatay + masaüstü, sha eşliği, çıkış). Geri alma: `git revert --no-edit 4141c5f4..39af13f2 && git push origin main` + nginx.

## YAYIN (26 Ara, T77)
Şartlar tamam: sahip onayı (12:23, "Devam" 15:20), Motorcycle oyun kapısı PASS, gerçek telefon ölçümü GEÇTİ (`~/projects/motorcycle/docs/kanit/telefonweb/rapor.md`; NOT_RUN: sonuç ekranında yatayda çıkışa basmak), site denetçi PASS `39af13f2`.
1. YALNIZ `39af13f2` (zip sha256 `9fed35fd…985b1a`) canlıya. origin/main ilerlemediyse düz ilerletme; ilerlediyse DUR, rebase + build yap ve rapor et (denetçi delta gerekir), yayınlama.
2. Sunucuda nginx ayarını ayrıca uygula (önce yedek, `nginx -t`, reload). games-1'de `docker logs --tail` YASAK.
3. Canlıda kontrol: TR/EN oyun sayfası, `play` dosyaları sha eşliği, yatay telefon + masaüstünde oyun gerçekten açılıp yarış sürülüyor, çıkış sayfaya döndürüyor, site ×/ev yok, CSP/konsol hatası 0; diğer oyun sayfaları ve ana sayfa bozulmamış.
4. DURUM.md'ye satır; geri alma komutu (site + nginx) rapora.

## Durum (26 Ara, T165): CANLI
- main `39af13f2` (15:30), DURUM satırı üstünde. Worktree kaldırıldı. Kanıt `/storage/emulated/0/Download/motorcycle-yayin/canli-39af13f2/`.

## Durum (26 Ara 15:30) CANLIDA
main 39af13f2 (+DURUM 74291b96); canlı kontrol PASS; geri alma ve kanıt T165 raporunda: `git revert --no-edit 4141c5f4..39af13f2 && git push origin main` (nginx ~2 dk içinde kendiliğinden döner; yedek web:/root/yedek-nginx/zepleron-2026-12-26-once-motorcycle). Kanıt /storage/emulated/0/Download/motorcycle-yayin/canli-39af13f2/.
