# D&D sayfası: metin ve görseller yeni oyuna uysun (dd-yatay dalı)
Kapı kararın doğru, bulgular D&D masasına gitti; yeni paket bekleniyor. Beklerken `dd-yatay` dalında bunu yap, yeni paketle TEK denetimden geçsin. main'e alma.
1. games.json dicedecks TR+EN: tagline, title, meta, desc, how, story, howto, tips, rules, dev_note, _note eski oyunu anlatıyor. Kaynak yalnız 2.0.2 paketindeki Yardım/Katalog metinleri ve oyunun kendisi; oyunda görmediğin kuralı yazma. "Kumar değil, gerçek para yok" cümlesi kalsın.
2. Günlük meydan okuma ve sıralama: sayfada vaat etme. `gunluk: true` / `skor_ofset` sayfada ne gösteriyor, 2.0.2 portala skor gönderiyor mu, bak ve yaz. Göndermiyorsa sayfadaki görünümünü dalda kapat. Sunucudaki skor verisine DOKUNMA.
3. Ekran görüntüleri (tr/en 01-03) ve önizleme videosu/posteri eski oyunsa 2.0.2'den 1280x720 gerçek oyun çekimiyle değiştir (hata ayıklama yazısı görünmesin). asset-quality/assetqa kapısından geçir. Kapak görseline dokunma; o da eski oyunu gösteriyorsa yalnız yaz.
4. Aynı eski anlatım sitenin başka yerinde (JSON-LD, blog, rehber, liste, destek sayfası) var mı ara; bulduklarını listele. Yasal metinlere dokunma.
5. arc-implement ile çalış; bitince arc_check + derleme + mevcut testler.
Rapor: değişen alanlar, bulunan başka yerler, UNKNOWN. Commit dd-yatay'da, push et; denetçiye yeni paketle birlikte gidecek.

## Ek (24 Ara, D&D masasının cevabı)
- Günlük meydan okuma, çevrimiçi sıralama ve takma ad yeni sürümde YOK, tarihli plan da yok: sayfada "yakında" dahil hiçbir vaat kalmasın.
- Güncel TR/EN metin: `~/projects/dice-decks/docs/dd2/release/listing-2.0.0.md` ve `.json` (yalnız oku; Play için taslaktır). Web'e ALMA: "ilerleme sıfırlanır" (yalnız Android güncellemesi), reklam / reklam kaldırma satın alımı ve çevrimdışı oynama gibi Android'e özgü cümleler. Sayıları (masa, kart, set) 2.0.2 oyununda ya da paket verisinde doğrula, tutmayanı yazma.
- Ekran görüntüleri: `~/projects/dice-decks/docs/dd2/release/store-2.0.0/{tr,en}`. Önce gözünle bak: web oyununun görünümüyle aynı ve yan oranı uygunsa kullan, değilse 2.0.2'den kendin çek.
- D&D'nin 3 düzeltmesi geliştiricide; yeni paket onların dar denetiminden sonra gelecek.
