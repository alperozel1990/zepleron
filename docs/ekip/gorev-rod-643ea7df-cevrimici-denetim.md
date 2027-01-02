# Denetim: RoD `643ea7df` ÇEVRİMİÇİ bölümü + kesin hüküm. Salt okunur; oyun açma, tarayıcı koşusu, sunucu değişikliği YOK.
Önceki hükmün: PASS, çevrimiçi hariç, ŞARTLI. RoD şefi 1 Oca 12:57'de yazdı: "SUNUCU HAZIR, 5 VE 8 YAN YANA AÇIK". Çevrimiçi denemeyi Zepleron şefi koştu (başsız Chromium, stage portal sayfası).
Kanıt `/storage/emulated/0/Download/rod-yayin/643ea7df/cevrimici/`: `ozet.txt`, `log-*.txt`, kareler, `oda-1/` (ilk oda koşusu), `canli/` (canlı 106488e0). Araç `docs/araclar/rod-kapi/olc.py` (bölüm `cevrimici`, öncesi `olc.py.once-cevrimici`), `oda_stage.py`.
1. **Yol:** stage istemcisi HER bağlantıda `/u/7778`, hiç `/u/7777` yok mu? Canlı 106488e0 `/u/7777` mi?
2. **Hızlı maç:** 1003×564 ve 844×390: başladı, sonuç ekranına ulaştı, maç içinden çıkış (ODADAN ÇIK / ÇIKIŞ → soru → ÇIK) temiz, KÜÇÜLT çalışıyor, JS hatası 0?
3. **Oda:** iki istemci aynı kod, ikisi maçta, biri çıkınca öbürü sürüyor?
4. **FAIL satırları (hepsini kendin doğrula, araç gevşetilmiş mi bak):** `log-1003x564-hizli-1.txt` sonuca ulaşmadı → şef: maçın süresi yok, son kalan kazanır (`~/projects/rod-nesne-cila/rust/sim/src/storm.rs` başı, en kötü ~9 dk), bekleme 230 sn'ydi; tekrarı `log-1003x564-hizli-2.txt`. `oda-1/log-oda.txt` iki FAIL → masaüstü maçında fare hedefi yok; çıkış sorusu açıkken ÇIKIŞ örtülebilir (standart §3); tekrarı `log-oda.txt`. `canli/log-canli-106488e0.txt` tek FAIL → yeni pakete özel dosya denetimi eski pakete uygulanmış.
5. **Bağlantı döngüsü:** `tur-1/log-844x390-hizli.txt` maçta 13:13'ten sonra ~1,5 sn'de bir yeni `/u/7778` bağlantısı (245), şef durdurdu. Şefin okuması: kare arası 1 sn'yi geçince istemci yeniden bağlanıyor (`rust/client/src/online.rs` `PAUSE_GAP`), yazılımla çizim fırtınada o kadar yavaşladı; dosya `106488e0` ile aynı. Karşılaştırma `../hiz/log-hiz.txt` (yeni) ve `../hiz/canli/log-hiz.txt` (canlı), sunucular kapalı, ÇÖL. Doğru mu, yeni pakette gerileme var mı, yayını durdurur mu? Sonraki koşular oyunun DÜŞÜK görüntü ayarıyla yapıldı.
6. Kareleri AÇ (en az 8): arama, maç, sonuç, duraklat, oda, kod tuşları, çıkış sorusu, KÜÇÜLT önce/sonra. Taşma, binme, okunmayan yazı?
7. Ek: `ui.pack`/`packs.json` inmeyince telefonda çıkış (`../log-tel-844x340-tr-engelui.txt`, `-engelliste.txt` ve kareleri): engel mi?
Rapor ≤12 satır; engel olan/olmayan ayrı; **çevrimiçi dahil KESİN hüküm**; son satır VERDICT: PASS / FAIL.

**Başlamadan:** `cevrimici/ozet.txt`'te "BITTI" satırını bekle (30 sn'de bir bak, en çok 11 dk; son koşu masaüstü sonuç ekranı). "DURDU" yazarsa nedenini rapora yaz.
