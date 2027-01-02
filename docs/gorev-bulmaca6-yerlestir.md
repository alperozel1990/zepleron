# İş emri: 6 bulmaca siteye, AŞAMA 1 (T307, 30 Ara) — dal + site kapısı; main'e/canlıya ALMA
Oyunlar: sontas, fener, korbuz, kilim, sozyolu, merdiven. **tekrota girmez** (taslak kalır). Sahip onayı 29 Ara 23:47.
Oku: bu dosya; `docs/araclar/bulmaca7-kapi/kapi.sh` ile `olc.py` başı; `~/projects/puzzle-1/docs/site/teslim.md`. Standart §1–6: `docs/web-cikis-dugmesi-standardi.md`. arc-implement + arc-check.

Worktree `~/projects/zepleron-website-bulmaca7`, dal `bulmaca7-web` `817f9ef4`: canlı main `fefb993b` + ızgara düzeltmesi `d4f240af` + hazırlık. D&D 2.0.2 (`dd-202-yayin*`) GİRMEZ.

1. **Paket beklemesi:** PuzzleGroup1 10:52'den beri geniş kapakları yeniliyor (`90335b6`, yazı karartma bandının üstüne alındı; benim isteğim). `release/` şu an yarım. Paketler durulmadan (git'te commit'li ve `--kontrol` TAMAM) yerleştirme. `play/` dosyaları `43d4462` paketiyle (commit `856c3a4`) AYNI olmalı; fark varsa dur, yaz. Beklerken oturumu açık tutma: durumu raporla (DEVAM).
2. **Yerleştir:** `bulmaca_yerlestir.py <id>`; VERSION.json özetleri tutsun. **Oyun başına ayrı commit** (biri kalırsa ötekiler onsuz çıkabilsin). Bir oyunu çıkarmanın komutunu bir kez dene ve yaz.
3. **Site kapısı, yalnız gömülü hal** (bulmaca masasının oyun içi ölçümü tekrarlanmaz): ~1000×564, 873×491, 830×467, Büyük pencere, 1920×1080, 360×800, telefon yatay, tablet; TR+EN; çıkış standardı 1–6; konsol/CSP 0; yazı ≥12; kaydırma yok. `kapi.sh --oyun sontas,fener,korbuz,kilim,sozyolu,merdiven`, sonra `uiq-ozet.py`; oyun başına karar 27/27.
   Uzun koşu `job run` ile. **Ortak kilit `~/projects/puzzle-1/.tmp/agir.lock`**: kapi.sh yalnız moto-agir.lock alıyor, onu da parça başına al. Oturumu bekleyici olarak açık bırakma.
4. **Site tarafı:** ana sayfa + Bulmaca + Tek kişilik ızgarası 6 oyunla (1366, 1180, 360; TR+EN); geniş kapaklarda site adı kapak yazısına binmiyor (görüntüyü aç). 6 oyun sayfası TR+EN 200, `noindex` yok (yalnız `/play/`), sitemap, hreflang; tekrota hiçbir yerde görünmüyor. nginx kontrolü temiz.
5. zp puan/görev listesi KAPSAM DIŞI.
6. **Telefon ölçümü hazırlığı:** D&D (`dd-202-yayin-2` `df7c4d74`) + 6 bulmacayı birlikte gösterecek, main'e gitmeyecek bir deneme dalı (`olcum-stage`) hazırla, push'lama; pr-stage'e KOYMA (önce bana yaz). Mobile Worker açılınca tek telefon kilidinde önce D&D, sonra altı bulmaca ölçülecek.

Rapor (kısa): commit'ler, oyun başına kapı sonucu, kalanlar, geri dönüş komutu, kanıt yolu.

## Ek (30 Ara 11:00)
Paketler duruldu: puzzle-1 `d2b4da9` (10:57), altı oyunun `play/`, `kare/`, `site.json` dosyaları `856c3a4` ile aynı (git diff boş); yalnız geniş kapaklar değişti. Beklemeden yerleştir (`--kontrol` yine şart). Geniş kapakları ve 36 kareyi şef açıp baktı, kusur görmedi: `/storage/emulated/0/Download/bulmaca7-yayin/{kareler-tr,kareler-en,genis-kapaklar}.jpg`.
Yayın öncesi kalan varlık şartı (PuzzleGroup1): yeni geniş kapakların assetqa sonucu; 36 kare `raw-game-screenshot-v1` + sahip bakışı.

