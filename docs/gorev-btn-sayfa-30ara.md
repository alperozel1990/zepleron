# İş emri: Buy the Numbers yeni site sayfası (T303, 30 Ara) — AŞAMA 1: dal + ölçüm, main'e ALMA
**Onay (okundu, kayıt 7e0e5cc63e02 / c148541e, 30 Ara 08:46):** "Yeni site sayfası ve Play cümlesi yayınlansın". Play cümlesi BTN masasında; bizde yalnız site sayfası.
**T174 (D&D 2.0.2) aşama 1 bitip push'lanınca başla.** Dal `btn-sayfa`, tabanı `dd-202-yayin` (D&D BTN'yi beklemez; o dal BTN yüzünden değişmez). arc-implement + arc-check.

1. Metin: `docs/icerik/btn-sayfa-taslak-2026-12-30.md` + `~/projects/buynumbers/docs/site_page_review_2026-12-30.md` bölüm 1'deki 7 satır (çelişkide o kazanır). Alanlar: `stores.android` `com.zepleron.buynumbers`, `utm` (TR `buynumbers_tr_install_202612`, EN `buynumbers_all_install_202612`), `build_updated` 2026-12-11, yön Yatay. EN sayfada, SSS ve JSON-LD dahil, "raise / fold" kalmaz: "bid / pass".
2. Kareler: `~/projects/buynumbers/qa/page-frames/{tr,en}-0{1,2,3}.png` (commit `2800e52`); alt metinleri karede görünene göre yaz, resmi aç. assetqa REVIEW_REQUIRED; son kabul Alper'in kararı (`c148541e`): kayda yaz, eşik gevşetme.
3. "Bir maçtan tek karar" için şablona isteğe bağlı alan (TR: `tr-03`, EN: `en-03`; metin AYNEN). Alanı olmayan oyunların çıktısı bayt bayt aynı. Hayalet düğme yok. "Oyna" birincil, Play ikincil.
4. Oyun paketi (`aba078a`), kapak, önizleme videosu, yasal metin değişmez.
5. Ölçüm (yalnız site sayfası): TR+EN, 360×800, 412×915, 768, 1366×768, 1920×1080: taşma 0, yazı ≥12 px, düğmeler ölçü kuralında, "Oyna"/Play binmiyor (oyun çubuğu dar ekran dahil), Play bağlantısı doğru pakete. Öbür sayfaların farkı listelensin (Android listesi/rozet gibi zorunlu yansımalar dahil).
Kilit ve "bekleyici bırakma" kuralı: `docs/gorev-dd-202-yayin-30ara.md` madde 5.
Yeniden tarama, AdSense, reklam, sunucu işlemi YOK.
Rapor (kısa): commit, `dd-202-yayin`'e göre fark, ölçüm, geri dönüş.

## YAYINDA (30 Ara 10:19, T305)
main `fefb993b`; denetçi PASS. Canlı: TR+EN 200 ve dosyayla aynı, 6 kare, Play bağlantısı doğru, oyun açılıyor, konsol 0. Kanıt docs/kanit/btn-canli-30ara/.
Geri alma: `git revert --no-edit fefb993b && git push origin main && ssh web /usr/local/bin/zepleron-autopull.sh` (808e8105 içeriğine döner).
