> **GEÇERSİZ (2026-12-07):** Tek kaynak ~/projects/studio-ops/docs/platform/zepleron-kayit-plani.md (d5a170b). Bu belge yalnız öneri notu olarak duruyor; RPC adları için studio-ops planı geçerlidir.

# zp API sözleşmesi — Profil paketi (taslak v1, 2026-12-07) · YALNIZ SÖZLEŞME, kod yok
Kim kullanır: zepleron.com Profilim, iOS/Android istemcileri, ROD ve diğer oyun masaları. Taşıma: Nakama RPC `POST https://api.zepleron.com/v2/rpc/<ad>` (Bearer zp oturumu, gövde = JSON **metni**; yanıt `{payload: "<JSON metni>"}`; SDK `Zepleron.rpc(ad, obj)` açar). Dayanak: ana belge v1.2 K1–K13.

## Ortak kurallar
- Her RPC: oturum yoksa `16`; **K2:** imza/işlem öncesi `nk.accountGetId(ctx.userId)` yoksa `401`'e eşleşen `16` (`hesap_yok`). Zaman damgaları ISO-8601 UTC.
- Hata: Nakama hata gövdesi `{message: "<anahtar>", code: <gRPC>}`. Anahtarlar: `rate`(8) · `kapali`(14, sayaç/yapılandırma yok → **kapalı başarısız**, K9) · `bad_request`(3) · `hesap_yok`(16) · `onay_gerekli`(9) · `ad_alinmis`(6) · `ad_gecersiz`(3, `neden` ek alanı) · `degisiklik_bekle`(9, `sonraki`) · `avatar_yok`(5) · `aud_yok`(7) · `forbidden`(7).
- Oran sınırı (K9: kalıcı sayaç storage'da `rl/<anahtar>/<pencere>`, kullanıcı **ve** IP; Caddy'de ayrıca IP sınırı): `zp_name_check` 30/dk (kullanıcı) + 60/dk (IP); `zp_name_set` 5/sa; `zp_avatar_set` 20/sa; `zp_profile_get` 60/dk; `zp_game_token` 20/dk + 300/sa; `zp_export` 3/gün; `zp_delete_account` 3/sa (var). Yeni hesap (<24 sa) yarım sınır.

