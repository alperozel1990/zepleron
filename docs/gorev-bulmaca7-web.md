# İş emri: 7 bulmaca oyunu (PuzzleGroup1 T1, 30 Ara) — AŞAMA 1: YALNIZ HAZIRLIK
Sahip onayı (29 Ara 23:47): "Sabaha kadar hepsini zepleronda yüklenmiş istiyorum." Kapı atlanmaz. **Bu aşamada main'e ve canlıya dokunma.**
Kaynak: `~/projects/puzzle-1/docs/site/is-emri.md` (id/ad tablosu, paket kalıbı) ve `docs/site/STANDART.md`. Site kontrol listesi: site deposu `docs/yayin-kontrol-listesi.md`; çıkış standardı `~/projects/zepleron/docs/web-cikis-dugmesi-standardi.md`. arc-implement + arc-check.

Dal `bulmaca7-web`, ayrı worktree `~/projects/zepleron-website-bulmaca7`, güncel origin/main'den. Örnek kayıt: `capyknots`.
1. **nginx:** 7 `play` bloğu (CSP `connect-src 'none'`, no-cache, `X-Robots-Tag: noindex` YALNIZ `/play/` için) + `/<id>/` → oyun sayfası 301. nginx kontrolü temiz.
2. **games.json iskeleti:** 7 kayıt, iş emrindeki alanlar. Metin/görsel paketteki `site.json`'dan gelecek; uydurma, eksik alanı belirgin işaretle.
   - Oyunlar TEK TEK açılabilsin: paketi gelmeyen oyun ana sayfa, site haritası, sayfa, listelerde GÖRÜNMESİN (biri takılırsa ötekiler beklemez). Var olan bir alan bunu yapıyorsa onu kullan.
   - Oyun sayfasına geçici `noindex` KOYMA/canlıya çıkarma: Quiver, RoD, BTN sayfaları bu yüzden 5 haftadır Google dizininde yok.
3. **Çerez sayfası** satırları (TR+EN): `localStorage['<id>.v1']`. **zp oyun listesi** gereği (özellik kapalı olsa da liste tutarlı).
4. **Yerleştirme betiği:** `~/projects/puzzle-1/release/<id>/` (play/, img/, kare/, site.json, VERSION.json) → site; sha denetimi, tek komutla 1..7 oyun. Sahte küçük bir paketle yerelde dene, commit etme.
5. **Kapı betiği** `~/projects/zepleron/docs/araclar/bulmaca7-kapi/`: motorcycle-kapi/rod-kapi'den; 7 oyunu tek koşuda alır, oyun/görünüm başına sonucu dosyaya yazar, kaldığı yerden sürer. Görünümler STANDART.md'deki tam liste. Tek Chromium açık kalıp yeniden kullanılsın, sabit bekleme yerine koşul beklensin (gece 7 oyun sığmalı); koşular 1–2 dk'lık parça. Canlıdaki Capy Knots ile bir görünümde dene.

Telefon belleği: aynı anda tek ağır iş (`~/.cache/moto-agir.lock` flock). Tarayıcıyı/sunucuyu kapat.
Rapor (kısa): dal + commit, arc/nginx/build sonucu, kapı betiği komutu ve oyun başına tahmini süre, PuzzleGroup1'den eksik girdiler (alan adıyla).

## Ek (30 Ara, T2, Koordinasyon şartı)
- Dal tabanı origin/main `808e8105`; `site-birlesik` (8c92f55) içeriği GİRMEZ. Yayından önce `git log 808e8105..bulmaca7-web` yalnız bu işin commit'lerini gösterir.
- Kapı ve sonuç her oyun için AYRI (ölçüm tek koşuda olabilir, PASS/FAIL tablosu oyun başına).
- **zp oyun listesi KAPSAM DIŞI:** 3. maddenin zp kısmını uygulama; yaptıysan geri al. Yalnız "gerekli mi, neden" diye yaz.

## Durum (30 Ara 00:15) Aşama 1 BİTTİ
- Dal `bulmaca7-web` `370e1024` (taban 808e8105; oyunlar "taslak", sitede görünmüyor). Paketler PuzzleGroup1'den oyun oyun gelecek; `release/` henüz yok.
- Gelince: `bulmaca_yerlestir.py <id> --kontrol` → yerleştir → deneme → `bulmaca7-kapi/kapi.sh --oyun <id>` + `uiq-ozet.py` → Site denetçi (oyun başına hüküm) → main → canlı kontrol → DURUM.md geri alma.
- Bilinen: Seviyeler ekranında çıkış–sekme arası 6 px (≥8 olmalı), PuzzleGroup1'e yazıldı.
- zp oyun listesi: bu yayında yok; güncel liste `site-birlesik` dalında, 7 oyun oraya sonradan eklenecek (Koordinasyon kararı).

## Ek (30 Ara, T3)
Paketler `release/<id>` hazır, `--kontrol` 7/7 TAMAM. Kapak son düzeltmesi, assetqa ve PuzzleGroup1 denetçisi sürüyor: oyun oyun "KAPI GEÇTİ <id> <commit>" gelecek, o olmadan main yok. Izgara ayrı işte (`gorev-bulmaca7-izgara.md`). D&D ve BTN yayını sonrası dal yeni main'e taşınacak, sonra paketler yerleşip kapı koşacak.

## Izgara bitti (T176, 30 Ara 10:10)
`d4f240af` (push'lu, main'de değil): hiçbir kart 2x1/2x2'den büyük olmuyor; 0-7 oyunla ölçüldü. Bugünkü ana sayfa yalnız 900-1279 px'te değişir (Motorcycle 4x1 kırpığı düzelir). Kanıt docs/kanit/bulmaca7-izgara/. Site denetçisi henüz bakmadı.
Açık: Kelime Merdiveni geniş kapağında site adı "Word Ladder" satırına biniyor (kapak PuzzleGroup1'in). Eskiden beri: telefonda rozet yazısı 11 px. "Yeni" rozeti: son 30 günün en yeni 2 oyunu (kesif.js NEW_BADGE); değiştirilmedi.

## Yeni taban (30 Ara, T305)
`bulmaca7-web` canlı main `fefb993b` ile birleşti (son commit dalda). Bulmacalar D&D'yi BEKLEMEZ (Koordinasyon): KAPI GEÇTİ + bizim kapı + denetçi PASS alan oyun sırayla çıkar.
