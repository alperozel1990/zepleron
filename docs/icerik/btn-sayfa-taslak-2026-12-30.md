# TASLAK: Buy the Numbers sayfa metni (TR + EN) — yayınlanmadı
Yalnız değişen ya da eklenen alanlar. `howto`, `rules`, `tips`, `controls` canlıdaki gibi kalır (motorla karşılaştırıldı, doğru); tek fark EN'de aşağıdaki "bid / pass" düzeltmesi.
**Alan değişiklikleri:** `stores.android` = `https://play.google.com/store/apps/details?id=com.zepleron.buynumbers`; `utm` D&D kalıbıyla, kampanya `buynumbers_tr_install_202612` / `buynumbers_all_install_202612`; `build_updated` 2026-12-11; yön "Yatay". "Oyna" birincil düğme, Play ikincil.

## TR
**tagline:** Sayıları ihalede al, 17'ye ilk sen ulaş.
**meta:** Buy the Numbers: 2-4 kişilik ihale kart oyunu. Tarayıcıda botlara karşı ya da çevrimiçi oyna; indirme ve üyelik yok. Android uygulaması da var.
**desc:** Kart çek, boştaki bir sayı için ihale aç, elindeki kartlarla öde. Sahip olduğun sayıların toplamı 17'ye ilk ulaşan sen ol.

**story:**
1. Destede 2'den 11'e kadar sayılar var; küçükler bol ve ucuz, büyükler seyrek ve pahalı. Her sayının aynı anda tek sahibi olur ve en çok üç sayıya sahip olabilirsin. Üç küçük sayı 17'ye yetmez: 2, 3 ve 4 yalnız 9 eder. 10 ile 7 ise tam 17'dir.
2. Paran elindeki kartlardır. Her kart üstündeki sayı kadar eder ve ödemede para üstü yoktur. Bu yüzden neyi aldığın kadar hangi kartlarla ödediğin de önemlidir.
3. Tarayıcıda hemen oynayabilirsin: botlara karşı ya da çevrimiçi, 2-4 kişi. Telefonda uygulama istersen Google Play'de Android sürümü var.

**Bir maçtan tek karar: 3'ü almak mı, 2'yi almak mı?** (görsel: `tr-03`, ödeme ekranı)
Elde 5, 4, 3 ve 5 var; toplam 17. Bu elle yalnız iki sayı için ihale açılabilir: 2 (taban 10) ve 3 (taban 15).
- **3'ü seçersen:** 15'e ulaşmak için dört kartın dördü de gerekir. 17 ödersin, 2 boşa gider, elin boş kalır. Karedeki oyuncu bunu yaptı.
- **2'yi seçersen:** iki 5'li tam 10 eder. 4 ile 3 elinde kalır, hiçbir şey boşa gitmez.
3 numara 17'ye bir adım daha yakındır ama bütün elini yer. (İki hesap da kimse teklifi artırmazsa geçerlidir.)

**SSS, değişen:**
- *Telefonda oynanır mı?* Evet, tarayıcıda. Masa yataydır: telefonu dik tutarsan masa yan çizilir, telefonu çevirip oynarsın; döndürme kilidini açman gerekmez. Google Play'de Android uygulaması da var.
- *Android uygulaması farklı mı?* (yeni) Kurallar aynı. Uygulamada reklam ve isteğe bağlı "Reklamları kaldır" satın alımı var.

**dev_note, son cümle:** Web sürümü 20 Kasım 2026'da yayına girdi; Android sürümü Google Play'de.

## EN
**tagline:** Win numbers at auction, reach 17 first.
**meta:** Buy the Numbers is an auction card game for 2-4 players. Play bots or go online in your browser, no download or sign-up. Also on Android.
**desc:** Draw a card, open an auction for a free number and pay with the cards in your hand. Be the first whose numbers add up to 17.

**story:**
1. The deck runs from 2 to 11: small numbers are common and cheap, big ones rare and expensive. Each number has one owner at a time, and you can own three at most. Three small ones will not get you to 17: 2, 3 and 4 make only 9. A 10 and a 7 make exactly 17.
2. Your cards are your money. Each is worth the number printed on it, and there is no change when you pay. So which cards you pay with matters as much as what you buy.
3. You can play right now in your browser, against bots or online with 2-4 players. If you prefer an app, there is an Android version on Google Play.

**One decision from a match: which cards do you pay with?** (image: `en-03`, payment screen)
You have won number 2 for 10. Your hand is 2, 2, 2, 3 and 4.
- **Pay 2 + 2 + 2 + 4:** exactly 10, and you keep the 3. This is what the player in the picture did.
- **Pay 2 + 2 + 3 + 4:** that is 11, so 1 is wasted. The 2 you kept does not stay either: once a number is bought, everyone's cards of that number go to its stock. Your hand is empty.
When you buy a number, spend its own cards first.

**FAQ, changed:**
- *Can I play on my phone?* Yes, in the browser. The table is landscape: held upright it is drawn on its side, so you turn the phone to play, even with rotation lock on. There is also an Android app on Google Play.
- *Is the Android app different?* (new) The rules are the same. The app has ads and an optional one-time "Remove ads" purchase.

**howto 4 and FAQ "How much can I bid", wording as in the game (no "raise / fold"):** The other players in turn bid at least five more or pass. The auction ends when one player is left.

**dev_note, last sentence:** The web version launched on 20 November 2026; the Android version is on Google Play.

## Doğrulama
- İki örnek de gerçek motorda çalıştırıldı (`buynumbers/ts/src/engine/rules.ts`): 5-4-3-5 eliyle yalnız 2 ve 3 açılabiliyor; 15 için tek yol dört kart; EN örnekte kalan el [3] ve boş el.
- Kareler canlı sayfada duran gerçek bot maçından (2 Aralık). EN karede eski FOLD / RAISE düğmeleri var, arayüz de sonra değişti: yayından önce aynı eller güncel sürümden yeniden çekilmeli, çıkmazsa metin yeni kareye göre yazılmalı.
- "Reklamları kaldır" bilgisi oyun metninden ve Play etiketinden; tek seferlik olduğu BTN masasınca teyit edilmeli.
- "Örnek karar" bölümü için sayfa şablonunda alan yok; küçük bir şablon işi gerekir.
