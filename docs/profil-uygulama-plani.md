> **GEÇERSİZ (2026-12-07):** Tek kaynak ~/projects/studio-ops/docs/platform/zepleron-kayit-plani.md (d5a170b). Bu belge yalnız öneri notu olarak duruyor; RPC adları için studio-ops planı geçerlidir.

# Zepleron Kayıt/Profil — uygulama planı (2026-12-07, sahibe) · YALNIZ PLAN: kod/anahtar/hesap/OAuth işlemi yok
Dayanak: ana belge v1.2 (K1–K13), `zp-api-sozlesmesi.md` (RPC ayrıntısı), zp.js (origin/main), zp-guvenlik/discord-site dalları (Discord kodu hazır, yayında değil).

**Kayıt = hesap açmak değil, ad seçmek.** Oyuncu zaten anonim zp hesabıyla giriyor (cihaz kimliği korunur). `zepleron.com → PROFİLİM`: ad seç (unik, filtreli) → avatar seç (hazır set) → seviye/gelişim görünür. Sonra isteyen Google/Apple/Discord bağlar (kurtarma + web↔mobil aynı hesap). E-posta/parola yok. Web, iOS, Android aynı RPC'ler (REST); ROD de zp'yi kullanır.

## Aşama 1 — ad, avatar, seviye (hesapsız bağlama yok; hedef: onaydan +7 gün paralel / +12 gün seri)
| # | İş | Kim | Gün | Bağımlılık |
|---|---|---|---|---|
| 1 | Ad paketi: `names.js` (BTN'den taşınır: NFKC, TR küçük harf, UTS#39 iskelet, rezerve, TR+EN küfür, e-posta/telefon deseni), unik kayıt `zp_ad/<iskelet>`, `#kod`, 30 gün sınırı, 5 deneme/sa; `zp_name_check/set`; istemcinin `displayName` yazması kapanır | Site uygulayıcı + Codex (zp.js) | 3 | Platform: `studio-platform/server/social/names.js` ortak paketi |
| 2 | K2 hesap varlığı + K6 Google alanı temizliği + K9 kalıcı oran sayacı (kapalı başarısız) | Codex | 2 | stage'de hangi alanlar dolu: ölç |
| 3 | Hazır avatar seti (24, TR/EN gerekmez; asset-quality + assetqa) + `zp_avatar_set`; yükleme/dış URL kapanır; yüklenmiş avatarlar silinir (önce SAY) | Site uygulayıcı + görsel | 3 | Sahip onayı (silme); Art Panel brifi |
| 4 | Seviye/XP: `zp_stats_bump` sunucu XP'si (günlük tavan 300), `zp_profile_get` | Codex | 1,5 | — |
| 5 | `zp_game_token` (K1 RS256 ≥3072 + JWKS, aud=oyun, ≤5 dk, jti, yalnız `name`) + JWKS Caddy yolu + K7 ölçümü (kapatma Aşama 2) | Codex + Platform (Caddy/kasa) | 3 | **Anahtar üretimi sahibe önceden söylenir**; ROD ihtiyacı |
| 6 | `zp_export` (K13), `zp_delete_account` genişletme (ad serbest, avatar/XP silinir, bağlı oyun kaydı), `/hesap-sil/` metni | Codex + Güvenlik | 1,5 | — |
| 7 | **Profilim** sayfası (TR+EN): ad seç (canlı denetim), avatar, seviye/XP çubuğu, oyun başına özet, indir/sil, 16+ ve koşul onayı (ilk ad öncesi), "Hesabını koru" (bağlama Aşama 2) | Site uygulayıcı | 3 | 1,3,4 |
| 8 | Stage testi (pr-stage), güvenlik/AdSense denetimi, gizlilik metinleri, yayın | Denetçi + Güvenlik | 2 | Yayın = sahip onayı |
Mevcut serbest adlar: filtreyi geçmeyen "Oyuncu" görünür, ilk Profilim ziyaretinde "adını seç" istenir (kaç kayıt: önce say).

## Aşama 2 — senkron ve ağ (Aşama 1 + ~10 gün)
Google (var; Android/iOS istemci kimlikleri eklenir) + **Apple** + **Discord** (kod zp-guvenlik'te; bağlama/kurtarma, son kimlik kaldırılamaz); cihazlar arası aynı hesap (web+mobil); oyunlar arası görünürlük **varsayılan kapalı**; K3 oyun→zp imzalı çağrı, K4 `account.deleted` yayılımı, K7 `zp_submit_score` kapanışı (+K12 arşiv), arkadaşlık (K5/K9). Mobil: sistem tarayıcısı + `zepleron.com/giris/*` dönüş sayfası → uygulamaya derin bağlantı.

## Gizlilik / mağaza
- Site `/gizlilik/` + ROD v3: ad (herkese açık), zp kimliği, hazır avatar kimliği, oyun süresi/XP, bağlı sağlayıcı kimliği (yalnız sub), silme/indirme. Foto yok → Data safety'de "Photos" yok.
- Play Data safety: User IDs, Name, App activity; hesap oluşturma = **var** (silme URL `zepleron.com/hesap-sil/`); Other UGC (ad). IARC: "kullanıcılar etkileşir" büyük olasılıkla evet (ad listelerde görünür) [DOĞRULA]. Apple: uygulama içi silme (var), iOS'ta sosyal giriş sunulursa Apple ile giriş şart [DOĞRULA].

## Hesap/anahtar adımları (her biri ÖNCE sahibe `kokpit notify`; sır yalnız `bin/vault`, en dar yetki)
1. **RS256 anahtar çifti** (zp K1, ≥3072): sunucu dışında üret → vault `zp-jwt-priv`; özel anahtar yalnız zp sunucusuna 600 dosya; JWKS'e açık anahtar. (Aşama 1 #5)
2. **Google Cloud** (proje zepleron-web, OAuth istemci `181785900719-…`): "Yetkili JS kaynakları"na stage (bekleyen T96) + mobil için Android/iOS istemcileri. (Aşama 2; stage için şimdi)
3. **Discord Developer Portal**: uygulama "Zepleron" (DA1 sahiplik devri sürüyor), yönlendirme `/giris/discord/`, scope `identify`; secret vault `zp-discord-client-secret`.
4. **Apple Developer**: Services ID + Sign in with Apple anahtarı (.p8) + `zepleron.com` alan doğrulaması → vault. Apple Developer Program üyeliği gerekir (sahibe soru 3).
5. games-1: `zp` runtime.env + deploy (`server/games/deploy.sh zp`, önce stage). Her sunucu değişikliği sahibe önceden söylenir.

## Sahibe karar listesi (öneri + gerekçe)
1. **Ad biçimi:** "unik" isteğini *ad* iskeletle (Ayşe = ayşe = Ayse), `#kod` ayrıca (v1.2 K5) — öneri: Profilim'de `Ad` büyük, `#4821` soluk; oyunlarda/sıralamada yalnız `Ad`, arkadaş eklemede `Ad#kod`. Gerekçe: taklidi zorlaştırır, kod tek başına benzersizlik sayılmaz.
2. **Değiştirme sınırı:** ilk değişiklik ücretsiz, sonra 30 günde 1; eski ad 30 gün ayrılır. Gerekçe: taklit/kaçınma önler, SMS ile aynı. + **Mevcut yüklenmiş avatarların silinmesi** ve serbest adların yeniden seçtirilmesi (sayıyı önce raporlarım): onay?
3. **Apple:** Apple Developer Program üyeliğiniz var mı? Yoksa Apple Aşama 2'de ertelenir ve iOS çıkışına kadar Google+Discord yeter mi? (iOS'ta sosyal giriş varsa Apple zorunlu [DOĞRULA] → iOS yayınından önce.)
4. **Discord:** Aşama 2'de açık kalsın mı? Öneri: evet (kod hazır, topluluk kitlesi); bedel: Discord uygulama bakımı + gizlilik cümlesi.
5. **16+:** ad seçerken "16 yaşından büyüğüm" beyanı + koşullar; altı misafir kalır (adsız). ROD 13+ → 16+ geçişi 1.1'de. Tarih sahip kararı.
