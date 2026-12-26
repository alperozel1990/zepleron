# site-izin denetim 1 (Codex, e81cd6c) — REVISE, 23 Ara. Capy yayınından SONRA düzeltilecek (yeni commit, uç ff4a176b üstüne)
Ayrıntı: ~/projects/zepleron/.argon/codex-izin.txt
1. ~~TCF amaç 8 VE 10~~ sonraki commit'te kapandı (test var); ikinci turda doğrulanacak.
2. **YÜKSEK izin.js:34** localStorage yazılamazsa "Hayır" uygulanmıyor, eski `granted` geçerli kalıyor, oyun kayda devam eder. Bu sayfadaki yeni yanıt depodan öncelikli olsun, `denied` hemen gitsin; diğer sekmelere depolama dışı yol (BroadcastChannel); test.
3. **YÜKSEK izin_ulke.py:168** nginx reload başarısızsa sonraki koşu dosya aynı diye atlıyor; `kapat` uygulanmamışken başarı bildiriyor. Kalıcı "reload bekliyor" durumu, yeniden deneme, doğru çıkış kodu.
4. **YÜKSEK izin_ulke.py:127** MMDB silinmiş/bozukken nginx yeniden başlarsa SİTE AÇILMIYOR. nginx'ten ÖNCE (ExecStartPre) yerel denetim: geçersizse atomik CONF_OFF. Silinmiş + bozuk dosyayla yeniden başlatma testi: site açık, kapı off.
5. ~~GPC gerekçesi~~ sonraki commit'te kapandı; ikinci turda doğrulanacak.
6. ORTA izin.css:21 alt bilgiden açılan panel Google mesajıyla birlikte görünebilir; ikisi birden asla.
7. ORTA izin.js:34 saklanan kaydın sürümü (`v`) okunmuyor; bilinmeyen/eski sürüm `granted` SAYILMASIN.

## Uyum D17 (23 Ara) — aynı tura
8. Banner'a, "Details"ten önce: EN "You can change this anytime at the bottom of the page." · TR "Kararını istediğin an sayfanın altından değiştirebilirsin." (Metin uzuyor: 360x800 ve 915x412 yeniden ölçülsün, Oynat düğmesi açıkta kalsın.)
9. "Details" gizlilik sayfasında DOĞRUDAN hamle kaydı bölümüne gitsin (sabit çapa, TR+EN). O bölümde: rastgele kod, saklama süresi, Almanya, geri alma yolu. Bölüm tel-v1 metniyle yayınlanacağı için banner ondan önce açılamaz: build denetlesin (çapa yoksa hata).
10. "Details" dokunma alanı (~19 px) ≥48 px; uiq ile ölç.
11. Banner açıkken sayfa sonuna kaydırınca alt bağlantı ("Gizlilik ve çerez ayarları") banner'ın altında kalmıyor mu: her boyutta ekran görüntüsüyle doğrula.