## GÜNCEL KAPSAM (30 Ara 11:02, T5) — yukarıdaki "tekrota girmez" kaldırıldı
- **YEDİ oyunun hepsi** dala yerleşir ve kapıdan geçer. Yayına hazır (KAPI GEÇTİ, geniş kapak assetqa C-003 ACCEPTED): tekrota, sontas, korbuz, kilim, sozyolu, merdiven.
- **fener**: yayını BEKLER (geniş kapak REVIEW_REQUIRED). Commit'i EN SONA koy; onsuz yayın çıkabilsin.
- Izgara ölçümü 6 oyunla (fener'siz) ve 7 oyunla. 3. ve 4. maddelerdeki oyun listesi ve "tekrota görünmüyor" şartı buna göre değişir.
- Paket kaynağı kod `90335b6`; VERSION.json sha256 başları: tekrota 84765d84, sontas 463108d7, korbuz b845a149, kilim c0a3dcd8, sozyolu b99809aa, merdiven bdd67191, fener 48b7a9e2. play/ 43d4462 ile aynı (şef doğruladı).

## Kapı düzeltmesi (şef, 30 Ara 11:12) — 320/340 px kararı
`olc.py` "çevrilmiş" görünümü 844×340 → 340×844, 667×320 → 320×667 yapıyordu. 340/320 Safari çubuklu YÜKSEKLİK; o telefonlar dikeyde 390 ve 375 geniş. `CEVRIK` eklendi: 390×664, 375×547. **48 px eşiği değişmedi, FAIL yok sayılmadı**; iki görünüm yedi oyunda yeniden ölçülür (eski sonuçlar `bulmaca7-yayin/eski-cevirme/`, eski betik `olc.py.once-t180`). Yeni ölçüde FAIL çıkarsa gerçek FAIL'dir.
Bilinen sınır (rapora yaz): 320/340 px genişlikte dikey telefon standart görünümlerde yok; Tek Rota karesi orada 43/46 px. Denetçi bu düzeltmenin yerinde olup olmadığına ayrıca baksın.

## Kapı bulguları ve kararlar (şef, 30 Ara 11:25, T6)
- **Gerçek kusur, yeni paket bekleniyor:** merdiven (375×547'de satır 25 px, 390×664'te 42 px), kilim (tablette tahta 454×454). Yeni paket gelince yalnız bu ikisi 27/27 baştan.
- tekrota ve merdiven alt metinleri aynı pakette düzelecek (`puzzle-1/docs/site/alt-metin-duzeltme.json`); games.json'u elle değiştirme. tekrota'da play/ aynı kalırsa kapı sonucu geçerli.
- 44–46 px tahta hücresi (fener, kilim, sozyolu, merdiven; yalnız iPhone görünümleri): Koordinasyon'a soruldu. **Yanıt gelene kadar FAIL kalır, eşiği değiştirme.**
- fener kapağı onaylandı: yayına hazır sırasında, yalnız üstteki karar bekliyor.

## T311 kararı ve yeni koşu (şef, 30 Ara 11:27)
- Alper 42 kareyi ve bütün kapakları onayladı (11:17).
- Koordinasyon: 844×340 ve 667×320 iPhone görünümünde TAHTA hücresi/satırı ≥44; düğmeler ve öbür görünümler 48. Kapıya işlendi (`TAHTA_ESIK`; yalnız data-hit cell/row/grip, harf tuşları 48). Eski betikler `*.once-t311`, eski sonuçlar `bulmaca7-yayin/eski-esik48/`. 48'in altındaki her hedef yine "uyarı" olarak yazılır.
- `b7-kapi` durduruldu; **`b7-kapi5` yalnız beş oyunu ölçüyor**: fener, sozyolu, tekrota, sontas, korbuz. kilim ve merdiven yeni paket gelene kadar ÖLÇÜLMEZ. İşin sonu: `ozet.txt` içinde KOSU-BITTI.
- Koşu bitince: beş oyunun tablosu, uiq özeti, görüntü kontrolü. tekrota'nın yalnız alt metin değişen yeni paketi gelirse yerleştir (play/ aynıysa ölçüm geçerli).
- Yayın dalı beş oyunla çıkabilmeli: kilim ve merdiven commit'leri olmadan sürümün nasıl alınacağını hazırla (taslak'a geri alma komutu ya da sıralama), ızgarayı 5 oyunla da ölç.

