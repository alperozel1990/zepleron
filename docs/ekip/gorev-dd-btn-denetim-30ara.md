# Site denetimi: D&D 2.0.2 yayını + BTN sayfası (30 Ara, T302/T303). Salt okunur. İKİ AYRI HÜKÜM.
main'e dokunma, push yok. Taban origin/main `808e8105`.
**A) D&D:** dal `dd-202-yayin` `6eb58a6d`, worktree `~/projects/zepleron-website-dd`. İş emri `docs/gorev-dd-202-yayin-30ara.md`, kanıt `~/.cache/dd202y/kanit/`. Onayın kapsamı: TR+EN sayfa, 6 görsel, 2 video, web 2.0.2.
1. Birleşme: main'in yeni işleri (Eşik, Motorcycle, RoD) kaybolmamış; öbür sayfalarda yalnız D&D kartı/listesi + karmalar; öbür oyun paketleri aynı. Geniş kapak, destek sayfası, stüdyo cümlesi main'deki gibi.
2. Paket = zip (sha iş emrinde). Metin: `docs/icerik/web-icerik-2026-12-30.md` 1a'daki eski iddialardan TR/EN/JSON-LD'de kalan var mı; tarih 30 Aralık.
3. Kapı: görüntüleri KENDİN aç (1000×564, 873×491, 830×467, Büyük pencere, 1920×1080, 360×800, telefon yatay, tablet): kendi çıkış düğmesi yerinde ve bir şeye binmiyor, hayalet düğme yok, yazı ≥12 px. 2.0.1 kaydıyla açılış.
4. Gerçek Android ölçümü (standart §6/8) ayrı işte yapılıyor; hükmünü onsuz ver, "yayın şartı" diye yaz.
**B) BTN:** dal `btn-sayfa` `ae42351d` (tabanı `6eb58a6d`). İş emri `docs/gorev-btn-sayfa-30ara.md`, kanıt `~/.cache/dd202y/kanit-btn/`, `kanit-btnkare/`, `kanit-btn-once/`.
1. Metin = taslak + `~/projects/buynumbers/docs/site_page_review_2026-12-30.md` bölüm 1; EN'de raise/fold yok. Kareler = onaylı 6 PNG (`2800e52`), alt metin karede görünenle uyuşuyor.
2. Play bağlantısı doğru paket; Oyna birincil. Alanı olmayan oyunların sayfası değişmemiş. Oyun paketi `aba078a` aynı.
3. `yon_bilgi` (yalnız bilgi kutusunda "Yatay") kararı doğru mu; uygulayıcının "eski sayfada da var" dediği FAIL'ler gerçekten eski mi.
Geri alma komutlarını doğrula. Telefonda aynı anda tek ağır iş; tarayıcı açacaksan `flock ~/projects/puzzle-1/.tmp/agir.lock`. Bekleyici bırakma.
Son iki satır: "A VERDICT: PASS|FAIL" ve "B VERDICT: PASS|FAIL".
