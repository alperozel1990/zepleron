# Zepleron Profil — Aşama 1 iş emri (1b + 1c), 2026-12-07, SAHİP İSTEĞİ, ÖNCELİKLİ

Plan + sözleşme: ~/projects/studio-ops/docs/platform/zepleron-kayit-plani.md (d5a170b) — 1b ve 1c bizim; standart zepleron-agi-standart.md v1.2 (K1, K2, K5, K8, K9, K13).
Repo zepleron-website, origin/main'den dal `profil-a1`. Uygulama/test aiteam ile Codex; sen planla ve kontrol et. main'e itme; canlı yok (deploy studio-ops 1f, sahip onayıyla).

## 1b zp.js RPC'leri
- `zp_profile_get` → {name, code, avatar, level, games[]} (games: zp_stats'tan oynama/süre/son oynama).
- `zp_profile_set {name?, avatar?}`: ad filtresi studio-ops 1a ortak paketinden (studio-platform/server/social/names.js: socNameCheck/Key/Skeleton/Default — henüz yoksa bu
  imzaya karşı yaz, build.sh paketi zp.js başına eklesin; paket gelene kadar testte sahte uygulama). Benzersizlik: storage `names/<iskelet>` yalnız-yoksa-yaz.
  İlk değişiklik ücretsiz, sonra 30 günde 1; eski ad 30 gün ayrılmış. display_name = ad#kod (K5; username rastgele kalır). Avatar yalnız hazır set id'si (K8).
- İstemcinin display_name/avatar_url'yi doğrudan yazması KAPANIR (setName ve profil/avatar yükleme yolu; mevcut yüklenmiş avatarlar için silme betiği öner, ÇALIŞTIRMA).
- `zp_game_token {aud}` → {token}: K2 nk.accountGetId kontrolü, RS256 (anahtar ortamdan; 1d gelene kadar test anahtarı yalnız testte), iddialar iss/aud/sub/jti/iat/exp≤5dk/name, başlıkta kid.
- K9: bu uçlarda kalıcı oran sınırı (storage tabanlı); sayaç okunamazsa kapalı başarısız.
- Testler: ad filtresi kabul/ret, benzersizlik yarışı, 30 gün, avatar seti dışı ret, belirteç iddiaları + imza doğrulama (açık anahtarla), silinmiş hesap reddi.
- DİKKAT: origin/c4-skor (D&D skor, 23 Kas'tan beri main'de değil) zp.js'e dokunuyor. main'den çalış, değişikliklerini ayrı fonksiyonlarda tut; çakışma riskini raporda yaz.

## 1c zepleron.com/profilim (+ /en/profile/) — TR/EN, mobil uyumlu
- Ad seç/değiştir (canlı uygunluk kontrolü, hata nedenleri metinle), hazır avatar seti, seviye + oyun başına özet, misafirde çalışır,
  'hesabını koru: Google ile bağla' (Discord Aşama 2'de; şimdilik gösterme), silme bağlantısı /hesap-sil/. Üst menüde 'Profilim' sekmesi.
- ui-standard: ≥48 dp, kontrast ≥4.5:1, yükleme/hata/boş durumları; uiq lint.
- Stage zp olmadan: sahte RPC ile yerel önizleme + ekran görüntüleri (390, 1366; TR/EN).

Rapor: dal + commit + test çıktısı + görüntüler (/storage/emulated/0/Download/profil-a1/). Sorun/sözleşme değişikliği gerekirse dur, yaz.
