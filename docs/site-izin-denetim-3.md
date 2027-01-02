# site-izin denetim 3 (3b0a4cc8) ve tel-v1 birimleri (89eb556d)

23 Ara 2026. Codex servisine bağlanamadı; ayrı bir Claude oturumu inceledi. SONUÇ: ikisi de PASS, 5 düşük bulgu.
**Sınır: yalnız kod okundu, hiçbir test ya da senaryo koşulmadı.** Bu yüzden yayın onayı sayılmaz; düzeltmelerden sonra test koşabilen bir denetçi son turu yapar.
Orkestratör'ün kendi koştuğu: `test_izin_ulke.py` gerçek geoip2 ile 76/76 (3b0a4cc8).

Beşi de düzeltilecek:
1. `izin.js:56` — depo yazmayı reddedip SİLMEYE izin verirken (depo dolu) saklı kabul duruyor, düğme gizli, geri alınamıyor; yer açılınca kabul yine sayılıyor. → Açılışta `!canStore` ve kayıt `granted` ise kaydı silmeyi dene. Test: setItem reddeder, removeItem çalışır; sonraki yazılabilir sayfa yeniden sorar.
2. `izin.js:42` — cihaz saati geri alınmış + depo kilitliyken "Hayır" düşüyor. → `denied` ile yerine geçtiği kaydın saatini de tut ve yayınla; `settle()` bellekteki kararı yalnız `r.at > max(mem.at, mem.eski||0)` ise bıraksın. Test: iki sekme ve bfcache dönüşü.
3. `docs/izin-ulke/KURULUM.md:31` — birimler özet denetiminden ÖNCE systemd dizinlerine kopyalanıyor. → Önce root'un geçici dizinine kopyala, `sha256sum -c`, geçerse kur. `tel.md` kurulumunda aynı sıra varsa onu da düzelt.
4. `KURULUM.md:38` — `/var/lib/zepleron` yoksa denetim boş yere DUR veriyor. → Döngüden önce `install -d -o root -g root -m 755 /var/lib/zepleron`.
5. `tel-v1` `docs/tel.md:108` — güncelleme talimatı birim değişikliğini kapsamıyor. → `daemon-reload` ve timer'ı yeniden başlatmayı ekle.

Bitince: bütün izin/köprü/tel testlerini koş, sayıları ve iki commit özetini yaz. main'e alma, sunucuya dokunma.
