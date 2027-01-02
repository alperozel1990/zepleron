# Sahipten beklenenler (23 Aralık 2026)
1. **zp 31c458d canlıya çıksın mı?** (d332ef7 + Capy Knots listede; stage geçti 23 Ara. Totem Quest ve Capy Knots kaydı, liste dışı oyun reddi, tek XP hesabı.) Stage geçti. Öneri: EVET.
2. ~~Capy Knots Türkiye~~ KARARLAŞTI (sahip: "risk almıyom işin doğrusunu yapalım"): K13 kapanana kadar kapalı. İş kartı studio-ops docs/platform/k13/paket.md §8; bu soru TEKRAR SORULMAZ. Dikkat: büyük firmaların sözleşmeyi imzalayacağına dair kanıt yok; paketin önerdiği yedek yol Türkiye'de küçük telemetri sunucusu.
3. ~~Rıza şeridi~~ KARARLAŞTI (23 Ara): oyunda soru yok, site genelinde tek banner (site-izin-banner.md).
4. **DigitalOcean > Droplets > zepleron.com > Backups & Snapshots:** otomatik yedek açık mı (günlük/haftalık), elle alınmış snapshot var mı, tarihi?
5. **support@zepleron.com** deneme e-postası size ulaşıyor mu?
6. **Sunucuda tek satırlık günlük ayarı** (logrotate `notifempty` → `ifempty`): canlı gizlilik sayfasındaki "IP en fazla 90 gün" sözü ancak bununla (ve 4. madde ile) garanti olur. Hamle kaydından bağımsız. Öneri: EVET.
Sonra gelecek (şimdi karar gerekmez): tel servisinin sunucuya kurulumu + gizlilik metni yayını; eski yüklenmiş avatarların silinmesi.
7. **Telefonda 5,8 GB geçici test dosyası silinsin mi?** Kendi yayın ölçümlerimizden kalan 42 tarayıcı profili (`~/.cache/tq-olcum`); kanıt yok, betikler ve paketler korunur. Acil değil (16 GB boş). Öneri: EVET.
8. **Canlı gizlilik sayfasındaki yanlış aktarım cümlesi değiştirilsin mi?** Metin hazır (Uyum D15, studio-ops docs/analitik/tel-v1-uyum-d15.md): "standart sözleşme veya açık rızaya dayanır" kalkar; yerine verilerin yurt dışında, Almanya'da tutulduğu yazılır. Öneri: EVET. Bu cümleyi doğru yapar, aktarımı hukuka uygun HALE GETİRMEZ. AB/BK güvence cümlesi (Oracle için) doğrulanmadı, avukata.
   **Avukata sorulacak (K13 ile birlikte):** dayanak sağlanana kadar Türkiye'den gelen hesap, giriş ve ödeme verisi ne olacak? Bugün Almanya'ya aktarılıyor.
9. **Kurulum onayı isterken söylenecek:** Türkiye tahmini kesin değil; dili ve saati (ya da ülke kapısı eklenirse VPN/veritabanı) yanıltan bir cihaz banner'ı görüp kabul ederse kaydedilir.

## (E) Bugünkü sunucuda yetki açığı — 23 Ara, Site denetçi buldu
- **Ne:** Siteyi güncelleyen otomatik görev root olarak, web hesabının (www-data) sahibi olduğu klasörde git çalıştırıyor. Web hesabını ele geçiren biri buradan bütün sunucuyu alabilir. Yerelde denenip doğrulandı; sunucudaki gerçek betik henüz okunmadı. Kötüye kullanıldığına dair bir bulgu yok, kontrol de edilmedi.
- **Öneri:** Yeni sunucuyu beklemeden küçük düzeltme: klasör root'un olsun, web hesabı yalnız okusun; güncelleme betiği sahipliği geri vermesin. Site kapanmaz. Önce salt okunur bakış (gerçek betik, klasöre www-data olarak yazan bir şey var mı, `.git/config` ve `.git/hooks` temiz mi), sonra uygulama.
- **Sahipten gereken:** sunucuya bağlanma ve bu düzeltme için "tamam".

## Durum (23 Ara akşam): yayına hazır, sahip onayı ve yeni sunucu bekleyenler
- İzin banner'ı: `site-izin` 0c8e1567, Site denetçi PASS (4. tur + delta; ilk iki tur Codex). main ilerlerse birleştirip yeniden build + delta denetim.
- Ölçüm servisi: `tel-v1` c6e0e4fd, PASS.
- Açılış sırası: yeni sunucu → ülke kapısı → ölçüm ucu → gizlilik metni → banner → Capy adresi. Her adım ayrı onay.
- Denenmedi: Ubuntu 26.04'te kurulum, gerçek DB-IP dosyası, gerçek Google onay penceresi, Safari/Firefox, gerçek telefonda geri tuşu.