## RPC'ler (Aşama 1)
**`zp_name_check {ad}`** → `{ok:true, ad:"Ayşe_42", musait:true}` | `{ok:false, neden:"kisa|uzun|karakter|rezerve|uygunsuz|kisisel|alinmis|ayni", oneri:["Ayşe_43", …]}`. Yazmaz, ad ayırmaz. `uygunsuz` hangi kelimenin eşleştiğini söylemez. `ayni`: zaten senin adın.
**`zp_name_set {ad, onay?:{yas16:true, kosullar:"v1"}}`** → `{ad, kod:"4821", gorunen:"Ayşe_42#4821", degisiklik:{kalan:0, sonraki:"2027-01-06T…Z"}}`. İlk ad atamada `onay` zorunlu (yoksa `onay_gerekli`); `onay` hesapta damgalanır (`profil/onay`, sunucu yazar). Ad iskeleti atomik rezerve edilir (`zp_ad/<iskelet>`, `version:'*'`; çakışma → `ad_alinmis`); `display_name` = `gorunen` **yalnız sunucu yazar**; `#kod` hesap başına bir kez 4 hane (CSPRNG), ad değişince aynı kalır. Eski ad 30 gün başkasına verilmez (`zp_ad_eski/<iskelet>`). İlk değişiklik ücretsiz, sonra 30 günde 1 (`degisiklik_bekle`). 5 deneme/sa.
**`zp_avatar_set {id}`** → `{avatar:"zp://preset/p07"}`. `id` sunucudaki izinli listeden (`^p[0-9]{2}$`, başlangıçta p01–p24); aksi `avatar_yok`. Görseller statik `/assets/avatars/<id>.webp` (128 px). İstemci `avatar_url` yazamaz, `profile/avatar` yükleme **kapanır** (before-hook reddeder).
**`zp_profile_get {}`** → (Aşama 1: yalnız kendi profilin)
```json
{"uid":"…","ad":"Ayşe_42","kod":"4821","gorunen":"Ayşe_42#4821","avatar":"zp://preset/p07","yas_onay":true,
 "ad_hakki":{"kalan":0,"sonraki":"…"},"olusturma":"…",
 "bagli":{"google":false,"apple":false,"discord":false},
 "seviye":{"n":7,"xp":1240,"bu_seviyede":240,"sonraki_icin":400,"tavan_gun":300},
 "toplam":{"oynama":58,"sure_sn":14400},
 "oyunlar":[{"oyun":"dicedecks","oynama":31,"sure_sn":7200,"son":"…"}],
 "gorunurluk":{"oyunlar_acik":false}}
```
Ad atanmamışsa `ad:null`. Seviye: toplam XP'den hesaplanır: `xp_n = 50·n·(n−1)` (2→100, 3→300, 10→4500; tavan 100). XP kuralı (`zp_stats_bump` içinde, sunucu): `play_start` +5 (günde ilk 10), ölçülen dakika +1 (günde en çok 120), günün ilk oyunu +20; **günlük tavan 300**; `stats/xp` ve `stats/gun` sunucu yazar. Not: `play_start/end` istemci tetikli → XP **yalnız gösterim**, ödül/sıralama ona bağlanmaz; Aşama 2'de oyun sunucusu imzalı olayı (K3) XP'nin asıl kaynağı.
**`zp_game_token {aud}`** → `{token:"<JWS>", exp:1733600000, kid:"zp-2026-12"}`. Yalnız kayıtlı `aud` (beyaz liste: `btn, quiver, dicedecks, burnnotice, rideordie`…, sunucuda sabit), `zp_name_set` yapmış hesap (adsız hesaba verilmez; oyun misafir adı kullanır). Hesap-varlığı kontrolü (K2) **imzadan önce**. Sunucu `aud`'u hesabın "bağlı oyunlar" kaydına ekler (K4; yalnız oyun kimliği).
- JWS başlık: `{alg:"RS256", typ:"JWT", kid}` · yük: `iss:"api.zepleron.com"`, `aud:"<oyun>"`, `sub:"<zp userId>"`, `name:"Ayşe_42#4821"` (K1'in tek istisnası; yoksa alan yok), `iat`, `exp` (**varsayılan 60 sn, en çok 300**), `jti` (UUID). Yok: e-posta, Google adı, foto, yaş. **Öneri (K1'e ek, kişisel değil):** `bagli:true|false` (hesap Google/Apple/Discord'a bağlı mı) — oyunlar anonim hesabın değerini ayırt edebilsin.
- Oyun sunucusu: `alg` sabit RS256; `iss/aud/exp/nbf` (±30 sn); `jti` ömür boyunca önbellek (ROD: lobide bir kez tüketilir, K10); JWKS ≤1 sa önbellek, bilinmeyen `kid`'de dakikada en çok 1 yenileme.
- **JWKS:** `GET https://api.zepleron.com/.well-known/jwks.json` → `{"keys":[{"kty":"RSA","use":"sig","alg":"RS256","kid":"zp-2026-12","n":"…","e":"AQAB"}]}`; Caddy statik/proxy, `Cache-Control: public, max-age=3600`, aynı anda ≤2 anahtar (K1 döndürme). Özel anahtar yalnız kasa + zp sunucusu.
**`zp_export {}`** (K13) → `{surum:1, tarih, profil:{ad,kod,avatar,seviye,olusturma,yas_onay_tarihi}, oyunlar:[…zp_profile_get.oyunlar], bagli_saglayicilar:{google:bool,…} (yalnız bool, e-posta zaten saklanmaz), bagli_oyunlar:["btn"], siralama:[{oyun,donem,skor,sira}], kayitlar:["dicedecks"] (save anahtarları, içerik değil), arkadaslar:[] (Aşama 2)}`. Oyun verisi için her oyunun kendi dışa aktarımı bağlantısı: `oyun_verisi:{btn:"https://zepleron.com/buynumbers/privacy#delete"…}` [bağlantı biçimi oyun masalarıyla netleşir].
**`zp_delete_account {onay:true}`** → `{silindi:true, bildirilen_oyunlar:["btn"], bekleyen:[]}`. Mevcut davranışa ek: `zp_ad/<iskelet>` serbest kalır (eski ad kaydı 30 gün ayrılı, kişisel veri taşımaz), `stats`, `profil`, XP, rezervler silinir; K4: bağlı her `aud`'a imzalı `account.deleted` (Aşama 2; Aşama 1'de liste `bekleyen`de döner, oyunlar `zp_deleted_since` ile çeker). Eski SDK `onay` yollamıyor → iki sürüm uyum: onaysız çağrı kabul + günlük, SDK yayılınca zorunlu.

