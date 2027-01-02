# zp-stage: alfred planner denemesi (2 Ocak 2027) — TALEP, başlamadı
- İstek: ortak tarayıcıda Google hesabına yanlış kişinin bağlanması düzeltmesi, zp-stage'de birkaç saat. Sahip izni 2 Oca ~11:42 (planner aktardı): deneme + test hesabı; canlı yayın HARİÇ.
- Yer değiştiren paket: 62c240e (bundle index.20261223T193706Z.js, sha256 2e1a20dad513…), canlı izni sahipte bekliyor. Kesin aday 8c92f55 de stage sırasında.
- **KURAL: zp-stage yeniden 2e1a20dad513… gösterene kadar kimse `deploy.sh zp promote` çalıştırmaz.** Canlı, denemedeki paketi alır.
- Stage'e kim ne koyar: karar Koordinasyon'da, kurulum Platform'da (zepleron-kayit-plani.md, 29 Ara).

## KİLİT (Koordinasyon kararı, T343)
- 2 Oca 2027 13:30'dan Koordinasyon "zp-stage serbest" yazana kadar bu masadan ve uzmanlarından zp için HİÇBİR `deploy.sh` komutu (stage kurulumu, promote, rollback) çalıştırılmaz. Yalnız Platform ve Operasyon, PC alfred planner'ının iş emriyle çalıştırır.
- Bu sürede uzmanlara zp işi verilmez. Canlıda acil düzeltme gerekirse kurma, Koordinasyon'a yaz.
- GÜNCELLEME (T344, 12:10): kısıt 13:30 beklenmeden ŞİMDİ başladı; "zp-stage serbest" yazılana kadar sürer.

## KİLİT KALKTI (T345, 02.01.2027 15:29)
- Koordinasyon: "zp-stage serbest". Deneme bitti, 62c240e (2e1a20dad513…) geri geldi, canlı değişmedi (Koordinasyon sunucudan denetledi).
- zp-stage'de `rollback` ÇALIŞTIRMA: bir önceki kayıt artık deneme paketi.
- 62c240e'nin canlıya alınması Alper'in ayrı onayını bekler.
