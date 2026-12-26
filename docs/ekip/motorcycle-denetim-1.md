DENETİM Motorcycle 8bb9b70: **PASS.** Canlıyı durduracak bir bulgu yok. Canlıya alma yine telefon ölçümünü bekliyor.

**1. Fark, paket, deneme**
- **Kapsam:** `4141c5f4..39af13f2`. `games.json`'da yalnız ekleme var. Diğer sayfalarda Motorcycle kartı ve listeleri eklenmiş. Çerez sayfalarına `motorcycle.v1` satırı ve yeni tarih gelmiş.
- **nginx:** yalnız `/motorcycle/` yönlendirmesi ve kendi `play` bloğu eklenmiş, CSP gevşemesi yok.
- **Güvenlik:** pakette sır, dış istek, `eval`, çerez, tam ekran ya da history çağrısı ve QA köprüsü bulmadım.
- **Eşlik:** zip'in sha256 değeri tutuyor ve `play` ile aynı. Denemedeki 211 `site/` dosyası dalla aynı.
- **Kapılar:** build temiz, arc 0 ihlal, nginx kontrolü geçti, yeni sayfalarda kırık link ve boyutsuz görsel yok.

**2. Yayın kapısı**
- **Ölçümler:** kayıtlarda 632 satır, başarısız yok. Yeni Chromium koşusu açmadım.
- **Ölçüler:** 1003×564, 873×491 (`1366x657` koşusu), 830×467, Büyük pencere, 1920×1080, 360×800, telefon ve tablet.
- **Görüntüler:** toplu görünümlerde her ölçüden örnek açtım. Kırpılma ya da yarı saydam ×/ev görmedim. Oyunun kendi çıkışı yerinde.
- **Çıkış:** yarışta dikeye çevirince de duraklat ayarlarından da önce soruyor. En küçük yazı 12 px.

**3. Sonuç ekranı deneme derlemesiyle: kabul edilebilir**
Deneme derlemesi `24797fd`; `8bb9b70` ile `ts`, `www` ve `tools` farkı yok. `__QA__` yalnız test köprüsünü ve ayarlardaki "tüm pistler" anahtarını açıyor. Yayın paketinde sonuç ekranının kendisi görülmedi.

**Not:** `ozet-fs2.txt`'te 1920 tam ekran koşusu 13/35; betik tam ekran düşerse koşuyu yineliyor, son koşu 35/35.

**UNKNOWN (PASS saymadım):** gerçek telefon (kare hızı, dokunuş, yön kilidi), Safari, Firefox, iPhone/iPad, `uiq` dökümlerinin yeniden sayımı.

**4. Geri alma** (iki commit `main`'e düz ilerletmeyle girerse):
```
git revert --no-edit 4141c5f4..39af13f2 && git push origin main
```
Merge commit ile girerse `git revert -m 1 <merge> && git push origin main`. Fark nginx dosyasını da içerdiği için hem yayında hem geri almada sunucudaki nginx ayarı ayrıca uygulanıp yeniden yüklenmeli. `main` o sırada ilerlemişse aralık yeniden hesaplanmalı.

VERDICT: PASS (39af13f2b5670898e431f5a6657335514c6b7d37)
