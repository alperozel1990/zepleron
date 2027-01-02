# site-izin denetim 2 (Codex, e81cd6c..441017fa) — SONUÇ: REVISE

23 Ara 2026. Banner canlıda değil. Beş bulgunun beşi de düzeltilecek; kararlar aşağıda.

1. **HIGH · `site/assets/portal/izin.js:69`** — `setItem` ve `removeItem` ikisi de reddedilince geri alınan kabul sonraki sayfada `granted` olarak canlanıyor.
   **Karar:** sayfa açılışında saklı `granted` yalnız depo yazılabiliyorsa geçerli sayılır (deneme anahtarını yaz + sil). Yazılamıyorsa durum kapalıdır, ölçüm açılmaz.
   Test: `granted` kayıtlı → yazma ve silme hata verir → Hayır → YENİ sayfa → açık olmamalı.
2. **HIGH · `izin.js:143`** — BroadcastChannel iletisinde sıra bilgisi yok; geç gelen `granted` daha yeni `denied`ı eziyor.
   **Karar:** kalıcı yazılamayan `granted` hiç yayınlanmaz. Kanaldan yalnız kapatan karar (`denied`) kabul edilir; `granted` diğer sekmelere yalnız depo üzerinden geçer (alıcı iletiye değil depodaki değere bakar).
   Test: iki olay kaynağının ters teslim sırası, her iki yönde.
3. **HIGH · `portal/server/izin_ulke.py:196`** — eşzamanlı `apply`/`kapat` kilitsiz; biri ötekinin başarısız-reload işaretini siliyor, çalışan nginx açık kalıp disk kapalı görünüyor.
   **Karar:** yapılandırma, veritabanı ve işareti değiştiren bütün komutlar ortak `flock` altında. `onbaslat` nginx'in başlamasını bekletmemeli: `systemctl reload/restart` çağıran işlem kilidi tutarken `onbaslat` aynı kilidi beklerse kilitlenme olur; süreli deneme + alınamazsa güvenli düşüş (CONF_OFF) kullan, seçimi `docs/izin.md`ye yaz.
   Test: denetçinin iç içe senaryosu + kilit tutulurken `onbaslat`.
4. **HIGH · `portal/server/nginx-izin-onbaslat.conf:7` ve `zepleron-izin-ulke.service:10`** — root olarak çalışan betik www-data'nın sahibi olduğu depoda; www-data'yı ele geçiren root olur.
   **Karar:** betik `/usr/local/lib/zepleron/` altına root:root 0755 dizin / 0644 dosya olarak kurulur, bütün birimler oradan çalıştırır. Betiğin okuyup uyguladığı her dosya (conf şablonu vb.) da depo dışından gelmeli. Kurulum adımı sahiplik ve yazma yetkisini üst dizinlerle birlikte doğrular. Otomatik çekme bu kopyayı GÜNCELLEMEZ; güncelleme elle kurulum adımıdır, belgeye yaz.
   Aynı kalıp `tel-v1`: `zepleron-tel.service:10` ve `zepleron-tel-bakim.service:10` `zptel` kullanıcısıyla çalışıyor ama betik www-data'nın yazabildiği depoda. Root değil, yine de ayrımı bozuyor: www-data ölçüm verisine ulaşabilir. Aynı dizine kur, `tel-v1`de ayrı commit.
5. **MEDIUM · `izin_ulke.py:251`** — `current()` try dışında; geçersiz UTF-8 yapılandırmada CONF_OFF yazılmıyor, site açılmıyor.
   **Karar:** `current()` korunan bloğa girer; okuma/çözümleme hatasında da atomik CONF_OFF. Test: geçersiz UTF-8 ile yeniden başlatma.

## Bitince
- `python3 portal/server/test_izin_ulke.py` hem düz hem `IZIN_NGINX_GEOIP2=~/.cache/geoip2-dene/src/nginx-1.31.8/objs/nginx` ile; iki sayıyı da yaz.
- `site-izin`e güncel `main`i (e965b0a9 ya da sonrası) birleştir, yapıyı yeniden üret, dalı gönder. main'e ALMA, sunucuya dokunma.
- Commit özetlerini Orkestratör'e yaz; üçüncü tur Codex denetimi delta üstünde yapılacak.