## T180 sonucu ve sonraki tur (şef, 30 Ara 11:37)
Kapı (beş oyun): tekrota, korbuz, fener 27/27; sontas, sozyolu 1920×1080'de küçük tahta (576/1048, 528×574/1048). Şef görüntüye baktı: iki kusur da gerçek.
Ortak kusur (yedi oyun): 830×467'de Seviyeler ekranında yatay kaydırma çubuğu, son sütunun kenarı kırpık (dikey çubuk genişliği hesaba katılmıyor). **Bu düzelmeden HİÇBİR bulmaca yayınlanmaz**; tekrota/korbuz/fener PASS'i bu yüzden yeterli değil.
Yayın dalı: `bulmaca5-yayin` `86bfda7d` (beş oyun). `ded32af` (11:34) kilim+merdiven paketleri ve tekrota metni var ama kabuk düzeltmesi yok: yerleştirme, yedili yeni paketi bekle.
Yeni paket gelince TEK işte: (a) `olc.js`'e iç kaydırma alanında yatay taşma denetimi ekle (scrollWidth > clientWidth → FAIL), önce ESKİ paketle 830×467'de FAIL verdiğini göster; (b) yedi oyunu yayın dalına yerleştir; (c) yedisi 27/27 baştan; (d) geri dönüşü geçici kopyada dene; (e) `olcum-stage`'i yenile. Şefin ek notları ayrı mesajla gelmez, bu dosyadadır.

## Ara tur (şef, 30 Ara, T312): yeni kusurları TEK SEFERDE toplamak için
PuzzleGroup1 üç paket verdi: kilim 234b2771, merdiven b5362116, tekrota 0a12c3b7 (VERSION.json başları). Yedi oyunluk kabuk düzeltmesi (Seviyeler ekranı) daha sonra gelecek; kilim ve merdiven masaüstünde hiç ölçülmedi, şimdi ölç ki o pakete girsin:
1. `olc.js`'e iç kaydırma alanında yatay taşma denetimi ekle; eski fener paketiyle 830×467'de FAIL verdiğini göster.
2. Üç paketi `bulmaca5-yayin` dalına yerleştir (oyun başına commit; dal yedi oyunlu olur).
3. kilim ve merdiven 27 iş baştan (`job run`, ortak kilit). Öbür beşinde yalnız Seviyeler ekranı, beş masaüstü görünümünde (TR yeter): hangi görünümlerde kayıyor.
4. Rapor: yeni paketi bekleyen kusurların TAM listesi, oyun ve görünüm adıyla. Merdiven'de uçlar açılınca küçülen orta satırlar data-hit taşımaz, hedef sayılmaz (kapalı olduklarını doğrula, görüntüsüne bak: okunuyor mu).
main'e/canlıya/pr-stage'e dokunma. Koşu sürerken DEVAM turlarında yalnız `ozet.txt` sonuna bak.

