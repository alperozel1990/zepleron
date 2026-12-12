# Zepleron Ağı — Site şefi girişi (2026-12-07, yalnız tasarım; kod/sunucu/hesap değişikliği yok)
Kaynak: zepleron-website `origin/main` (zp.js, SDK), `origin/c4-skor`, studio-ops tek-hesap.md/crossplay.md, C4-C6 taslağı.

## 1. Bugünkü durum (koddan)
- **Kimlik:** cihaz hesabı (SDK `init` sdk:213; `authenticate/device`, kimlik 16–128 kr, IP başına 30 giriş/sa: zp.js:28) + Google
  (`signInGoogle` sdk:285; `link/google` ve `authenticate/google` yalnız `ZP_GOOGLE_CLIENT_IDS` aud eşleşirse: zp.js:58,83,89, IP/kullanıcı başına 10–20/sa).
  Google bağlı eski hesap başka cihazda → o hesaba geçiş, anonim kuyruk atılır. Oturum 2 sa, yenileme 30 gün.
- **Ad kuralı:** `setName` (sdk:311) → `PUT /v2/account` → `zpBeforeUpdateAccount` zp.js:243: yalnız ≤32 kr, kontrol karakteri atılır, 20 değişiklik/sa.
  **Filtre YOK, rezerve ad YOK, benzersizlik YOK** (display_name tekil değil), homoglif/Unicode normalizasyonu YOK. Avatar: `zp://profile` ya da https ≤512 (zp.js:243-255).
  G1: liste yalnız display_name gösterir, rastgele kullanıcı adı asla (zp.js:114).
- **Skor:** `main` zp.js: `zp_submit_score` (zp.js:95; `lb_<oyun>`, best, 30/dk, **istemci skoruna güvenir**) + `zp_top` (zp.js:107). `origin/c4-skor`:
  `zp_gunluk_basla / zp_skor_gonder / zp_skor_liste`, tahtalar `lbg_` (günlük 00:00 UTC), `lbh_` (haftalık), `lb_`; D&D replay doğrulayıcı (dd_engine.js) — **YAYINDA DEĞİL**.
  **Uyumsuzluk riski:** `origin/main` SDK'sı (sdk:255-265) C4 RPC adlarını çağırıyor ama main zp.js'te bunlar yok (grep 0) → c4-skor yayınlanmadan canlıda bu SDK yolları 404; sıra: önce zp.js, sonra SDK.
- **Silme:** `zp_delete_account` (zp.js:126): tüm `lb_*` kayıtları + studio_event + hesap (3/sa). Oyun sunucularındaki hesaplar silinmez (ayrı `*_delete_account`). `/hesap-sil/` sayfası zp'yi siler.
- **SDK kullanımı:** oyun paketleri (D&D, BTN, Quiver, BN, Aspava, Snowy…) `Zepleron.*` ÇAĞIRMIYOR (play/ içinde grep boş); kendi Nakama'larına konuşuyor. SDK'yı yalnız portal sayfaları (hesap paneli: account/linkGoogle/deleteAccount/token/track/ads) ve Prensesin Yolu (token) kullanıyor. Hiçbir oyun `submitScore/top` çağırmıyor.
- **Arkadaşlık:** zp'de yok. BTN'de oyun içi var (mp-sosyal).

