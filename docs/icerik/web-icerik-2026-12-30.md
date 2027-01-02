# Oyun sayfası içeriği: Buy the Numbers ve Dice & Decks (T298, 30 Ara 2026)
Salt okunur. Canlı içerik, `main`, konsol, reklam işlemi yok; oturum açılmadı.
**Sürümler (canlıdan okundu, 30 Ara sabahı):** BTN web `aba078a-20261211`, Play 1.0.1 (12 Ara). D&D web 2.0.1 `3c6f6286-20261222`, Play 2.0.0 (22 Ara). App Store'da ikisi de yok (TR ve US, paket kimliğiyle arama: 0 sonuç).

## 1a. Dice & Decks: canlı sayfa ESKİ oyunu anlatıyor
Web oyunu 22 Aralık'ta 2.0'a geçti, sayfa metni 1 Aralık'tan kaldı. TR ve EN aynı durumda.

| Sayfadaki iddia | Gerçek (canlı 2.0.1) | Kanıt | Düzeltme |
|---|---|---|---|
| Tek deste, 12 tur, en yüksek skor ("Escalation League") | Çip hedefi olan masalar; Play metni: 12 masa, büyüyen deste | `listing-2.0.0.md` §1, Play | Yeniden yaz |
| Günlük meydan okuma, "günde tek resmi deneme" | Yok, tarihli plan da yok | aynı §1; canlı `game.js` arayüzünde "Günlük" 0 | Çıkar |
| Günlük/haftalık/tüm zamanlar sıralaması "yakında" | Yok | aynı | Çıkar |
| "Bir takma ad seçmen yeterli" | Takma ad yok | aynı | Çıkar |
| Resmi skor portal sunucusunda doğrulanır | Resmi skor yok | aynı | Çıkar |
| Zar 6 gelirse WILD | Joker değil | canlı `game.js`: `sixIsWild` kapalı | Düzelt |
| J 12, Q 14, K 16, A 20 | J 11, Q 12, K 13 | canlı `game.js` | Düzelt |
| Klavye: 1-9, Enter, P, D, S, H, Esc | Yalnız Esc | canlı `game.js`: tek tuş dinleyicisi | Düzelt |
| Son oyun güncellemesi 20 Kasım | 22 Aralık | canlı damga | Düzelt |
| Ücretsiz, indirmesiz; Android Play'de; tek kişilik; TR+EN; gerçek para yok | Doğru | Play, kod | Kalsın |
| Dikey ve yatay ekran | 2.0.1'de dikey yerleşim var; 2.0.2'de telefon yalnız yatay | `web-boot.js`; `dd-yatay` metni | 2.0.2 ile değişir |
| Seri puanları (Pair 10 …), harcama tutarları | Eski kural seti; yeni tutarlar burada tek tek ölçülmedi | – | `dd-yatay` metnini kullan |
| Yaş | Play "18 yaş ve üzeri" diyor; oyun sayfasında yaş ifadesi bulunmadı | Play, sayfa | Uyum görüşü gerekir |

**Düzeltme zaten hazır:** `dd-yatay` dalında (`2865bf23`) yeni TR+EN metin, yeni görseller ve web 2.0.2. Site denetçisi 25 Aralık'ta PASS verdi; tek eksik sahibin sayfa görselleri onayı. Dal `site-birlesik` içinde DEĞİL. `main` o günden beri ilerledi: birleştirme ve denetçinin fark turu gerekir.

## 1b. Buy the Numbers: kurallar doğru, bilgiler eksik
Kural iddialarının hepsi motorla (`rules.ts`) aynı: 98 kart ve adetleri, taban fiyatlar, 3 kart/9 kart/3 sayı sınırı, +5 teklif, ödeme gücü tavanı, rehin, 17 ve 60 tur. Canlı web kaynağı ile ana dalın 1.0.1 commit'i (`2870a79`) arasında motor farkı yok.

