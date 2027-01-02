DENETİM D&D+BTN: **İkisi de PASS.** D&D'nin yayın şartı gerçek Android ölçümüdür (§6/8). Yeni Chromium koşusu açmadım; uygulayanın kayıt ve görüntülerine baktım.

**A) D&D 2.0.2 (`6eb58a6d`)**
- **Birleşme:** main'in yeni işleri duruyor, geniş kapak ve destek sayfası main'deki gibi. Öbür sayfalardaki fark yalnız D&D kartı ve sürüm karmaları. build temiz, arc 0 ihlal, nginx kontrolü geçti.
- **Paket:** zip sha256 tutuyor; tek fark `legacy/`.
- **Metin:** TR, EN ve JSON-LD'de eski oyuna ait iddia görmedim, tarih 30 Aralık. "takma ad" eşleşmesi site hesabına ait, "12 tur" açılış masasının kuralı.
- **Kapı:** kayıtlarda hata yok, 2.0.1 kaydıyla açılış geçti. Toplu görüntülerde her ölçüden örnek açtım; çıkış düğmesi yerinde ve bir şeye binmiyor.
- **Yayın şartı:** gerçek telefonda Opera + Chrome ölçümü. PASS bunu kapsamıyor.
- **UNKNOWN:** iPhone/iPad Safari; geri alınırsa 2.0.2 kaydını 2.0.1'in açıp açamadığı.

**B) BTN sayfası (`ae42351d`)**
- **Metin:** 7 düzeltme satırı TR ve EN'de uygulanmış, EN'de raise/fold yok. Tagline oyun sayfasında değil kartlarda görünüyor.
- **Kareler:** 6 web görseli `2800e52`'deki PNG'lerle aynı, alt metinler karede görünenle uyuşuyor.
- **Bağlantı ve paket:** Play bağlantısı `com.zepleron.buynumbers`, kampanyalar doğru. Oyna büyük ve üstte, Play ikincil. Oyun paketi ve yasal metin değişmemiş.
- **Öbür sayfalar:** yalnız BTN kartının tagline'ı ve sürüm karmaları değişiyor.
- **`yon_bilgi`:** doğru karar. Bilgi kutusu "Yatay" diyor, telefon kabuğunun davranışı değişmiyor.
- **"Eskiden de vardı" FAIL'leri:** TR için doğru.
  - CLS değerleri eski ve yeni sayfada aynı düzeyde.
  - 700 ve 768'de oyun açıkken görülen 11 px yazı, profil simgesindeki "1" rozeti. Sitenin geneline ait; ≥12 kuralını ihlal ediyor, ayrı iş açılmalı.
  - Konsol hataları yalıtılmış testte `api.zepleron.com`'a erişilememesinden.
  - EN eski sayfa ölçülmediği için EN tarafı **UNKNOWN**.

**Geri alma** (geçici klonda denedim; çakışma yok, ağaç beklenen commit'e döndü). İkisi de `main`'e düz ilerletmeyle girerse:
```
# yalnız BTN
git revert --no-edit ae42351d && git push origin main
# D&D (BTN de yayındaysa önce BTN geri alınır)
git revert --no-edit -m 1 6eb58a6d && git push origin main
ssh web /usr/local/bin/zepleron-autopull.sh
```
D&D merge commit'i geri alınırsa `dd-yatay` sonradan yeniden merge edilerek gelmez; revert'ün geri alınması gerekir.

A VERDICT: PASS
B VERDICT: PASS
