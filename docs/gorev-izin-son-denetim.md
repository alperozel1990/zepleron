# Denetim: site-izin d2c61af3 + tel-v1 c6e0e4fd (son tur)

Salt okunur; dosya değiştirme, main'e alma, sunucuya bağlanma. Codex servisine bağlanamadığı için sende. Önceki tur yalnız kod okudu; senden ÇALIŞTIRILMIŞ kanıt istiyoruz.

- Hazır kopyalar: `~/projects/.zw-rev-izin` (d2c61af3), `~/projects/.zw-rev-tel` (c6e0e4fd).
- Farklar: `~/projects/zepleron/.argon/izin4.diff` (2. ve 3. tur düzeltmeleri), `tel5.diff`.
- Bulgu listeleri: `~/projects/zepleron/docs/site-izin-denetim-2.md`, `site-izin-denetim-3.md`. Tasarım: `site-izin-banner.md`.

## Koş
1. `portal/test_izin.py` (bütün parçalar), köprü testi, `portal/server/test_izin_ulke.py` düz ve `IZIN_NGINX_GEOIP2=~/.cache/geoip2-dene/src/nginx-1.31.8/objs/nginx` ile; tel testleri. Parçaları ayrı ayrı koş.
2. Uygulayanın testlerine güvenmeden tarayıcıda kendin dene:
   a. kabul → depo yazma+silme reddeder → Hayır → yeni sayfa: oyuna `granted` gitmemeli
   b. depo dolu ama silme çalışır → sayfa aç → yer açılsın → yeni sayfa yeniden sormalı
   c. iki sekme: birinde Hayır, ötekine `granted` geç gelir; ve tersi
   d. saat geri alınmış cihazda Hayır
   e. GERÇEK geri tuşuyla bfcache dönüşü (uygulayan bunu yalnız taklit etti)
   f. `/api/izin` hata, zaman aşımı ve `off`: daha önce kabul etmiş ziyaretçi dahil ölçüm kapalı
   g. hiçbir oyunda `tel:true` yokken sayfada sıfır etki
3. `izin_ulke.py`: `kapat` ile eşzamanlı `apply`; kilit tutulurken `onbaslat`.
4. İki kurulum belgesi: www-data'nın yazabildiği hiçbir dosya denetimden önce root olarak kurulmamalı ya da çalışmamalı.

Bulgu: dosya:satır, önem, kanıt, düzeltme. Koşamadığını UNKNOWN yaz. Rapor: `~/projects/zepleron/docs/site-izin-denetim-4.md` yolunda; bana kısa özet. Son satır VERDICT.
Capy Knots geniş kapak denetimi gelirse ONU ÖNCE yap (yayın bekliyor).
