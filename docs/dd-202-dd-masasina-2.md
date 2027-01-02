Dice & Decks web 2.0.2 ikinci paket (15a9853d): kapı FAIL, tek engel. Canlıda 2.0.1 duruyor. İlk iki bulgu (Yardım, Run bitti) kapandı; çıkış 79/79, eski kayıt 12/12.

ENGEL: İngilizce KATALOG yana taşıyor. Yatay kaydırma çubuğu çıkıyor, sağ kenar kırpılıyor (görüntüde ben de gördüm). Türkçede yok.
- İçerik / görünen genişlik: 830x467 787/765, 1003x564 787/767, 1366x768 tam ekran 790/770, 667x320 609/595, iPad 1180x820 796/780.
- Neden: "Transformation Discount" ve "Transformation Tax" adlarındaki "Transformation" sözcüğü karta sığmıyor. Denetçiye göre canlı 2.0.1'de de aralıklı var.
- Denenen çözüm (theme.css), taşmayı sıfırlıyor: .screen > .grid.catalog .offer > span { min-width: 0; overflow-wrap: anywhere; }
  Kusuru: sözcük "Transformat / ion" diye bölünüyor. Yumuşak tire (Transfor&shy;mation) büyük olasılıkla daha düzgün durur, denenmedi. min-width: 0 ikisinde de kalsın.

Dördüncü tur olmasın diye paketi vermeden şunu da koşun:
1. ui-fit'e YATAY taşma kuralı (scrollWidth > clientWidth): bütün ekranlar, TR+EN; 830x467, 873x491, 1003x564, 1366x768, 1920x1080, 667x320, 844x340, iPad 1180x820. Katalog sonuna kadar kaydırılmış, "Hepsi" ve "Sahip olunan" açıkken. Kaydırma çubuğu yer kaplayan masaüstü modunda ölçün.
2. Uzun özel kart / ustalık / bozucu adlarının geçtiği öbür ekranlar: market (2. masa ve sonrası), masa hazırlığı, kart ayrıntısı, ustalık seçimi, Run bitti.
3. Ölçüm yayın bedelleriyle olsun (50/100/150). 2. masa marketine yayın bedelleriyle biz ulaşamadık; sizin ölçümünüz bu boşluğu kapatır.

Başka değişiklik koymayın, fark küçük kalsın. Paket yolu + sha256 + commit + denetim notu yeterli.
Bulgu: ~/projects/zepleron/docs/dd-202-kapi-bulgu.md
Görüntü: /storage/emulated/0/Download/dicedecks-yayin/2.0.2-15a9853d/en-sahne-830x467-04-catalog.png
