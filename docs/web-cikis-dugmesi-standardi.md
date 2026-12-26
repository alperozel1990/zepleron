# Standart: telefon ve tablet web'de tam ekran + oyunun kendi çıkış düğmesi (v1, 24 Ara 2026)

**Sahip (24 Ara, aynen):** "Yeni eklediğimiz capyknot oyununda webde telefon ve tablet oynarken tam ekran yapıp, çıkış için özel buton koyduk. Bunu standartlaştıralım web oyunlarında. Önceden ghost x ve home işareti vardı bunlar layouta biniyordu yanlış tıklamaya sebep oluyordu. [...] küçük olmalı; o layout üstüne binen dandik ghost butonlar gibi değil. [...] bütün oyunlar canlıya böyle alınsın bundan sonra."

Mesajların tamamı: `portal-oyun-mesaj-sozlesmesi.md` (v1, alan adları dondu). Örnek kod: `~/projects/capy-knots-v24/src/platform/portal.js` (bağımsız, 20 küsur satır) ve düğme bağlama `src/entry/web-main.js:43-49`.

## 1. Kim ne yapar
| | Site | Oyun |
|---|---|---|
| Tam ekran | Telefon/tablette "Oyna" ile açar; `orientation: "landscape"` oyunda Android'de yönü kilitler | Kendi başına tam ekran açmaz |
| Çıkış düğmesi | Köşe ×/ev düğmelerini, oyun `ready` deyince kaldırır | Kendi yerleşiminde çizer |
| Oyunu kapatma | `close` gelince kapatır, oyun sayfasına döner | Düğmeye basılınca `close` yollar |
| Android Geri | "Oyundan çıkılsın mı?" diye sorar | `history` KULLANMAZ |

## 2. Mesajlar (aynı köken; `origin` ve `source` denetlenir)
1. Oyun açılınca: `parent.postMessage({src:'zp-game', v:1, type:'ready', game:'<id>', caps:['close','fullscreen','pause']}, location.origin)`
2. Site yanıtı: `{src:'zp-portal', v:1, type:'init', mode, fs, canFs, lang, …}`; değişince `mode {mode, fs}`.
3. Çıkış düğmesi `mode`a göre:
   | `mode` | Düğme | Basınca |
   |---|---|---|
   | `phone` (telefon/tablet kabuğu) | Çıkış | `{type:'close'}` |
   | `fullscreen` (masaüstü büyük ekran) | Tam ekrandan çık | `{type:'fullscreen', on:false}` |
   | `page`, ya da `init` gelmedi (doğrudan adres, Android uygulaması) | yok | — |
4. `pause` / `resume`: oyun, ses ve süre durur / sürer.
- `caps` sözdür: yazdığın her çıkışı çizmek zorundasın. Sayfada tek `ready` yeter. Mesaj, tıklama olayının içinde beklemeden gönderilir.
- `init` geç gelirse düğme yine çizilir.
- `close` oyunu HEMEN kapatır, site sormaz. Çıkınca maç ya da ilerleme kaybolacaksa soruyu oyun sorar.

## 3. Düğme
- **Yeri ayrılmıştır:** oyunun üst çubuğunda ya da yan sütununda bir hücre. Hiçbir oyun öğesinin üstüne binmez, `position:fixed` hayalet katman olmaz, kart/animasyon/pencere altında kalmaz.
- **Konum:** üst sol tercih edilir (Capy). Sık basılan oyun düğmelerine bitişik olmaz, arada ≥ 8 px.
- **Ölçü:** görünen kısım küçük olabilir (simge yeterli), dokunma alanı ≥ 48×48 px; masaüstü tam ekranında ≥ 44. Yazı varsa ≥ 12 px. Capy telefonda dikey 84×48, yatay yan sütunda 132×48; yalnız simge 48×48 de uygun.
- **Görünüm:** oyunun kendi düğme stili; dolu, okunaklı. Yarı saydam değil. `aria-label` "Çıkış" / "Exit".
- **Her ekranda var:** menü, oyun içi, mağaza, sonuç, öğretici, yükleme sonrası ve **"telefonu çevir" ekranı**. Çevirme ekranında çıkış yoksa oyuncu mahsur kalır. Açık pencere (dialog) düğmeyi örtebilir, kendi kapatması varsa.
- Tam ekran düğmesi isteğe bağlı görünür: yalnız `canFs:true` iken.

