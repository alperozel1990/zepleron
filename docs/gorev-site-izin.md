# Görev: site geneli izin banner'ı (2026-12-23)
Tasarım: ~/projects/zepleron/docs/site-izin-banner.md. Dal `site-izin`, `portal-game-exit` 19f68660 üstünden (main yeni ise main'i içine al). main'e ALMA, yayın YOK.
1. `site/assets/portal/izin.js` + stil + build.py (`games.json` oyun başına `tel:true`; hiç yoksa sayfalara hiçbir şey eklenmez, üretilen sayfalar aynı kalır).
2. Sağlayıcı seçimi: bugün yalnız `zp`. Google yolu (`ADSENSE_SCRIPT=True`) arkasında, TCF yanıtını okuyan kısım sahte `__tcfapi` ile test edilir. Aynı anda iki arayüz asla.
3. oyun-kopru.js: `init.consent` ve `consent` mesajı.
4. Alt bilgideki "Gizlilik ve çerez ayarları" bizim banner'ı da yeniden açsın (tel varken).
5. TR/EN metin taslağı (banner + çerez sayfası `zp.izin` satırı); Uyum onayına kadar taslak.
6. Test: ilk ziyaret, kabul, hayır, yanıtsız, geri alma, TR üç işaret, GPC, oyun açıkken kabul/geri alma mesajı, sahte TCF (AB evet/hayır/bölge gecikmeli), 360x800 / 412x915 / 915x412 / 1366x768 / 1920x1080: oynat düğmesi, alt şerit, klavye, sayfa kaydırma; uiq lint. Ekran görüntüleri.
Rapor: hash, test çıktısı, takıldığın noktalar.

## EK: ülke kapısı (ZORUNLU, 23 Ara)
Tasarımın "Ülke kapısı" ve "Veritabanı seçimi" bölümleri. Bu dalda: istemci (`/api/izin`, 3 sn, her hata `off`), nginx taslağı (geoip2, `map` → ask/off, no-store, günlük kapalı, `/api/tel/v1` ek emniyet kuralı bir örnek olarak; tel-v1 dalına DOKUNMA), aylık indirme + doğrulama + geri alma betiği (bozuk/eski dosyada `off`), kurulum belgesi. Modül kurulu değilken main'e girerse `nginx -t` kırılır: taslak etkin yapılandırmaya GİRMESİN, docs altında dursun.
Test: ask/off/hata/zaman aşımı/eski veritabanı; kabul etmiş ziyaretçi sonradan `off`; banner `ask`'tan önce hiç çizilmiyor; ülke kodu yanıtta ve localStorage'da yok. Önceki "dışarıdan TR işareti" eki bununla karşılanır.
Gizlilik metni taslağına ülke kontrolü cümlesi TR/EN.
