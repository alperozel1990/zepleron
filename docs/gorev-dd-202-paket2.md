# D&D web 2.0.2, ikinci paket (15a9853d): kapı + yayın (dal: dd-yatay)
Paket: `/storage/emulated/0/Download/dd2-web-2.0.2-15a9853d.zip`
sha256 `6943629e2d0cf1ac461863a2ed710b43abb157c3ced5eca15dbdf2b6b150c852`, 82 dosya, game.js `c8f0505a0ef1a99384bf03c57637a72e192fed10b7b9b515361575f6ffde3dd4`.
Önceki paketten farkı yalnız `game.js`, `index.html`, `assets/theme.css` (karşılaştırdım). Kural/ekonomi sayıları değişmedi, sayfa metnindeki sayılar geçerli. D&D'nin kendi dar denetimi PASS, ama sitenin gerçek kabuğunda ölçülmedi: onu biz yapıyoruz.

1. Paketi koy, bizim `legacy/` klasörünü koru, main'i dala bir kez birleştir (cubuk-768 main'e girdiyse o da gelsin).
2. Kapı (gerçek portal kabuğu):
   - Önce iki eski FAIL: Yardım 830x467, 873x491, 1003x564; "Run bitti" 667x320, 844x340. TR+EN, 0/5/6/8/12 ustalık (metni dolu olanlarla), düğmeler sabit, liste sonuna kadar kayıyor.
   - Sonra docs/gorev-dd-202-yayin.md'deki tam ölçüm takımı. CSS değişti, eski sonuçları yeni pakete taşıma. Çıkış, eski kayıt (2.0.1 → 2.0.2) ve `uiq probe` dahil.
3. Aynı dala sayfa işleri:
   - en-01 karesi artı çiple, stüdyo sayfası cümlesi (önceki mesajım).
   - Geniş kapak: "Escalation League" adı bırakıldı. Sahip onaylı görsel (D&D masasının bildirimi): `~/projects/dice-decks/docs/dd2/release/store-2.0.0/feature-1024x500.png` → `dicedecks-wide.webp` (1024x500, aynı ölçü) ve `-640`. Yeni görsel üretme, kırpma/yazı ekleme yok. Kare kapağa dokunma. Kart, ana sayfa ve paylaşım (og:image) görünümünde kesilme var mı bak.
   - `site/dicedecks/index.html` ve `support.html`: Play üretimde 2.0.0 yayında, sayfalar eski oyunu anlatıyor. 12 tur, Daily, sıralama, takma ad ve olmayan menü yollarını çıkar. Kalsın: destek adresi, satın alımı geri yükleme (2.0.x'teki menü yolunu `~/projects/dice-decks` kaynağından doğrula, yalnız oku), `privacy.html#delete` bağlantısı ve eski sürümde açılmış kayıtların e-postayla silinebileceği bilgisi.
   - `privacy.html`, `terms.html`: DOKUNMA (yasal metin; ayrı iş).
4. arc-implement + arc_check + derleme + testler.
5. Sahip görsel onayını ben alıyorum. Kapı geçince dalı Site denetçi'ye gönder (görüntüleri kendisi açacak). main'e almak için İKİSİ de gerekir: denetçi PASS + benden "görseller onaylı" mesajı.
6. Sonra: main, canlı sha256 (game.js), sayfalar 200, DURUM.md'ye denenmiş geri alma komutu, bana main commit'i.
Yeni alti-kare.png hazır olunca kapının bitmesini bekleme, hemen haber ver.
