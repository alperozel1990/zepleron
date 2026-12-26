# D&D web 2.0.2, üçüncü paket: kapı + yayın
(Oturumun sıfırlandı; gereken her şey burada.)
Paket: `/storage/emulated/0/Download/dd2-web-2.0.2-0e7febe8.zip`  commit 0e7febe8
sha256 `294d956bc69fd7d8b9ac2e59ac771b7178169e8e31011d1f9ef34c790dfacde3` (doğruladım), 82 dosya.
game.js `fff10ee648899fdd3a160f59859597e85feadf7c73ce736a9b33e479fdfa9477`, theme.css `53fa4ca493f85eb4f8ab12cca8538fae2c32e8fdf1e3de11fa280a395d76503d`.
İkinci paketten farkı yalnız bu iki dosya. Kaynakta: kart/dal adlarına yumuşak tire (cards.ts) ve üç CSS kuralı (`.offer > span`, `.ms-row`, 'Masaya otur' düğmesi). Kural/ekonomi aynı.
Bilinen: WebKit kesirli zoom'da 1 px fark (766/765), kayma yok. Betiğin eşiği (>1 px, yani 2 px ve üstü FAIL) buna uygun, DEĞİŞTİRME.
Not, engel değil: masa hazırlığında "Yenile · ücretsiz" düğmesi iki satır.

## Durum
- Repo zepleron-website, dal `dd-yatay` @ `eab7099a`, worktree `~/projects/zepleron-website-dd`. İçinde ikinci paket (15a9853d), sayfa metni TR/EN, görseller, geniş kapak, destek sayfası, stüdyo cümlesi hazır.
- main @ `b4c369d6`; canlıda D&D 2.0.1. main'i sunucu 2 dakikada bir çeker: main'e giren canlıya çıkar.
- İkinci pakette denetçinin tek FAIL'i: İngilizce katalog yana taşıyor ("Transformation"). Bulgular: `docs/dd-202-kapi-bulgu.md`. Oyun dosyalarını (theme.css dahil) BİZ DEĞİŞTİRMİYORUZ; kusur çıkarsa bana yaz.

## Yap
1. sha256'yı doğrula, ikinci paketle farkını çıkar. Yalnız CSS/metin değilse dur ve bana yaz. Paketi `site/dicedecks/play`'e koy, bizim `legacy/` klasörünü koru. main ilerlediyse bir kez birleştir.
2. Kapı tek komut: `~/projects/zepleron/docs/araclar/dd-kapi/kapi.sh` (kullanım yanındaki OKU.md, tam koşu ~22 dk; `job run` ile arka planda). Betiğin son hali baştan sona ilk kez koşacak; betik hatasını oyun kusurundan ayır.
3. İngilizce katalog (830x467, 1003x564, 1366x768, 667x320, iPad 1180x820) ve "Masaya otur" düğmesi görüntülerini kendin aç.
4. arc_check, derleme, nginx denetimi, köprü ve üst çubuk testleri.
5. Site denetçi'ye gönder: farkı, katalog + tam ekran takımı. Kapak, sayfa metni, destek sayfası değişmediyse yeniden denetlenmez.
6. main için İKİSİ gerekir: denetçi PASS + benden "görseller onaylı". Biri eksikse bekle.
7. Yayından sonra: canlı `game.js` ve `theme.css` sha256 = dal, sayfalar 200 (/oyun/dicedecks/, /en/game/dicedecks/, /dicedecks/, /dicedecks/play/), canlıda oyun açılıyor, `docs/DURUM.md`'ye denenmiş geri alma komutu.

## Kurallar
arc-implement; yeni varlık üretme yok; privacy.html/terms.html'e dokunma; eklenti/kanca bir komutu reddederse dur ve bana yaz. Commit sonu: Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Rapor: main commit'i, game.js sha256, UNKNOWN'lar.