**Madde 8'e ek (23 Ara):** aynı yayında çerez ve gizlilik sayfalarına hesap panelinin tarayıcıda tuttuğu kayıtlar eklenecek (Google adı ve resim adresi, Zepleron adı, eski takma ad). Metin: `cerez-gizlilik-duzeltme.md`. Dal hazır olunca tek onayla ikisi birden.

## Madde 8, SON HAL (23 Ara akşam): sahip onayına hazır
- Dal `yasal-metin` f16f953c. Uyum: UYGUN. Site denetçi: PASS (4151e04b; sonrasında yalnız EN çerez satırında "first name" → "name", yayından önce tek satır denetim).
- Onay gelirse: tarih yayın gününe çekilir → main → canlı kontrol → DURUM.md. 30 gün duyuru gerekmiyor (Uyum). zp-silme canlıya çıkınca §9 istisnası kısaltılır.

**Madde 1 değişti (23 Ara akşam):** eb001184 yerine zp-silme b862ee94 (sha256 327fb067…d81b; eb001184'ü içerir) stage'e verildi. Stage geçerse sahibe tek onay olarak bu sorulur.

## Madde 1, SON HAL (23 Ara gece): sahip onayına hazır
- Sürüm: zp-silme 62c240e8f6ad5b15b7f8363b4ac18623a4816b9c, zp.js sha256 dbc27036329cb2a7b779680a015dafc83e48262010601ea0b334c9a694b7156d. Site denetçi PASS; stage 9/9 + skor 12, Paddle 11, SDK 11. Canlı 72d5dcc.
- İçerik: Totem Quest ve Capy Knots kaydı, liste dışı oyun reddi, tek XP hesabı + hesap silmede kimlik kalmaması, süresi dolan kayıtların temizliği.
- Kurulumu studio-ops yapar: yedek → kurulum (birkaç sn yeniden başlama) → duman testi. Geri alma tek komut (72d5dcc), veri düzeltmesi gerekmez. Sahibin sözü AYNEN ve tarihiyle iletilecek.
- Canlı olunca: zp-silme + sdk-test-oyun main'e; gizlilik §9 istisnası Uyum'un kısa sürümüne döner.
- SINIR: silinen hesabın kimliği yedeklerde kalır (sunucuda 14 gün; şifreli yedek deposunun git geçmişinde SÜRESİZ). studio-ops Uyum'a soruyor. Gizlilik §9 "hemen ve kalıcı" ve kısa sürümdeki "süre dolunca kayıt silinir" bununla birlikte okunmalı; kısa sürüm Uyum yanıtı gelmeden yayınlanmaz.

**Madde 8 BEKLEMEDE (23 Ara gece):** studio-ops §9 "hemen ve kalıcı" cümlesi ve yedek cümlesi için Uyum'a sordu. Yanıt gelince yasal-metin'e eklenir → Site denetçi → sonra yayın. Sahip bu arada "tamam" derse bile önce bu cümle eklenir ve son hali kendisine gösterilir.

**DÜZELTME (23 Ara gece, studio-ops):** "git geçmişinde SÜRESİZ" YANLIŞTI. Yedek geçmişi her gece 29 güne budanıyor (GitHub'da doğrulandı, 29 kayıt). Silinen hesap düzenli yedeklerden 30 gün içinde çıkar. İstisna: 21 Kasım'da elle alınmış dökümler (telefon + PC); silme onayını studio-ops sahipten istiyor.
Yasal metni bekleten üç iş: elle dökümlerin silinmesi, GitHub'ın sağlayıcı/aktarım bölümüne eklenmesi, §9 cümlesi (Uyum yazıyor). zp 62c240e onayı bunları BEKLEMEZ.

**Yasal metin planı:** Uyum'un son dosyası (studio-ops docs/uyum/yedek-metni-2026-12.md) gelince yasal-metin dalı bir kerede güncellenir (§7, §8, §9, silme sayfası build.py:1967 ve :1982). Tercih edilen sıra: zp 62c240e canlı → metin. Metin önce hazır olursa bugünkü ad istisnasıyla da çıkabilir.

**Sonraki tur için (acil değil):** Totem Quest'te maç kayıtları ve oyuncu bildirimleri süresiz duruyor. Uyum önerisi: maç kaydı 30 gün, bildirim 90 gün. Karar ve temizlik işi Totem Quest masası + studio-ops; süreli gizlilik cümlesi ancak temizlik canlı olunca.

## Madde 8, DONDURULDU (23 Ara gece): yasal-metin 12d5161532d48db62bbf6990d52981fe3691f24d
Site denetçi PASS. Okunacak belge: `yasal-metin-eski-yeni.md` (7 sayfa, 51 satır). Yayın koşulları: (1) zp 62c240e canlı, (2) 21 Kasım elle alınmış yedekler silinmiş (studio-ops haber verecek), (3) sahip onayı. Yayın günü tarih + üst not günü değişir.
