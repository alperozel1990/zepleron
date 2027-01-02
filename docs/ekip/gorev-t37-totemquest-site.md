# T37 — Totem Quest site hazırlığı (STAGE'DE, CANLIYA ALMA)

Repo: ~/projects/zepleron-website-pyayin (origin/main üstüne yeni dal `totemquest-hazirlik`; main'e ALMA, push yalnız dal). Prensesin Yolu'nu şablon al.
Metin (TR): "Totem Quest — 2–6 kişilik sıra tabanlı totem ve canavar oyunu; ortak canavarlarla savaş, 6 farklı totemi ilk tamamlayan kazanır. Web ve Android'de birlikte oyna." EN karşılığını sen yaz (kısa, doğal).

Yapılacaklar:
1. site/oyun/totemquest/index.html ve site/en/game/totemquest/index.html (prensesinyolu sayfalarından türet; Prensesin Yolu'na özel her şeyi temizle; JSON-LD, canonical, hreflang, play linki /totemquest/play/).
2. Ana sayfa (site/index.html + site/en/index.html): prensesinyolu kartını Totem Quest ile DEĞİŞTİR (data-id="totemquest"); data-games, data-day, data-rel, panel-recent vb. listelerdeki prensesinyolu -> totemquest. Kart görseli henüz yok: geçici yer tutucu kullan, dosya adını not et (görsel sonra gelecek).
3. site/sitemap.xml: prensesinyolu girişlerini totemquest yap.
4. site/deploy/nginx/zepleron.conf: /totemquest/play/ bloğu (prensesinyolu play bloğunun aynısı, yol /totemquest/play/); /prensesinyolu/ ve /oyun/prensesinyolu/, /en/game/prensesinyolu/ -> 301 /oyun/totemquest/ (EN -> /en/game/totemquest/). site/prensesinyolu/play paketini bu dalda SİLME (geri alma için; yönlendirme conf'ta yeterli, silme yayın günü).
5. Paket yok henüz: site/totemquest/play/ için yalnız boş yer tutucu EKLEME; yayın günü paket gelecek.
6. Kabuk bandı: oyun sayfasında site home/X düğmelerinin konumunu ölç ve yaz: telefon kabuğunda (shell.center 'phone', ?zone=1) home + X yan yana üst ortada, üstten 4px aşağıda, kanvas üzerinde ortalı, safe-area farkıyla; masaüstü tam ekranda değişmedi. Totem Quest istemcisinin boş bırakacağı bandın px ölçüsünü (915x412 ve 412x915) çıkar ve docs/ekip/totemquest-kabuk-bandi.md'ye yaz.
7. Yerel/stage doğrulama (canlıya DEĞİL): HTML geçerli, linkler, grep'te kalan 'prensesinyolu' yalnız bilerek bırakılanlar (silinmeyen eski paket + yönlendirme). Dal sha + yayın günü adımlarını raporla.
Sır yazma. Rapor: kısa; bitmediyse DURUM: DEVAM.
