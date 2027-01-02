# Denetim: 7 bulmaca (T307/T180) — oyun başına hüküm. Salt okunur; tarayıcı koşusu açma.
Aday: dal `bulmaca-yayin` `6c431195` (ilk ebeveyn canlı main `df7c4d74`; ağaç stage'deki `d21d025b` ile aynı). Yedi oyun, paket kodu puzzle-1 `4fe8db4`. Alper kareleri ve kapakları onayladı (11:17).
Kanıt: `/storage/emulated/0/Download/bulmaca7-yayin/<oyun>/` (karar.txt, json, jpg), `ozet.txt`; ızgara (yeni kapaklar, 13:55) `~/projects/zepleron/docs/kanit/bulmaca7-kapi/izgara7b/`; ESKİ kapaklı `docs/kanit/bulmaca7-izgara/` geçersiz. Emir: `docs/gorev-bulmaca6-yerlestir.md` (sondaki ekler güncel). Paket: `~/projects/puzzle-1/release/<id>`, teslim `docs/site/teslim.md`.
Kendin doğrula:
1. `git log df7c4d74..6c431195`: yalnız bu işin commit'leri; D&D 2.0.2 main'deki gibi, değişmemiş; başka oyunun paketi değişmemiş; zp puan/görev listesi değişmemiş. Her paket VERSION.json ile aynı.
2. Oyun başına kapı 27/27; TR+EN menü ve oyun içi görüntülerden masaüstü (1000×564, 830×467, 1920×1080), 360×800, telefon yatay olanları AÇIP bak: kırpılma, binme, küçük yazı. Çıkış standardı §6/1–6.
3. **Kapı betiği değişti** (şef yaptı): `docs/araclar/bulmaca7-kapi/olc.py` ile `olc.py.once-t180` farkı. İddia: 340/320 px dikey genişlik gerçek cihaz değildi, Safari çubuklu yatay yükseklikti; doğru ölçü 390×664 ve 375×547. Yerinde mi, eşik gevşetmesi mi? Yerinde değilse Tek Rota FAIL.
4. Izgara düzeltmesi (`d4f240af`): 6 ve 7 oyunla ana sayfa ve kategori; site adı kapak yazısına binmiyor; bugünkü oyunların kartları bozulmamış.
5. Sayfalar: TR+EN metin, canonical/hreflang/sitemap, oyun sayfasında `noindex` YOK, `/play/`'de var; nginx blokları yalnız eklenmiş.
6. Geri alma komutu yazılı ve denenmiş mi.
UNKNOWN yaz, FAIL sayma: gerçek iPhone/iPad. Gerçek Android telefon ölçümü ve Alper'in görsel onayı yayın şartı olarak ayrıca bekleniyor.
Rapor ≤15 satır: oyun başına PASS/FAIL tablosu + bulgular. Son satır VERDICT: PASS / FAIL (kapı geçen oyunları tek tek yaz).

## Ekler (30 Ara 14:00)
- Kapı eşikleri değişti, betik farkları `olc.py/olc.js` ile `*.once-*`: iPhone çubuklu görünümlerde tahta hücresi 44 (T311), merdiven tuşları (T313–T314; pakette tuşlar 48, istisna kullanılmıyor olmalı). İzin verilenin dışına taşmış mı?
- Az farkla geçen: merdiven "Nasıl oynanır" 1920×1080 (tahta %60,5, sınır %60). Görüntüyü aç.
- Izgara ve kapı `2610454c` üstünde ölçüldü; `6c431195` farkı yalnız D&D birleşmesi mi, doğrula.
- Geri alma `git revert -m 1 6c431195` şefçe denendi (ağaç = df7c4d74); bağımsız tekrarla.
- Izgara değişikliği bugünkü ana sayfayı 900–1279 px'te değiştiriyor: n0/n7 görüntülerine bak.
- Telefon ölçümü paralel sürüyor (T191 civarı); bu hükmün şartı değil, yayının ayrı şartı.
