# İş emri: yasal-metin son hali (B sürümü)

Tek kaynak: `~/projects/studio-ops/docs/uyum/yedek-metni-2026-12.md`, yalnız "1. zepleron.com" bölümü. Önceki taslak cümleler geçersiz.
Dal: `yasal-metin` (f16f953c üstüne), önce main'i birleştir. main'e ALMA.
1. §7 sağlayıcı satırı + aktarım cümlesi (GitHub), §8 Yedekler, §9 **B** (62c240e sonrası), silme sayfası `portal/build.py` 1967 / 1982 ve data-done 1970 / 1985. TR+EN birebir.
2. Çelişki taraması: başka yerde "hemen ve kalıcı", "verin kalmadı", "sunucudan … siler" gibi aynı söz kaldı mı (portal.js / profilim.js hesap silme iletileri, SSS, koşullar, EN karşılıkları dahil). Dosyada karşılığı olmayan yeri değiştirme, bana satırıyla yaz.
3. Dört oyunun kendi politika sayfalarına (site/ altında) DOKUNMA; 2. bölüm bekliyor.
4. Tarih ve üstteki not: yayın günü değişecek; notta yedek bilgisi de geçsin mi, dosyada yazıyorsa ona uy, yazmıyorsa bana sor.
5. `docs/yasal-metin-eski-yeni.md`yi CANLI metin ↔ son metin olarak yeniden üret (sahip bunu okuyacak), dosyayla karakter karşılaştırması yap.
6. Silme sayfası görünümü 360 ve 1366 px; silme akışının testleri.
Site denetçi PASS → bana commit. Yayın üç koşula bağlı: 62c240e canlı, elle alınmış yedekler silinmiş, sahip onayı.

## Sonradan eklenecek (Uyum metni bekleniyor, şimdi yapma)
- Silme sayfasındaki "Oyun içi hesaplar" listesine Totem Quest (games.json `app_legal: false`; kendi hesabı ve oyun içi silmesi var). Metin gelince aynı dala, aynı denetime girer.

## KAYNAK SÜRÜMÜ: studio-ops 394e8ef (f3d8cc3 geçersiz)
Uygula: 1.1–1.4 + 1.6 (B). 1.5 (A) yalnız kontrol içindir, uygulanmaz. Yeni: §9 e-posta cümlesi ve silme sayfasında ad istisnası. Kontrol: `docs/uyum/yedek-metni-kontrol.py` (17 blok f16f953c'de tam bir kez). Dosyayı `git show 394e8ef:docs/uyum/yedek-metni-2026-12.md` ile al.

## SON COMMIT (tek seferde, f17b9725 üstüne)
A. `docs/uyum-son-tur-2026-12-23.md`: (1) (2) (4, yalnız TR) (5) (7) birebir; (3) ve EN §11 KALIR; üst not (6).
B. Totem Quest gizlilik ekleri: studio-ops dfab0cc `docs/uyum/totemquest-metin.md` bölüm 1 (§3, §8, §9 + çerez satırı), "bugün yayınlanabilir" sürüm. Süreli §8 sürümü UYGULANMAZ (temizlik kurulu değil). §9 eki, B sürümündeki "Yedekler" maddesine atıf yapıyor; bölüm numarası tutsun.
   Uyum metni 1f4b166 koduna göre yazdı ve canlı paketle karşılaştırmadı: canlıdaki TQ sürümünde (24a6217 ve `site/totemquest/play`) §3/§9/çerez cümlelerini doğrula (tq.* kayıtları, silmede ne gidiyor, maç kaydında kimlik ve ad kaldırılıyor mu). Tutmayan cümleyi yazma, bana satırıyla bildir. TQ deposunda dosya değiştirme.
C. Eski/yeni belgesini yeniden üret; 360 ve 1366 ölçümü; Site denetçi PASS; main'e alma.
Bundan sonra metin DONDURULUR: yeni öneri yalnız yanlış bir cümle bulunursa.