## 2. zepleron.com hesap/profil önerisi (`/hesap/`, TR+EN, giriş yoksa Google düğmesi)
Ekranlar: (a) **Profil**: görünen ad (standart: benzersiz, 3–16), 8 karakterlik arkadaş kodu, avatar, "Ad ver" (yoksa hayvan adı, C4 §2); (b) **Arkadaşlar**: kendi kodum/QR, kod gir, bekleyen istekler, liste, engelle/rapor; (c) **Sıralamalarım**: oyun başına günlük/hafta/tüm zamanlar sıram; (d) **Bağlı oyunlar**: oyun listesi + bağlama durumu (BTN `#zp-link` var; Quiver/D&D/BN/ROD sonra) + "bağı kaldır"; (e) **Gizlilik**: veri indir (JSON), hesabı sil (zp + bağlı oyunlar); (f) **Anonim→Google**: üstte "Hesabın bu tarayıcıda; kalıcı yap" şeridi → `signInGoogle`, çakışmada "ilerlemeyi hangisi kalsın" seçimi (BTN `choose` kalıbı).
Yeni RPC önerileri (zp.js): `zp_profile_get/set {ad}` (filtre+rezerve+benzersizlik sunucuda) · `zp_friend_code`, `zp_friend_add {kod}`, `zp_friend_respond`, `zp_friend_list`, `zp_friend_block`, `zp_report` · `zp_ranks_me` · `zp_games_linked`, `zp_game_unlink {aud}` · `zp_export_data` · `zp_game_token {aud}` (§3) · `zp_name_set` (benzersiz iskelet). Mevcut `zp_skor_liste` tahtaları yeniden kullanılır.

## 3. Oyunlar ↔ zp kimliği: imzalı belirteç sözleşmesi (Platform kararı, ONAYLI 7 Ara — ana belgeye aynen)
1. Oyunlar arası belirteci **zp üretir**; asimetrik imza (EdDSA ya da ES256); oyunlar yalnız açık anahtarla doğrular (JWKS: `https://api.zepleron.com/.well-known/jwks.json`); ortak sır yok.
2. Talepler: `iss=api.zepleron.com`, `aud=<oyun kimliği>`, `sub=<zp kullanıcı kimliği>`, **ömür ≤5 dk (site uygulaması 60 sn kullanır)**, `jti` tek kullanım (oyun sunucusu tekrarı reddeder). E-posta/ad/foto İÇERMEZ.
3. Bugünkü MP6 deseni (oyun sunucusu, kullanıcının tüm zp oturum belirteciyle `GET /v2/account`) bununla değişir: aud'lu belirteç = en dar yetki. Geçiş: BTN önce `/v2/account` ile çıkar, sonra aud'lu belirteç (S/M).
4. Anahtar çifti yalnız studio-ops kasasında; döndürme: `kid` + iki anahtar aynı anda JWKS'te.
5. Anahtar üretimi/sunucu değişikliği ayrı iş; sahibe önceden söylenir, onayla yapılır.
Site tarafı: `Zepleron.gameToken(aud)` → RPC `zp_game_token {aud}` (yalnız Google bağlı hesap; aud beyaz liste; hız sınırlı); oyunun web sayfası belirteci istek başına ister.

