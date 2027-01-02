DENETİM RoD 334e74cc: **PASS.** Canlıyı durduracak bulgu yok. Aşağıdaki iki şeyi "yayınla" öncesi bilmen gerek: **ÇIKIŞ bir durumda FÜZE'ye biniyor** ve **`--prev` ile geri dönüş çalışmıyor**.

**1. Fark ve eşlik**
- **Kapsam:** `74291b96..fe640eae`; `games.json` (RoD), `build.py`'de `rideordie`'nin bekleme listesinden çıkması ve iki RoD sayfası. Yasal metin, nginx ve başka oyun değişmemiş.
- **Deneme:** paketin sunulan 145 dosyası zip ile, sayfalar dalla aynı.
- **Paket:** sha256 tutuyor, kurulum betiğinin doğrulamasından geçti, dış adres listesi canlıdaki paketle aynı. CSP canlıyla aynı.
- **Kapılar:** build temiz, arc 0 ihlal, nginx kontrolü geçti.

**2. Kapı**
- **Ölçümler:** kayıtlarda 409 satır, 2 FAIL (geri sayım).
- **Görüntüler:** ölçülen görünümlerde kırpılma, yarı saydam site düğmesi ya da ÇIKIŞ binmesi görmedim; maçta soruyor.
- **Gizlilik/Destek düğmeleri:** oyun paketine ait, canlıdakinde de var, bir şeye binmiyor.
- **Gerçek telefonda binme:** Opera'da tam ekran düşünce (uygulama değiştirme, ilk Geri) yükseklik yaklaşık 180 px'e iniyor. ÇIKIŞ FÜZE'nin üstüne, NİTRO ile KALKAN da oyuncu simgelerine biniyor (`opera-donunce.jpg`). İlk dokunuşta tam ekran dönüyor ve ÇIKIŞ onay istiyor.
  - Bunu yayın engeli saymadım: geçici bir durum ve canlıda köşede site ×/ev düğmeleri var. "Hiçbir öğeye binmez" şartını harfiyen uygularsan karar senin.
  - RoD'a sonraki paket için: yükseklik 300 px altındayken yerleşim.

**3. Geri sayım ve "PARK": durdurmaz**
`6f9d8035` ve `334e74cc` paketlerini yerelde 844×340'ta açtım: canlıdakinde de aynı. Yalnız 3 sn'lik sayımda kutular kesişiyor, rakam okunuyor. 667×320'yi karşılaştırmadım. Ayrıca canlıdaki pakette hata raporu kutusu 844×340'ta üstten ve alttan kesik; yenisinde düzelmiş.

**4. §6/8 telefon kanıtı: yeterli, dolaylı**
Adres ve durum çubuklarının yokluğu, Opera'nın kendi düğmesinin de görünmemesiyle birlikte makul bir dayanak. `fullscreenElement` **UNKNOWN**. Chrome'da "uygulama değiştirme" ve "Geri" satırlarının görüntüsü yok, yalnız uygulayanın beyanı. Chrome bildiriminin BAŞLA'yı örtmesi tarayıcıdan geliyor.

**5. Geri dönüş: düzeltilmeli**
`rapor.md`'de komut yazılı değil. `--prev` kopyasından geri kurulum `Missing package files: README.md, nginx.conf.example` hatasıyla duruyor (denedim). Eski **zip** kullanılmalı; o yol çalışıyor. Zip: `~/projects/ride-or-die/build/release/rideordie-play-6f9d8035.zip`, sha256 `286caf2198815a89…`. Yayından önce sunucuya konsun.

- **Yayın sırası:** önce paket, sonra site. Ters sırada oyunda çıkış kalmaz.
- **Geri alma sırası:** önce site, sonra paket:
```
git revert --no-edit fe640eae && git push origin main
ssh web /usr/local/bin/zepleron-autopull.sh
# sunucuda, depo kökünde; eski zip boş bir klasöre açılmış olmalı
python3 portal/rod_play_install.py <açılan-6f9d8035> --dest /var/www/zepleron/site/rideordie/play
```
Sunucu adımlarını sunucuda denemedim. `fe640eae`'nin commit mesajı hâlâ eski paketi (`f0fec2b1`) anıyor.

**Diğer UNKNOWN:** iPhone/iPad, canlıda çevrimiçi maç (yayından sonra bakılmalı).

VERDICT: PASS (fe640eae3d8660af7dc87c5606804a92797bf4bf)
