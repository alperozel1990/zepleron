# Zepleron Ağı: güvenlik girdisi (Zepleron güvenlik uzmanı, 2026-12-07)

Taban: ana belge `studio-ops/docs/platform/zepleron-agi-standart.md` v1.1 (§6 K1–K7, 86e4fd9), SMS v0.4, `zepleron-agi-site.md`,
`zp.js` (origin/main). YALNIZ TASARIM: kod, hesap ve anahtar işi yok.

## 1. Kullanıcı adı (SMS §1.2 kuralları geçerli; burada yalnız güvenlik eklemeleri var)
- **Tek uygulayıcı:** Kurallar yalnız zp sunucusunda çalışır (`zp_profile_set`). `before UpdateAccount` kancası istemcinin `displayName` yazmasını tamamen reddeder.
  Bugün kanca yalnız ≤32 karakter ve kontrol karakteri denetliyor (`zp.js:243-249`); filtre yok, benzersizlik yok.
- **Karakterler:** NFKC → Türkçe küçük harf → UTS #39 iskeleti (SMS §1.2). İzinli küme: Latin harfleri + `çğıöşüÇĞİÖŞÜ` + rakam + `_`.
  - Karışık yazı sistemi (Latin + Kiril/Yunan), sıfır genişlikli karakterler (ZWJ/ZWNJ), RTL denetim karakterleri ve emoji reddedilir.
  - Benzersizlik iskelet üzerinden kontrol edilir; `#kod` benzersizliğin yerini tutmaz, taklidi yalnız zorlaştırır.
- **Ayrılmış adlar:** SMS listesine eklenecekler: `zp`, `zepleron`, oyun adları (`btn`, `quiver`, `rideordie`…), `bot`/`cpu` önekleri, `silinmis`/`deleted`.
- **Kişisel veri sızıntısı:** E-posta deseni (`@` + alan adı), 7+ rakam ve telefon deseni reddedilir. Bu nedenle gerçek ad otomatik önerilmez; Google adı hiç kullanılmaz (K6).
- **Çocuk güvenliği:** Bu konuda tek gerçek boşluk avatar.
  - Bugün zp herkese açık, **moderasyonsuz kullanıcı resmi** kabul ediyor (`profile/avatar`, ≤32 KB, `permissionRead=2`, `zp.js:41-46`). Ayrıca herhangi bir `https` adresine `avatar_url` izni var (`zp.js:250-252`).
  - Öneri: yalnız **hazır avatar seti** (`zp://preset/<id>`). Yüklenen resim ve dış adres kapanır, mevcut kayıtlar silinir.
  - Gerekçe: moderasyon kuyruğu ve CSAM riski ortadan kalkar; Data safety'de "Photos" beyanı gerekmez.
- **Değişiklik sınırı:** SMS'teki "30 günde 1" kuralı geçerli. Ek olarak hesap başına saatte en çok 5 ad denemesi uygulanır; bu, filtreye kaba kuvvetle ad aramayı keser.

## 2. Arkadaşlık: kötüye kullanım ve oran sınırları
- **Ekleme yolları:** `zp_friend_add` yalnız userId ile çalışır; ad#kod çözümü sunucuda yapılır (K5).
  - Çözümleme kişi başına 20/saat ve 100/gün ile sınırlı. Başarısız denemeler ayrıca sayılır; 10 başarısız denemeden sonra 1 saat kilit uygulanır, bu numaralandırmayı keser.
  - `#kod` en az 4 haneli olmalı. Kısmi ad araması yok.
- **İstekler:**
  - Bekleyen giden istek sınırı 50, günlük istek sınırı 30.
  - Reddedilen isteği aynı kişiye 30 gün yeniden göndermek yasak.
  - Engel iki yönlü ve sessizdir: engellenen kişi engellendiğini anlamaz.
  - Profil ve arkadaş listesi yalnız arkadaşlara açıktır. "Son rakipler" listesi yalnız sahibine görünür.
