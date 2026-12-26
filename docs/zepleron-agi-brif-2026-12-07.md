# Zepleron Ağı standardı — Zepleron masası girdisi (brif, 2026-12-07)

Sahip talimatı (7 Ara, ROD şefi üzerinden; sahip birkaç saat yok): kullanıcı adı, leaderboard, arkadaşlık, Zepleron hesabıyla senkron —
BÜTÜN oyunlarda tek standart. Ana belge studio-ops'ta: docs/platform/zepleron-agi-standart.md (Platform ve Operasyon yazar; dosyalarına dokunma).
SADECE TASARIM: kod, hesap, OAuth, token, sunucu değişikliği YOK.

Okunacaklar: ~/projects/studio-ops/docs/platform/tek-hesap.md (T74), crossplay.md; ~/projects/zepleron-website/portal/server/zp.js (origin/main:
zp_submit_score, zp_top, zp_delete_account, zp_stats_bump, entitlements; G1 kuralı: yalnız display_name gösterilir), portal SDK
(signInGoogle/signOut/account/setName), dal origin/c4-skor (C4 skor uçları, varsa), /storage/emulated/0/Download/zepleron-fazA/C4-C6-skor-api-taslak.md,
site gizlilik /gizlilik/ ve /hesap-sil/.

## Site şefi (Zepleron u web oyun sitesine dönüştü… şefi) — çıktı: ~/projects/zepleron/docs/zepleron-agi-site.md (≤1 sayfa)
1. Bugünkü durum envanteri (koddan, satır numarasıyla): zp'de kimlik (cihaz + Google), setName/display_name kuralları (uzunluk, filtre, benzersizlik var mı),
   leaderboard (lb_, C4 durumu), hesap silme, hangi web oyunu SDK'nın neyini kullanıyor.
2. zepleron.com hesap/profil sayfası önerisi: kullanıcı adı (görünen ad + #kod), arkadaş listesi/kodu, tüm oyunların sıralaması, bağlı oyunlar,
   hesap silme/veri indirme; anonim → Google bağlama akışı; ekran listesi ve hangi zp RPC'leri gerekir (yeni RPC adları öneri olarak).
3. Diğer oyunların (Nakama games-1: BTN/Quiver/D&D/BN; ROD: kendi Rust sunucusu) zp kimliğine bağlanması için önerilen sözleşme:
   zp imzalı belirteç (JWT, aud=<oyun>) — kim üretir, ömür, iptal.

## Güvenlik uzmanı (Zepleron güvenlik uzmanı) — çıktı: ~/projects/zepleron/docs/zepleron-agi-guvenlik.md (≤1 sayfa)
1. Kullanıcı adı kuralları: uzunluk, karakter kümesi (Türkçe harf, homoglif/Unicode karışıklığı), küfür/uygunsuz filtre (TR+EN; sunucu tarafı),
   rezerve adlar (admin, zepleron, BOT…), benzersizlik (görünen ad tekil mi, #kod), değiştirme sınırı, kişisel veri sızdırmayı önleme (e-posta/telefon adı), çocuk güvenliği.
2. Arkadaşlık: kod/QR, istek-kabul, engelleme, rapor, oran sınırı, sohbet YOK; numaralandırma/taciz saldırıları.
3. Leaderboard hile önleme (sunucu doğrulamalı skor; D&D replay örneği), oran sınırı.
4. Oyunlar arası belirteç (JWT aud=<oyun>): imza anahtarı yönetimi (kasa), ömür, iptal, replay.
5. Gizlilik/mağaza etkisi: Play Data safety (kullanıcı kimlikleri, ad, sosyal), IARC (kullanıcı etkileşimi), KVKK/GDPR silme, 13 yaş.

Bitince kısa rapor + dosya yolu Orkestratör'e. Sahibe soru gerekirse listeye yaz, sorma.
