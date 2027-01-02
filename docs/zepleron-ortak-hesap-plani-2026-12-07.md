# Zepleron ortak hesap — tek sayfa plan (2026-12-07, sahip incelemesi için)

Dayanak: studio-ops `docs/platform/zepleron-agi-standart.md` v1.2 (K1–K13) ve `zepleron-kayit-plani.md`. Bu sayfa onları özetler, değiştirmez.
Apple şimdilik YOK (sahip, 7 Ara).

## 1. Mimari (tek cümle: kimlik zp'de, oyun verisi oyunda)
- **Tek kimlik = zp** (api.zepleron.com, Nakama). Herkes önce anonim cihaz hesabıyla başlar. İsterse Google ya da Discord bağlar; o andan sonra her cihazdan aynı hesap.
- **Profil:** benzersiz, filtreli ad (görünen hali `ad#kod`), hazır avatar seti, seviye. zepleron.com/profilim'de yönetilir.
- **Oyuna bağlama:** oyun, zp'den 5 dk geçerli imzalı bir belirteç alır (`zp_game_token`, aud=oyun, ad#kod içerir, e-posta/foto içermez). Oyunun sunucusu bunu
  herkese açık anahtarla (JWKS, yayında) doğrular. Ortak sır yok.
- **Bulut ayar/ilerleme:**
  - Sunucusu olmayan oyunlar (Aspava, tek oyunculular) zp'de `save/<oyun>` kaydını kullanır: oyun başına tek JSON, ≤64 KB.
    Kural: sunucu sürüm numarasıyla koşullu yazma. Çakışmada oyunun basit birleştirme kuralı çalışır, yoksa "daha çok ilerlemiş olan kazanır".
  - Kendi sunucusu olan oyunlar (BTN, Quiver, D&D, BN, ROD) verisini kendinde tutar; zp kimliğine bağlanır, böylece cihaz değişse de ilerleme gelir.
- **Kredi (ileride):** zp'de yalnız sunucunun yazdığı `cuzdan/<userId>` + değiştirilemez hareket defteri için yer ayrılır. Mevcut satın alma kaydı (`zp_entitlements`) aynı kimliğe bağlı. **Şimdi yapılmaz.**

## 2. Bir oyunun entegrasyonu (en küçük sözleşme)
| Adım | Çağrı |
|---|---|
| Giriş | misafir otomatik; "Hesabını koru" → Google/Discord |
| Kimlik | `zp_game_token {aud}` → oyunun sunucusu doğrular |
| Ayar oku/yaz | `load()` / `save(obj)` (web SDK'da var) |
| Sil | `zp_delete_account` → bağlı oyunlara "hesap silindi" olayı |

Tahmini iş: web oyunu 0,5 gün · Android WebView oyunu 1–1,5 gün (giriş tarayıcı sekmesinde, uygulamaya geri dönüş köprüsü) · ROD (Rust + Java) 1,5 gün · kendi sunucusu olan oyunda sunucu tarafı +0,5 gün.

## 3. Aşamalı yol
| Aşama | İş | Süre | Kim |
|---|---|---|---|
| 0 (şimdi) | Ad + avatar + Profilim + oyun belirteci canlıya (dal `profil-a1-zp`: denetimde; sonra stage, farklı model ailesinden inceleme, senin onayın) | 1–2 gün | Zepleron + studio-ops |
| 1 | **ROD + BTN** bağlanır (adı belirteçten gösterir, misafir de oynar) | 2–3 gün | ROD ve BTN masaları |
| 2 | Discord ile giriş (kodu hazır) + Google ile kurtarma + bulut kayıt çakışma kuralı; Profilim'de "bağlı hesaplar" | 3–4 gün | Zepleron + studio-ops |
| 3 | Diğer oyunlar sırayla: Quiver, D&D, Aspava, Diyar, Men vs Cars, BN… | oyun başına 0,5–1,5 gün | oyun masaları |

## 4. Senden gereken karar ve erişimler (hepsi önce Kokpit bildirimiyle)
1. Aşama 0 canlı yükleme onayı (`profil-a1-zp`, denetimler geçince).
2. Sosyal özellikli oyunlarda yaş sınırı **16+** — evet/hayır.
3. Kullanılmayan misafir hesapların adı 90 gün sonra serbest kalsın mı; ad almak için en az oynama süresi şartı olsun mu.
4. Google OAuth: mevcut istemciye (T96) Android ve yeni yönlendirme adreslerinin eklenmesi.
5. Discord uygulaması ("Zepleron", var): yönlendirme adresinin eklenmesi; kapsam yalnız `identify`.
6. Gizlilik metni v3 (site + her oyun) ve Play "Veri güvenliği" güncellemeleri (hesap oluşturma = var, kullanıcı kimliği, ad).

## 5. Riskler ve yapılmayacaklar
**Riskler:**
- zp çökerse giriş durur. Önlem: her oyun misafir olarak oynamaya devam eder.
- İki cihazda aynı anda oynanırsa ilerleme çakışır. Önlem: sürümlü yazma + oyun bazında birleştirme kuralı.
- Hesap oluşturmak her oyunda mağaza yükümlülüğü getirir: uygulama içi silme, Veri güvenliği, yaş derecesi. Bunlar oyunlar bağlandıkça tek tek güncellenmeli.

**Bilerek YAPILMAYACAK:**
- Apple ile giriş.
- Kredi/cüzdanın kendisi (yalnız veri modelinde yer var).
- E-posta/şifre ile kayıt.
- Sohbet.
- Arkadaşlık ve sosyal özellikler (silinmiş hesap açığı T94 kapanıp 16+ kararı verilmeden).
- Oyunların kendi sunucularındaki verinin zp'ye taşınması.