| Sayfadaki iddia | Gerçek | Kanıt | Düzeltme |
|---|---|---|---|
| Platform: Web (tarayıcı); mağaza bağlantısı yok | Android'de de var | §2 | Android ekle, ikincil bağlantı |
| Son oyun güncellemesi 21 Kasım | Canlı paket 11 Ara derlemesi, 12 Ara yayını | canlı damga, `DURUM.md` | Tarihi düzelt |
| Bilgi kutusunda "Dikey ve yatay" | Masa hep yatay; dik tutunca yan çizilir. SSS bunu doğru söylüyor | SSS, `aba078a` | "Yatay" yaz |
| Çevrimiçi maç 1 token, gece yarısı 5'e tamamlanır | Kodda varsayılan aynı; canlı ayar okunmadı | `config.schema.json`, oyun metni | Kalsın |
| Boş koltuğa bot oturur, "Bot" yazar | Doğru; etiket BOT | `i18n.ts`, kareler | Kalsın |
| EN metin "raise / fold" diyor | Oyun artık BID / PASS yazıyor; poker çağrışımı bilerek kaldırıldı | canlı `game.js`: FOLD ve RAISE 0 | "bid / pass" yap |
| Kareler | Gerçek maç, ama 2 Aralık'tan; EN karede eski FOLD / RAISE düğmeleri var, masa arayüzü de değişti | kareler, depo geçmişi | Güncel sürümden yeniden çek |

**Play metninde bir yanlış (BTN masasına):** "Bir sayının sahibiysen o sayıdan çıkan her kart senin yığınına gelir." Kendi sayını kendin çekersen kart **eline** gelir (motorda denendi).

## 2. BTN Play sayfası: DOĞRULANDI
Paket `com.zepleron.buynumbers` (kayıt: `studio-ops/registry.md`, BTN deposu). Oturumsuz TR ve US: 200, doğru oyun, 1.0.1, 12 Ara 2026, "Reklam içerir" ve "Uygulama içi satın alma". Öbür pazarlar denenmedi; istek telefondan çıktığı için o ülkede kurulabildiği de sınanmadı. Canlı web'in kaynağı (`aba078a`, dal `release-vc93-w`) da 1.0.1 adını taşıyor. Play'deki derlemenin commit'i doğrulanmadı; birebir aynı derleme mi, bilinmiyor.

## 3. Oyuncu yolculuğu
Sayfa kaynağından ve oyun kodundan sayıldı; ekranda ölçülmedi (tarayıcı koşusu yapılmadı). Masaüstü ve telefon aynı HTML'i alıyor, adım sayısı aynı.

| Adım | BTN | D&D |
|---|---|---|
| Ana sayfa → oyun açık | 2 dokunuş (kart, Oyna) | 2 |
| Oyun sayfası → kurallar | Aşağı kaydır; bölüme atlayan bağlantı yok | Aynı, ama eski oyunun kuralları |
| Oyun içinde kurallar | "Nasıl oynanır" var | Bakılmadı |
| Oyun sayfası → mağaza | **Kopuk:** kendi bağlantısı yok; sayfadaki tek Play bağlantısı D&D'nin | 1 dokunuş ("Telefona indir") |

**Kopma noktaları:** (1) BTN'de Android'e geçiş yok. (2) D&D'de okunan kural, açılan oyunla uyuşmuyor. (3) Uzun sayfada kurallara kısa yol yok; telefonda daha çok kaydırma demek (tahmin).

## 4. Taslak
`btn-sayfa-taslak-2026-12-30.md`. Yayına alınmadı.

## Sıradaki
1. **Alper'e tek karar:** D&D 2.0.2 sayfa görselleri onaylı mı? Görsel: `/storage/emulated/0/Download/dicedecks-yayin/sayfa-gorselleri/dd-sayfa-onay.png`. Onay, 1a'daki yanlışların tamamını bekleyen tek adımda kapatır.
2. BTN taslağı: BTN masası okur, kareler yeniden çekilir, denetçi PASS, sonra ayrı yayın işi.