## T313 kararı (Koordinasyon, 30 Ara; sahip değiştirene kadar)
Kelime Merdiveni HARF tuşları yalnız iPhone SE dikeyinde (375×547) ≥44×44. Kapıya işlendi (`TUS_ESIK`, yalnız merdiven + tel-667x320 + cevrilmis + data-hit=key; tuşların üst üste binmesi artık denetleniyor). (T314: silme tuşu da, yalnız harflerle aynı satırdayken; araç konumdan anlar.) Menü, İpucu, Geri al, çıkış ve Android'de harf ve silme tuşları 48. Henüz koşulmadı.
Yedili paketin kapısında ekle: 375×547'de harf tuşuna bas → harf yazıldı, silme tuşuna bas → harf silindi, komşu harf yazılmadı (TR+EN); geçmezse istisna geçersiz. pr-stage'e telefon ölçümü için yükleme serbest (önce stage'i kullanan var mı bak, yedekle).
**Paket gelmeden iş açılmaz.**

## YEDİLİ PAKET KAPISI (şef, 30 Ara, T315) — tek iş, sırayla
Paket: puzzle-1 kod `4fe8db4`; VERSION.json başları: tekrota 4de62946, sontas 4f5461ad, fener 943af0f7, korbuz 20470324, kilim b822bbdc, sozyolu 71421b7c, merdiven b2a6d617. Kare ve kapaklar onaylı olanlarla aynı (yerleştirirken doğrula).
1. `bulmaca5-yayin` dalına yedisini yerleştir (oyun başına commit). Güncel origin/main üstünde olduğunu doğrula.
2. Yedisi 27/27 BAŞTAN (189 iş, `job run`, ortak kilit; eski sonuçları arşivle, karışmasın). `olc.py/olc.js` T313–T314 ile değişti ve henüz koşulmadı: önce tek işle dene (merdiven tel-667x320).
3. merdiven 375×547 TR+EN: harf tuşu → harf yazıldı; silme tuşu → harf silindi, komşu harf yazılmadı. Pakette tuşların 48 olduğu söyleniyor; öyleyse istisna kullanılmıyor, yaz.
4. Izgara yedi oyunla kısa doğrulama (1366, 1180, 360; ölçüm yeter). nginx, sitemap, hreflang, `noindex` yok, arc.
5. Geri dönüşü geçici kopyada DENE: tek oyunu çıkarma ve hepsini geri alma.
6. `olcum-stage` = D&D `dd-202-yayin-2` + yedi oyun; kapı geçerse pr-stage'e yükle (önce orada başkasının işi var mı bak, yedekle), stage'in açıldığını HTTP ile doğrula.
Koşu sürerken DEVAM turunda yalnız `ozet.txt` sonuna bak. Rapor: oyun başına tablo + kalan. main'e/canlıya dokunma. Bitince denetçi başlar (`ekip/gorev-bulmaca7-denetim.md`).
Not (13:35): telefon ölçümünü "Zepleron masaüstü layout" yapıyor (`gorev-telefon-olcum-30ara.md`); D&D sırasında ortak kilidi tutar, `b7` koşusu o ara bekler (normal, öldürme). Stage'e yükleme D&D ölçümü BİTTİKTEN sonra: şu an ölçülen D&D stage'de. Şef haber verir.
Not (13:48): D&D telefon ölçümü BİTTİ, kilit bırakılıyor. **pr-stage'e yükleme serbest**: `olcum-stage` `d21d025b`; yükle, yedi oyun sayfası + `/play/` + D&D damgası 0e7febe8 için HTTP doğrula. Sonra kapının kalanı, ızgara, uiq, son tablo.
Not (13:52): canlı main artık `df7c4d74` (D&D 2.0.2). Bulmaca dalı yayından önce bunun üstüne taşınır (birleştir + build), denetçi o halini görür.

## Yayın adayı (şef, 30 Ara 14:00)
Kapı 189/189, 0 FAIL. Aday **`bulmaca-yayin` `6c431195`** (birinci ebeveyn df7c4d74, ağaç `d21d025b`). `d21d025b` doğrudan main'e ALINMAZ: ilk ebeveyni bulmaca dalı, `revert -m 1` D&D'yi geri alırdı.
Kalan: denetçi (T307), gerçek telefon (T191). Sonra main düz ilerletme, nginx, canlı doğrulama. Geri alma: `git revert --no-edit -m 1 6c431195` (denendi).
**Tek oyunu çıkarma (sontas ve sozyolu ile denendi):** `games.json`'da status `taslak`; `site/<id>`, `site/oyun/<id>`, `site/en/game/<id>`, `site/assets/portal/kare/<id>` sil; `python3 portal/build.py`; ızgarayı yeni sayıyla kısa ölç; denetçi delta.
- Denetçi (30 Ara 14:07): yedi oyun PASS (`6c431195`). Kalan tek şart T191 telefon ölçümü.

## YAYINDA (30 Ara 15:22, T307)
main `6c431195`; yedi bulmaca. Kapı 189/189, denetçi PASS, telefon T191 PASS. Canlı: 14 sayfa + 7 play dosyayla aynı, görsel eksiği 0, yedi oyun başsız Chromium'da oyuna kadar açıldı, konsol 0, öbür oyun sayfaları aynı. Kanıt docs/kanit/bulmaca-canli-30ara/.
Geri alma: `git revert --no-edit -m 1 6c431195 && git push origin main && ssh web /usr/local/bin/zepleron-autopull.sh` (nginx de döner; yedek web:/root/yedek-nginx/zepleron-2026-12-30-once-bulmaca).
Bilinen kusur: Opera yatay 62 px kayma (T192), canlı Capy Knots'ta da var → `gorev-opera-kayma.md`.