## 4. iPhone / iPad
- **iPhone Safari'de sayfa öğesi için tam ekran API'si yok** (`canFs:false`). Site oyunu görünür alanın tamamına yayar (`100dvh`); Safari çubukları kalır. `mode` yine `phone`, çıkış yine `close`. Tam ekran düğmesi çizilmez.
- **Yön kilidi yok:** yalnız yatay oyun, dikeyde "telefonu çevir" ekranını kendi gösterir.
- **Güvenli alan:** çentik payını SİTE çerçevenin dışında bırakır. Oyun `env(safe-area-inset-*)` eklemez ya da çerçevede 0 olacağını bilir; payı iki kez vermez.
- **Boyut:** oyun `screen.*` ya da `100vh` varsayımı yapmaz; çerçevenin gerçek `innerWidth/innerHeight` değerini kullanır, `resize`de yeniden yerleşir (Safari çubuğu açılıp kapanır).
- **iPad (24 Ara, sahip Backlog dice-decks #47):** iPadOS'ta Fullscreen API KULLANILMAZ. Safari tam ekranda dokunuşları yazı yazma sanıp "Tam ekrandayken yazı yazıyor gibi görünüyorsunuz" uyarısını tekrar tekrar açıyor; kendi × düğmesi de oyunun sol üstüne biniyor. Site iPhone'daki gibi sayfa içi tam görünüm (`100dvh`) açar, `canFs:false` ve `mode:'phone'` yollar. iPad'deki bütün tarayıcılar WebKit olduğu için kural hepsine uygulanır.
- Oyun `requestFullscreen` / `webkitRequestFullscreen` ÇAĞIRMAZ (hiçbir platformda); tam ekranı yalnız site açar. Çağırırsa iPad uyarısı geri gelir.

### Tam ekran düşerse (Android, 25 Ara 2026)
Tarayıcı tam ekranı kendi kapatabilir (uygulama değiştirme, ekran kapanması); Opera o zaman kendi düğmesini oyunun üstüne koyar. Site (`portal.js`, `fillScreen` / `onTouch`) oyundaki SONRAKİ dokunuşta tam ekranı ve yatay oyunda yön kilidini geri ister. Oyunun yapacağı bir şey yok; dokunuş oyuna normal gider, yeni düğme çizilmez. İstenmez: "Oyundan çıkılsın mı?" açıkken, çıkış dokunuşunda, fareyle, iPhone/iPad'de.

## 5. Site ayarı (site masası yapar)
`games.json` → `"shell": {"game_exit": true, "confirm_exit": true}`; eski köşe ayarları (`home_top`, `close_top`, `center`…) kalır, çünkü `ready` gelmezse yedek çıkış odur. Paket ve ayar hangi sırayla çıkarsa çıksın oyuncu çıkışsız kalmaz.

## 6. Yayın kapısı maddesi (24 Ara 2026'dan itibaren)
Yeni oyun ve canlıdaki oyunun YENİ PAKETİ, aşağıdakilerin kanıtı ve ayrı denetçi PASS'i olmadan canlıya alınmaz:
1. Telefon ve tablet kabuğunda site ×/ev düğmesi görünmüyor, oyunun düğmesi görünüyor: menü, oyun içi, sonuç, çevirme ekranı.
2. Düğmenin alanı hiçbir etkileşimli öğeyle kesişmiyor (`uiq probe`), ≥ 48×48, kırpılmıyor.
3. Basınca oyun kapanıyor; masaüstü tam ekranında yalnız tam ekrandan çıkıyor; Android Geri soruyor.
4. Başka sayfaya gidip geri dönünce düğme çalışıyor (gerçek geri).
5. Görünümler: 360×800, 412×915, 915×412, iPhone yatay 844×390 ve Safari çubuklu 844×340 ile 667×320, tablet 820×1180, 1180×820. Yalnız yatay oyunda dikey görünüm = çevirme ekranı.
6. iPad'de Fullscreen API çağrısı 0 (site ve oyun).
7. Gerçek iPhone/iPad Safari ölçümü yoksa raporda UNKNOWN yazar; emülasyon iPhone kanıtı sayılmaz.
8. **Tarayıcının kendi tam ekran düğmesi oyunun üstünde kalmaz** (sahip, 25 Ara 2026: "bizim kontrol edemediğimiz hiçbir tuş oyunda olmasın. Zepleron standardı."). Gerçek telefonda Opera + Chrome Android: 30 sn oynadıktan sonra `document.fullscreenElement` var. Uygulama değiştirip dönünce ve Android Geri'den sonra, oyundaki ilk dokunuşta geri gelir. Gerçek cihaz ölçümü yoksa UNKNOWN.
Masaüstü yerleşim kapısı (13 Ara) aynen sürer.

## 7. Geçiş listesi
| Oyun | Yön | Durum | Ne zaman |
|---|---|---|---|
| Capy Knots | ikisi | TAMAM (örnek) | canlı |
| Dice & Decks | yatay olacak | sıradaki paket (T248, Backlog #44–46) | şimdi |
| Ride or Die | yatay | geçecek | sonraki paket |
| Quiver | yatay | geçecek | sonraki paket |
| Buy the Numbers | ikisi (dikeyde masa yan çizilir) | geçecek | sonraki paket |
| Burn Notice | dikey | geçecek | sonraki paket |
| Totem Quest | dikey | geçecek | sonraki paket |
| Snowy Slide | dikey | geçecek | sonraki paket |
| Bank of Aspava | ikisi | geçecek | sonraki paket |
| Mermer İplik (`mermeriplik`) | ikisi | geçecek | sonraki paket |
Geçene kadar o oyunda bugünkü köşe düğmeleri kalır (tek çıkış yolu).

## 8. Site tarafında açık iş
- Tablet eşiği: kabuk bugün yalnız ≤ 760 px ya da dokunmatik ≤ 1100 px'te açılıyor. Yatay tablet (1180, 1280, 1366 px) sayfa içinde kalıyor. Dokunmatik tablette genişlikten bağımsız açılmalı; dokunmatik dizüstü (fareli) etkilenmemeli.
- `build.py`: `game_exit` olmayan web oyununu listeleyen uyarı; yeni oyun eklenirken hata.
