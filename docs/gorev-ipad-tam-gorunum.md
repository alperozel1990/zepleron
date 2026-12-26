# İş emri: iPad'de Fullscreen API kapalı, sayfa içi tam görünüm (Backlog dice-decks #47)
Sahip: "ipad de webde safari ile oynarken sürekli bu uyarı geliyor ... çok rahatsız edici". Görsel: `~/projects/.backlog/dice-decks/img/47-1.jpg`. Canlıda, bütün web oyunlarını etkiler. arc-implement ile; dal `ipad-tam-gorunum`, main'den.
1. **Tek karar noktası:** iOS/iPadOS'ta `canFs` yanlış. Aynı test bugün üç yerde: `fs-ok.js:4`, `portal.js:905`, `oyun-kopru.js:16`. Tek yerden okunsun (ör. `fs-ok` sınıfı). iPadOS masaüstü gibi görünür: `navigator.platform === 'MacIntel' && maxTouchPoints > 1`; iPhone/iPad UA'sı da. Gerçek Mac etkilenmesin (maxTouchPoints 0).
2. iPad'de "Oyna": sayfa içi tam görünüm (`is-full`, 100dvh), API çağrısı 0. `game_exit` oyunlarında her genişlikte.
3. Geçişi yapmamış oyunlarda geniş iPad (> 1100 px yatay) bugün sayfada kalıyor ve "Tam ekran" düğmesi API açıyor: düğme kaybolmasın, sayfa içi tam görünümü açsın; çıkış yolu çalışsın. Aspava'da geniş görünümde düğme binmesini ölç.
4. Sayfa içi görünümde arka sayfa kaymasın, dönüşte (`resize`, yön değişimi, geri tuşu) bozulmasın.
5. Android telefon/tablet ve masaüstünde davranış BİREBİR aynı kalsın.
Test: iPad taklidi (820×1180, 1180×820, 1366×1024; platform + maxTouchPoints), iPhone, gerçek Mac, Android; `requestFullscreen` sayacı iPad'de 0. Köprü testleri, `arc_check.py`. Gerçek iPad UNKNOWN; sahip deneyecek.
Site denetçi PASS → main → canlı kontrol → DURUM.md. dd-yatay'i bekleme.
