# D&D web kapısı: tek koşu

    SURUM=<commit8> [PAKET=<açılmış paket>] bash kapi.sh <boş kanıt klasörü>

`KAPI: GEÇTİ` / `KAPI: KALDI` yazar; FAIL, UNKNOWN ya da yarım kalan adım varsa çıkış 1. Tek görünüm: `GORUNUM=tel-667x320`.

Ölçtüğü: 12 yatay görünüm x TR/EN x 13 ekran (2. masa marketi, 2. masa, duraklat, run sonu dahil), 3 dikey görünüm, "Run bitti" 0/5/6/8/12 ustalık,
eski kayıt 2.0.1 → yeni, çıkış, geri tuşu, masaüstü akışı, yön, `uiq probe`.
Her ekranda: **yatay taşma**, ekran dışı öğe, dikey kaydırma, kesik/örtülü yazı, yazı ≥12, hedef, çıkışa binme, konsol hatası, dış istek.

Nasıl: `uret` QA derlemesinde yayın bedelleriyle (50/100/150, betik doğrular) gerçek komutlarla oynar ve oyunun kendi kaydını alır (`kayitlar.json`).
`tara` bu kayıtları **yayın paketine** yükler. 2. masaya oyunun kendi "masadan başla" özelliğiyle, kasaya 3000 $ konarak gidilir.

Yeni pakette önce: `DEPO/src`'yi (varsayılan `~/.cache/panel-t/dd202/src`) yeni commit'e al, `build/dd2-web-qa` derle (`tools/dd2/build-web.sh`). `DEPO/eski` = 2.0.1.

Sınırları
- "Run bitti" ustalık sayıları QA derlemesi ve eski bedelle ölçülür (metin uzunluğu testi); gerçek pakette run sonu ustalıksızdır.
- Ustalık ödül ekranı ve 3. masa sonrası ölçülmez. Gerçek Safari / gerçek masaüstü tarayıcı ölçülmez.
- Beklenen kaydırma (NOT, FAIL değil): katalog listesi; 667x320'de Yardım ve Run bitti.
