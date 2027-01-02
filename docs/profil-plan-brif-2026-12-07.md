# Zepleron Kayıt/Profil — uygulama planı brifi (2026-12-07, SAHİP İSTEĞİ, ÖNCELİKLİ)

Sahip: "registration ve kullanıcı adı/avatar seçme hâlâ yok. Web+iOS+Android'e uygulanabilir BASİT kayıt. zepleron.com'da 'PROFİLİM' sekmesinde
kullanıcı adı seçilsin; adlar UNİK ve FİLTRELİ; aynı sayfada seviye/gelişim. Ad seçildikten sonra isteyen GOOGLE, APPLE ya da DISCORD ile senkronlasın;
web ve mobil senkron. Hesap/anahtar/ne lazımsa halledin."
Dayanak: ~/projects/studio-ops/docs/platform/zepleron-agi-standart.md v1.2 (K1-K13, sahip kararları §5), tek-hesap.md (T74),
~/projects/ride-or-die/docs/rod_account_net_plan.md, ~/projects/zepleron/docs/zepleron-agi-site.md ve -guvenlik.md, portal/server/zp.js + portal SDK.

## Çıktı 1 — ~/projects/zepleron/docs/profil-uygulama-plani.md (≤1 sayfa, sahibe gidecek)
- Aşama 1 (hesapsız bağlama yok; hedef gün): zp'de ad seçimi (3–16, unik, SMS §1.2 filtresi, rezerve adlar, değiştirme sınırı; ad#kod), hazır avatar seti (K8;
  yüklenmiş avatarlar silinir), K2 hesap varlığı kontrolü, K7 istemci skoru kapanışı ön ölçümü, zp_game_token (K1 RS256+JWKS, aud=oyun, ≤5 dk, jti, yalnız `name`),
  zepleron.com 'Profilim' (ad, avatar, seviye/XP, oyun başına özet, silme/indirme K13), anonim cihaz kimliği korunur, 16+ yaş beyanı (sosyal özellikler).
  Her iş: kim (Zepleron site uygulayıcı/Codex, Platform, ROD masası), süre (gün), bağımlılık.
- Aşama 2: Google (var) + Apple + Discord bağlama, kurtarma, cihazlar arası senkron (web+mobil aynı hesap), oyunlar arası görünürlük varsayılan kapalı, K4 silme yayılımı, K3 servis belirteci.
- Gizlilik (site /gizlilik/, ROD v3), Play Data safety (Kullanıcı kimlikleri, Ad, Other UGC, hesap oluşturma=var, silme URL), IARC (kullanıcı etkileşimi) adımları.
- Hesap/anahtar adımları listesi (RS256 anahtar çifti, Google/Apple/Discord OAuth istemcileri: hangi konsol, en dar kapsam, kasaya; her biri önce sahibe Kokpit notify).
- Sahibe karar listesi: 3–5 madde, öneri + gerekçe (ör. değiştirme sınırı, ad#kod görünürlüğü, Apple için ücretli geliştirici hesabı var mı, Discord gerekliliği, 16+ geçiş tarihi).

## Çıktı 2 — ~/projects/zepleron/docs/zp-api-sozlesmesi.md (ROD masası ve diğer oyunlar için)
RPC adları + girdi/çıktı JSON: zp_name_check, zp_name_set, zp_avatar_set (preset id), zp_profile_get, zp_game_token, zp_export, zp_delete_account (+ Aşama 2 bağlama);
hata kodları; ad filtresi sözleşmesi (normalleştirme, homoglif, rezerve, küfür listesi kaynağı, TR+EN); JWKS URL ve claim'ler (iss, aud, sub, name, iat, exp, jti, kid);
oran sınırları (K9). Mevcut zp.js ile fark (ne yeni, ne değişir).

YALNIZ PLAN/SÖZLEŞME: kod, anahtar, hesap, OAuth işlemi YOK. Bitince Orkestratör'e tek satır + yollar.
