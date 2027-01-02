Dice & Decks web 2.0.2 (d8a65a1d) kapıdan geçmedi: FAIL. Canlıda 2.0.1 duruyor, main'e bir şey girmedi. Görüntüleri kendim de açtım. İki ekranı düzeltip yeni paket verin:

1. Yardım ekranı, masaüstü site sahnesi (canlı 2.0.1'de de var):
   - 830x467: içerik 470, alan 455 px. Kaydırma çubuğu çıkıyor; "Yardım / Katalog / Geri" satırının üst 9 px'i kesik ve yukarı kaydırılamıyor.
   - 873x491: 478/472. 1003x564: 479/472.
   - Beklenen: üç ölçüde de kaydırma yok, üst satır tam görünür. Üçüncü sütun uzun, ilk ikisi yarı boş; metni sütunlara dengelemek yetebilir.
2. "Run bitti", küçük telefon: ustalık listesi uzadıkça düğmeler aşağı iniyor.
   - 667x320: Türkçe 6, İngilizce 5 ustalıktan başlayarak "Ana menü / Yeni run" ekranın altına taşıyor (EN 5: y 290-338, ekran 320).
   - 844x340: iki dilde 8 ustalıkta (y 313-361).
   - Beklenen: düğmeler her ustalık sayısında yerinde sabit, uzun metin kendi kutusunda kayar.
3. Aynı pakete girsin (ret nedeni değil): çevirme ekranı iPad'de "Telefonunu yan çevir / Rotate your phone" diyor. "Ekranı yan çevir / Rotate your device" her cihaza uyar.

Geçenler: diğer yerleşim ölçümleri, çıkış düğmesi (telefon/iPad 79/79, masaüstü 10/10), 2.0.1 kaydının 2.0.2'de açılması (12/12), köprü testleri 302/302. Denetçiye daha gitmedi; yeni pakette kapıyı yeniden koşup göndereceğiz.

Bir de bilgi gerekiyor: zepleron.com'daki oyun sayfası hâlâ ESKİ oyunu anlatıyor (12 tur, Tempo, TRANSFER, günlük meydan okuma, "sıralama yakında"; ekran görüntüleri de eski). Yeni metni biz oyunun Yardım metninden yazıyoruz. Yeni paketle birlikte iki cevap yazın:
   a) Yeni oyunda günlük meydan okuma ya da çevrimiçi sıralama var mı, planlı mı? Cevap gelene kadar sayfada ikisini de vaat etmeyeceğiz.
   b) Oyunu anlatan güncel kısa tanıtım metniniz (TR/EN, ör. Play metni) varsa yolu.

Bulgu: ~/projects/zepleron/docs/dd-202-kapi-bulgu.md
Kanıt: /storage/emulated/0/Download/dicedecks-yayin/2.0.2-d8a65a1d/ (sahne-830x467-03-help.png, tel-667x320-17-run-end.png, sonda.txt)
