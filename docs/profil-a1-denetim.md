# Profil A1 denetim brifi — zepleron-website origin/profil-a1 = 086a865 (1b cae643a + 1c)
Plan/sözleşme: ~/projects/studio-ops/docs/platform/zepleron-kayit-plani.md (d5a170b), standart zepleron-agi-standart.md v1.2 K1,K2,K5,K8,K9,K13.
İş emri: ~/projects/zepleron/docs/profil-asama1-is-emri.md. Kanıt: /storage/emulated/0/Download/profil-a1/. Ortak ad paketi kaynağı: ~/projects/studio-platform/server/social/names.js (ea0402c).
SALT OKUNUR. Testleri koş: portal/server testleri (test_profil.mjs 55/55 beyan) + names testi.

## Site denetçi — genel
1. Sözleşme: zp_name_check (yazmaz/ayırmaz, nedenler), zp_profile_set (socNameKey benzersizliği, sürüm koşullu yazma, 30 gün kuralı, ad#kod 8 kr, avatar yalnız S-F-C seti), zp_profile_get (seviye yalnız seconds, games.json sınırı, e-posta/Google adı/foto DÖNMEZ), zp_game_token (K2, ≤300 sn, iddialar, kid).
2. vendor/names.js studio-platform ea0402c ile birebir mi; build.sh sırası.
3. Kapanan yollar: istemci display_name/avatar_url yazımı (zpBeforeUpdateAccount), profile koleksiyonuna resim (zpBeforeWrite) — atlatma yolu var mı (başka RPC, storage write, account update).
4. Mevcut davranış regresyonu: zp_submit_score/zp_top/zp_delete_account/zp_stats_bump/entitlements/paddle değişmedi mi; SDK setName/setAvatar/profile geriye uyum; portal.js avatar kaydı.
5. K9 oran sınırı kalıcı ve kapalı başarısız mı; IP anahtarı nereden.
6. Profilim TR/EN: noindex, sitemap dışı, ≥48 dp, kontrast, durumlar, misafirde çalışma, nginx /profilim/ bloğu (CSP connect-src api.zepleron.com), uiq lint.
7. c4-skor çakışma notu doğru mu (yalnız raporla).

## Güvenlik uzmanı — dar odak (JWT ve kötüye kullanım)
1. zp_game_token elle kurulan RS256 imzası (nk.rsaSha256Hash + base64UrlEncode): başlık/yük kodlaması (base64url, padding yok), imza girdisi `b64(header).b64(payload)`, alg sabit, kid ortamdan; jwtGenerate'e geri düşüşte kid'siz belirteç — güvenli mi, yoksa hata mı vermeli.
2. Belirteçte yalnız izinli alanlar (name dışında kişisel veri yok); exp ≤300; jti rastgelelik kaynağı; aud doğrulaması (istemci aud'u serbest mi seçiyor — izinli oyun listesi var mı).
3. Ad: homoglif/Unicode normalleştirme, kisisel kontrolü (e-posta/telefon/rakam dizisi), yarış durumu (iki kullanıcı aynı anda), 30 gün rezervinin kötüye kullanımı (ad stoklama), oran sınırları.
4. zp_aud listesi (K4 için) kişisel veri sızıntısı yok mu.
Çıktı: kısa bulgu listesi (dosya:satır), son satır VERDICT.
