# profil-a1 × canlı zp soyu birleşimi — iş emri (2026-12-08, studio-ops 1f stage sonucu)

Stage: profil-a1 c92003e zp-stage'de TÜM şartları geçti (JWKS imza, gerçek IP, normalize, PEM, accountUpdateId, 403 kapanışlar).
CANLI ENGELİ: canlı zp = 36d2a8a (dal origin/zp-avatar; main'de DEĞİL; main'den 28 commit ileride, c4-skor dahil; main de ondan 50 ileride).
36d2a8a'da profil-a1'de OLMAYAN 8 RPC: zp_gunluk_basla, zp_lb_records, zp_pyolu_supur, zp_rozetler, zp_skor_gonder, zp_skor_liste, zp_submit_match_result, zp_xp_birlestir.

## Yapılacak
1. origin/profil-a1'in ucundan (vendor eşitleme commit'i dahil) yeni dal `profil-a1-zp`; `git merge origin/zp-avatar` (rebase YOK, geçmiş korunur).
2. Çakışmaları çöz (zp.js, zepleron-sdk.js, build.sh, test dosyaları). Anlamsal dikkat:
   - ZPG-1 #8 (36d2a8a) avatarları sahibe-okunur yaptı, yerel storage okuma/listeyi kısıtladı (ZP_AVATAR_ACIK). profil-a1 (K8) yüklemeyi tamamen kapatıp hazır set id'sine geçti.
     İkisini birleştir: hazır set id'si profil kaydında; yükleme kapalı; başka oyuncunun profil nesnesini okuma/listeleme kısıtı KORUNUR. Çelişki varsa dur, bana yaz.
   - zpInitModule: 8 RPC + profil-a1 RPC'lerinin HEPSİ kayıtlı olmalı (canlıdaki RPC listesi ⊆ birleşik liste; yazılı karşılaştırma ekle).
   - zpBeforeWrite/zpBeforeUpdateAccount/zpDeleteAccount: iki tarafın kuralları birlikte.
   - D&D replay (dd_engine.js, verify_dicedecks.js) ve pyolu kodu build.sh sırasıyla birlikte; vendor/names.js = studio-platform 3a6112f.
3. Studio-ops kabul etti (öneri b): zp_bakim + cron + http_key YERİNE zpLimitKalici'de önceki pencere nesnesini fırsatçı sil; zp_bakim'i kaldır.
4. Testlerin HEPSİ: test_profil, test_avatar, test_verify_dicedecks, pyolu testleri, names testi. Çıktıyı rapora koy.
5. Commit + push `profil-a1-zp`; main'e alma. Rapor: hash, çakışma listesi ve nasıl çözüldü, RPC listesi karşılaştırması (canlı 36d2a8a ⊆ birleşik), test çıktısı.