## Ad filtresi sözleşmesi (tek uygulayıcı: zp sunucusu; paket `studio-platform/server/social/names.js`, her oyun aynısını kullanır)
1. **Girdi:** `trim`; NFKC; en çok 16 **karakter** (kod noktası, "gorunen" ≤ 21); boşluk yok (yalnız `_`). İzinli: Latin harf + `çğıöşüÇĞİÖŞÜ` + rakam + `_`. Karışık yazı sistemi (Kiril/Yunan), ZWJ/ZWNJ, RTL kontrol, emoji, kontrol karakteri → `karakter`. Harf içermeyen ad (yalnız rakam/_) → `karakter`. 3'ten kısa `kisa`, 16'dan uzun `uzun`.
2. **Karşılaştırma biçimi:** Türkçe küçük harf (`İ→i`, `I→ı`) → UTS #39 iskeleti (homoglif birleştirme) → Türkçe aksan katlama (`çğıöşü→cgiosu`) → `0→o, 1→l, 3→e, 4→a, 5→s, 7→t, @→a, $→s` → `_` ve tekrarlar (≥3 aynı harf → 2) sadeleştirme. **Benzersizlik ve rezerve/küfür kontrolü bu iskelet üzerinde.**
3. **Rezerve:** `zp, zepleron, admin, mod, moderator, support, destek, system, sistem, silinmis, deleted, null, anonim, misafir, guest`, oyun kimlikleri (`btn, quiver, rideordie, dicedecks, burnnotice…`), `bot`/`cpu` öneki (SMS), `ben/sen` gibi kısa genel kelimeler değil; liste sürümlü (`names.js` `RESERVED_V`), eklenince mevcut adlara geriye dönük uygulanmaz (yalnız yeni).
4. **Uygunsuz:** TR+EN **ağır** liste (hakaret, cinsel, nefret, şiddet, uyuşturucu; iskelet içinde alt dize, ≥4 harfli girdilerde; kısa girdilerde tam eşleşme — "Scunthorpe" için izin listesi) ve **hafif** liste (tam eşleşme). İkisi de **reddeder**; hangi kelimenin eşleştiği söylenmez. Liste kaynağı: `names.js` içindeki sürümlü sözlük (BTN'den taşınan), güncelleme = paket sürümü; zp ve oyunlar aynı sürümü çalıştırır, sürüm numarası `zp_name_check` yanıtında `v` olarak.
5. **Kişisel veri:** `@`+alan adı deseni, ≥7 rakam, telefon deseni, URL/alan adı → `kisisel`. Gerçek ad önerilmez, Google adı kullanılmaz (K6).
6. **Atomiklik:** `zp_ad/<iskelet>` oluşturma `version:'*'` ile; yarışta kaybeden `ad_alinmis`. Ad değişince eski kayıt silinip `zp_ad_eski` (30 gün) yazılır.

## Aşama 2 RPC'leri (adlar şimdiden sabit)
`zp_discord_basla {donus, mod?}` / `zp_discord_bitir {code, state, mod?}` (zp-guvenlik dalında yazılı: PKCE, bilet, yalnız Discord kimliği saklanır) · Google: Nakama `link/google` + `authenticate/google?create=false` (var; aud denetimi: Android/iOS istemci kimlikleri eklenir) · Apple: `link/apple`, `authenticate/apple` + aud denetim kancası (`ZP_APPLE_CLIENT_IDS`) · `zp_unlink {saglayici:"google|apple|discord"}` (son kimlik kaldırılamaz; anonim cihaz kimliği her zaman kalır; 30 gün bekleme yok) · `zp_game_unlink {aud}` + `zp_deleted_since {since}` + imzalı `account.deleted` (K4) · `zp_gorunurluk_set {oyunlar_acik}` (varsayılan **false**) · arkadaşlık `zp_friend_*` / rapor (güvenlik belgesi §2, K5/K9).
Hata anahtarları (ek): `baska_hesap`(6, bağ başka hesapta), `son_kimlik`(9), `yapilandirma_yok`(12, sağlayıcı kapalı).

## Mevcut zp.js ile fark
| Konu | Bugün (origin/main) | Yeni |
|---|---|---|
| Ad | `PUT /v2/account` serbest ≤32 kr (zp.js:243) | istemci `displayName` yazamaz; `zp_name_set` (filtre, unik, ad#kod, sınırlar) |
| Avatar | data-URL yükleme `profile/avatar` herkese açık + serbest https (zp.js:41-46, 250) | yalnız `zp://preset/<id>`; yükleme/dış URL kapanır, mevcutlar silinir (sahip onayı) |
| Oran sınırı | süreç içi önbellek; yoksa yok (zp.js:13-20) | kalıcı sayaç, kapalı başarısız (K9) |
| Hesap varlığı | yok (silinmiş oturum RPC'de 200, T94) | K2 her RPC'de |
| Profil/XP/seviye | `zp_stats_bump` yalnız plays/seconds | + `stats/xp`, `zp_profile_get` |
| Oyun belirteci | yok (BTN `/v2/account` ile) | `zp_game_token` + JWKS (K1) |
| Dışa aktarma | yok | `zp_export` (K13) |
| Silme | `lb_*` + olaylar + hesap | + ad serbest/30 gün rezerv, avatar/XP, K4 listesi, `onay` |
| `zp_submit_score` | istemci skoru yazar (zp.js:95) | Aşama 1: ölçüm; Aşama 2: kapanır (K7/K12) |
| SDK | `setName`, `setAvatar(dataUrl)`, `profile()` | `setName`→`zp_name_set`; `setAvatar(id)`; `profile()`→`zp_profile_get`; `gameToken(aud)`; eski imzalar bir sürüm uyum |
Uyum: yeni RPC'ler ekleme niteliğinde; yalnız `UpdateAccount`/`profile` yazma kancaları ve silme sıkılaşır → oyun/portal istemcileri SDK güncellemesi gerektirir (sürüm kapısı, K7 ölçümüyle birlikte).
