# Dice & Decks web 2.0.2 (d8a65a1d): kapı FAIL, 24 Ara 2026
Ölçüm gerçek portal kabuğunda; paket commit'inin QA derlemesi (ekranlar) + yayın paketi (akış). Kanıt: /storage/emulated/0/Download/dicedecks-yayin/2.0.2-d8a65a1d/
1. **FAIL, Yardım ekranı masaüstü sahnesinde taşıyor** (canlı 2.0.1'de de var).
   830x467: içerik 470 / alan 455 px, kaydırma çubuğu, "Geri" ve sekmeler üstten 9 px kesik (y −9…39) ve scrollTop 0'da: yukarı kaydırılamaz.
   873x491: 478/472. 1003x564: 479/472, "Geri" −1 px. Canlı 2.0.1: 830x467 470/455 aynı; 1366x768 tam ekran 478/472.
   Beklenen: 830x467, 873x491, 1003x564'te kaydırma yok, üst satır tam görünür (metin sütunlarını dengele; taşarsa üstten başlasın).
2. **FAIL (küçük telefon), "Run bitti"** 667x320: ustalık satırı uzadıkça düğmeler aşağı iniyor. 5 ustalık: 319/312. 6: Ana menü / Yeni run y 313–361 (ekran 320). 844x340'ta 8 ustalıkta 313–361.
   Düğmelere kaydırınca ulaşılıyor. Beklenen: düğmeler her ustalık sayısında ekranda sabit, metin kendi içinde kayar.
3. Not: iPad dikeyde çevirme ekranı "Telefonunu yan çevir / Rotate your phone" diyor; "Ekranı yan çevir / Rotate your device" cihazdan bağımsız olur.

---

# İkinci paket (15a9853d), 2026-12-24: kapı FAIL, tek bulgu

Dal dd-yatay @ 945e2a57. Site denetçi: FAIL, tek engel aşağıdaki.

## Bulgu: İngilizce katalog yana taşıyor
Yayın paketinde, gerçek portal kabuğunda ölçüldü (içerik/görünen genişlik, px):

| Görünüm | EN | TR |
|---|---|---|
| 830x467 | 787/765 | taşma yok |
| 1003x564 | 787/767 | taşma yok |
| 1366x768 tam ekran | 790/770 | taşma yok |
| 667x320 | 609/595 | taşma yok |

iPad 1180x820 EN 796/780 (QA derlemesi, yayın bedelleri). Masaüstünde yatay kaydırma çubuğu çıkar, sağ kenar kırpılır.
Neden: "Transformation Discount" ve "Transformation Tax" kartlarında "Transformation" sözcüğü karta sığmıyor (13-21 px). Denetçiye göre canlı 2.0.1'de de var, aralıklı.

## Düzeltme (D&D kaynağı: ts/proto2/ui/assets/theme.css)
Sayfaya enjekte edilip denendi, 830x467 ve 667x320 EN'de taşma sıfır:

    .screen > .grid.catalog .offer > span { min-width: 0; overflow-wrap: anywhere; }

Kusuru: sözcük çirkin bölünüyor ("Transformat / ion"). Daha iyisi: çeviriye yumuşak tire (Transfor&shy;mation) ya da yalnız katalogda daha geniş sütun; ikisi de denenmedi.

## Ölçüm düzeltmesi
fit ve "Run bitti" ölçümleri aynı kaynaktan QA derlemesi ve eski tur bedeliyle (10/30/60) yapılmıştı. Yayın bedelleriyle (50/100/150) yeniden: EN 830x467, 667x320, iPad 1180x820; TR 830x467, 667x320. Katalog dışında taşma yok. Market 2. masa ekranına bu bedellerle ulaşılamadı; o ekran yalnız eski bedelle ölçülü.
Ölçüm artık yatay taşmaya da bakıyor.

## Ek: tam koşu, yayın bedelleriyle (2026-12-24)
Kalıcı kapı betiği: `docs/araclar/dd-kapi/kapi.sh` (OKU.md). Bütün 12 yatay görünümde tek FAIL İngilizce katalog; 2. masa marketi ve 2. masa yayın paketinde ölçüldü, temiz.
Engel olmayan not: Masa hazırlığı ekranında "MASAYA OTUR ▶ / TAKE A SEAT ▶" 667x320 ve 830x467'de iki satıra kırılıp düğmeye sıkışıyor (EN'de ok tek başına alt satırda). Aynı pakette düzeltilebilir.