- **Rapor:**
  - Kişi başına 10/gün sınırı; aynı hedef için tek açık rapor.
  - Kuyruk ve sayaç zp'de tutulur, ad raporu tüm oyunlarda geçerli olur (§1 karar 6).
  - Yeni hesaplar (<24 saat) rapor ve istek göndermede yarım sınırla çalışır.
- **Oran sınırı altyapısı:** Bugünkü `zpLimit` her süreçte ayrı tutulan, düğüme yerel bir önbellek. Önbellek yoksa sınır hiç uygulanmıyor (`zp.js:13-20`).
  - Tek Nakama örneği için yeterli. Sosyal uçlar için ise hem kalıcı (storage tabanlı) hem kullanıcı + IP anahtarlı bir sayaç gerekir.
  - Sayaç çalışmazsa sosyal uçlar kapalı başarısız olmalı (fail closed).
  - Önde Caddy'de IP başına `/v2/rpc/zp_friend_*` sınırı da kurulmalı.

## 3. Hile önleme (sıralama)
- **Yazma yetkisi:** İstemci hiçbir zaman sıralamaya yazmaz; `zp_submit_score` kapanır (K7). Sıralamaya yalnız oyunun sunucusu, K3 imzalı sonuçla yazar.
  Kapatma tarihi telemetriyle ölçülmeli; o tarihe kadar mevcut `lb_<g>` kayıtları "doğrulanmamış" işaretlenir ya da sıfırlanır.
- **Doğrulama:**
  - Sıra tabanlı oyunlar D&D modeliyle: tohum + hamle kaydı sunucuda yeniden oynatılır (STANDARD §6).
  - Gerçek zamanlı oyunlarda (ROD) yetkili sunucunun sonucu esastır. Ek kontroller: botlar ve misafirler yazmaz, aynı çift günde en çok 3 puanlı maç (SMS §2), olağandışı galibiyet oranı incelemeye düşer.
- **zp aynası:** `lb_<g>` her oyun için yalnız kendi `iss` değerinden kabul edilir. Tek bir oyunun anahtarı başka oyunun panosuna yazamaz (K3).
- **İstek kimliği:** Her sonuç `jti` + maç kimliği ile gelir, idempotent işlenir; aynı maç iki kez sayılmaz.

## 4. Anahtar yönetimi (K1/K3: RS256 ≥3072 + JWKS)
- **Saklama:**
  - zp imza anahtarı (K1) ve her oyunun servis anahtarı (K3) ayrı çiftler halinde, yalnız studio-ops kasasında (`bin/vault`) durur.
  - Sunucuya yalnız o sunucunun özel anahtarı, `600` izinle ve dosya olarak gider. Ortam değişkeni, git ve günlük yasak.
  - Açık anahtarlar zp JWKS'inde (K1) ya da zp'nin oyun kaydında (K3) bulunur.
- **Döndürme:**
  - `kid` zorunlu. JWKS'te aynı anda en çok iki anahtar olur (yeni + eski).
  - Yeni anahtarla imzalamaya geçildikten 10 dakika sonra eski anahtar JWKS'ten çıkar; belirteç ömrü 5 dakika olduğu için bu süre yeterli.
  - Planlı döndürme yılda bir; sızıntıda hemen.
  - Oyun sunucuları JWKS'i en fazla 1 saat önbellekler. Bilinmeyen `kid` görünce bir kez yeniden çeker; bu çekiş dakikada en fazla 1 kez yapılabilir.
- **Doğrulama kuralları:**
  - `alg` sabit RS256 olmalı (`none`/HS* reddedilir); `iss`, `aud`, `exp`, `nbf` kontrol edilir, saat kayması en çok ±30 sn.
  - `jti` önbelleği en az `exp` süresince tutulur. ROD otomatik ölçeklendiği için örnek başına ayrı önbellek tekrar saldırısını önlemez. Bu yüzden belirteç lobide (rod-lobby, tek nokta) bir kez tüketilir; maç sunucusu yalnız lobinin verdiği koltuk biletini kabul eder.