## 4. Ana belgeyle (v1 taslak 3bf4f4d) çelişki / eksik / aykırı
1. **§1 "Oyun↔Zepleron ID bağı" ve §3 ROD ("`GET /v2/account` Bearer, 60 sn önbellek")** karar 3 ile çelişir → aud'lu belirteç + JWKS yerel doğrulama; ROD (Rust) için de aynı.
2. **§1 Sıralama "oyun sunucusu → zp RPC, `http_key`"** (ve ROD `zp_submit_result`): `http_key` ortak sırdır (karar 1 "ortak sır yok"; üstelik tüm RPC'leri açar). Ters yön için de asimetrik kimlik gerek: oyun başına Ed25519 anahtarı, zp oyunun açık anahtarını tutar, oyun kısa ömürlü imzalı servis belirteci yollar.
3. **Uygulama riski (karar değişmez: EdDSA ya da ES256, ortak sır yok):** Nakama JS çalışma zamanında `nk.jwtGenerate` yalnız HS256/RS256 destekliyor görünüyor [DOĞRULA, Nakama sürümü] → imza Go eklentisi ya da harici imzacı (anahtar yalnız kasada) ile yapılır; bu iş tahminine (S/M → M) girer.
4. **Silinen hesap:** silinen hesabın eski zp oturum belirteci zp RPC'lerinde hâlâ 200 alıyor (T94, stage). `zp_game_token` bu eski belirteçle çağrılıp silinmiş kullanıcı için YENİ aud'lu belirteç üretebilir → RPC içinde `nk.accountGetId` ile hesap var mı kontrolü ZORUNLU (ana belgeye "doğrulama kuralı" olarak).
5. **Silme yayılımı (karar 4):** zp, oyun hesabı bağlarını bilmiyor (eşleme oyun sunucusunda: `btn_zp/<zpUid>`). Öneri: zp silerken imzalı "hesap silindi" olayını (aynı JWKS, `purpose=delete`, `sub`) bağlı olabilecek TÜM oyunlara yollasın; oyun kendi eşlemesine bakıp siler. Aksi halde zp'de bağlı-oyun kaydı gerekir (daha fazla veri).
6. **Kullanıcı adı:** standart (3–16, benzersiz, ad = kullanıcı adı) ile bugünkü zp (≤32, filtre yok, benzersiz değil, zp.js:243) ayrışıyor; benim ilk taslağımdaki "ad#kod" standartla çelişir → **standardı esas al**: ad benzersiz, `#kod` yok; 8 karakterlik arkadaş kodu ayrı. Nakama `username` rastgele kalıyor, benzersizlik zp'de ayrı sistem kaydıyla (iskelet anahtarı) zorlanmalı.
7. **Arkadaşlık "Nakama yerleşik":** Nakama ekleme kullanıcı adıyla yapar, zp'de username rastgele (G1) → "tam ad araması" yerleşik API ile olmaz; ekleme kod/RPC üzerinden `userId` ile, istemci doğrudan `/v2/friend`'e yazmasın (before-hook: hız sınırı, engel, ad araması). Standart bunu belirtmiyor.
8. **"E-posta/ad/foto saklanmaz" (§1 Zepleron ID):** Nakama Google ile oluştururken e-posta/avatar/ad alanlarını hesaba yazabilir, SDK de Google fotoğraf URL'sini kabul ediyor (zp.js:243) [DOĞRULA stage'de Google bağlı hesapla] → ya "saklama" cümlesi düzeltilir ya da bağlama sonrası alanlar temizlenir; gizlilik/Data safety metni buna göre.
9. **Sıralama adları:** standart `<g>_weekly/_rating/_alltime`, zp C4 dalı `lbg_/lbh_/lb_` + istemci skoru yoluyla (`zp_submit_score`, zp.js:95 bugün istemciye güveniyor) → SMS "istemci asla yazmaz" ile çelişir: eski `zp_submit_score` kapatılsın; C4'te yalnız sunucunun doğruladığı skor (D&D replay) kabul; adlandırma tek tabloda birleşsin.
10. **JWKS ve tek kullanım:** JWKS yolu Nakama'da yok → Caddy statik/proxy (studio-ops işi, önbellek başlığı; oyun 10 dk önbellek, bilinmeyen `kid`te bir kez yenile). BTN peek+confirm iki çağrı → her çağrıya yeni belirteç (hız sınırı ≥10/dk). `jti` kaydı ömür+saat sapması kadar tutulur.
11. İç tutarsızlık: §1 ROD "cihaz anahtarı" vs §3 ROD "zp misafiri"; §4 site "token yalnız tarayıcıda" → oturum belirteci zepleron.com dışına çıkmaz, oyunlara yalnız aud'lu belirteç gider (karar 3 ile birleştir).

## Sahibe soru listesi
1. Rezerve/küfür sözlüğü onayı (güvenlik uzmanı ile). 2. Hesap silince bağlı oyun hesapları da silinsin mi (öneri: evet, uyarıyla). 3. Arkadaşlık yalnız Google'lı hesaplara mı (öneri: evet). 4. Yayın sırası: c4-skor → SDK; hepsi sahip onayı + games-1 deploy.