- **Hata davranışı:** JWKS'e ulaşılamaz ya da imza geçersizse oyuncu misafir oynar (§3). Ad ve sıralama yazımı yoktur. Belirteç doğrulanmadan hiçbir şekilde kabul edilmez.
- **Paddle istisnası:** `zp_paddle_webhook` hâlâ `http_key` kullanıyor ve anahtar URL'de geçiyor (`zp.js:139`). K3 yalnız oyun sunucularını kapsamalı. Paddle tarafı:
  - Paddle imza doğrulaması zorunlu.
  - `http_key` döndürülür ve Caddy erişim günlüklerinde sorgu dizesi maskelenir.

## 5. Gizlilik ve mağaza etkisi
- **Data safety, her bağlı oyun için:** User IDs (zp kimliği), Name (saklanan), App interactions (arkadaş, engel, sıralama), Other UGC (ad, rapor).
  - Avatar yüklemesi kalırsa **Photos** da beyan edilmeli. Ana belge §1'de bu yok.
  - Google bağı yalnız kimlik olarak beyan edilir; e-posta K6 kanıtlanınca beyan dışı kalır.
- **IARC:** "Kullanıcılar etkileşir: evet", "engelle/şikâyet: evet". Serbest sohbet ve resim paylaşımı yok; ikisi eklenirse IARC anketi yeniden doldurulur.
- **KVKK/GDPR:**
  - Ağ düzeyindeki tek ad ve ağ arkadaşlığı, oyunlar arası kişiler arası ilişki verisi demek. Gizlilik metni bunu ve "oyunlar arası görünürlük varsayılan kapalı" kuralını açıkça yazmalı.
  - Silme: K4 + 7 gün yeniden deneme + `zp_deleted_since` uygun. Rapor ve ad geçmişi 180 gün, ayrılmış eski ad yalnız hash olarak tutulur.
  - Veri indirme (GDPR md. 20) için `zp_export` gerekli; site belgesinde var, ana belgede yok.
- **13 yaş:** Güvenlik görüşüm sosyal özelliklerde 16+ yönünde (karar 2). 13+ kalırsa iki şart: avatar yalnız hazır setten olmalı ve arkadaş isteği varsayılan olarak "yalnız kodla" olmalı.

## 6. Ana belgeyle çelişkiler ve eksikler
1. **Avatar:** §1 ve K6 yalnız Google fotosunu ele alıyor. Kullanıcının yüklediği herkese açık resim (`zp.js:41-46`) ve serbest `https` avatar adresi (`zp.js:250-252`) hiç ele alınmamış → hazır set kararı eklenmeli.
2. **Oran sınırı:** §4 "rapor/engel uçlarında hız sınırı" diyor, ama bugünkü `zpLimit` önbellek yoksa sınırsız çalışıyor → kalıcı sayaç ve fail-closed kuralı eklenmeli.
3. **jti ve ROD:** §3 "rod-server çevrimdışı doğrular" diyor; çok örnekli yapıda bu tek kullanımı sağlamaz → belirteç lobide tüketilmeli.
4. **K3 "http_key kalkar":** Paddle webhook'u hâlâ http_key kullanıyor → kapsam "oyun sunucuları" olarak daraltılmalı, Paddle imzası zorunlu olmalı.
5. **Eski kayıtlar:** K7 kapatılmadan önce istemcinin yazdığı mevcut `lb_<g>` kayıtlarının ne olacağı yazılmamış.
6. **Veri indirme:** `zp_export` ana belgede yok.

**Bu belgeden uygulanabilir iş çıkmaz.** Anahtar üretimi, zp kancaları ve Caddy sınırı ayrı iş olarak yapılır; her biri sahibe önceden söylenip onayla.
