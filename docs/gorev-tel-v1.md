# Görev: tel.py — hamle telemetrisi ucu v1 (2026-12-23)
Sözleşme (DONDU): ~/projects/studio-ops/docs/analitik/web-telemetri-standardi-v1.md §2a-§6 (**v1.1, studio-ops 186e6cc** — 15b9528 GEÇERSİZ). Çelişki görürsen uydurma, yaz.
Repo zepleron-website, origin/main'den ayrı worktree, dal `tel-v1`. **main'e ALMA**: otomatik çekme nginx'i canlıya kurar. Sunucuya bağlanma, anahtar üretme YOK.
Uygulama aiteam ile Codex; sen planla ve kontrol et. Bağımsız denetimi ben verdireceğim.

1. `portal/server/tel.py` (yalnız stdlib, olay.py kalıbı; olay.py'ye DOKUNMA): 127.0.0.1'de ayrı port.
   - POST /api/tel/v1: 204/400/413/429. 32 KB, 50 olay, olay başına 4 KB. Oyun başına izinli olay/alan tablosu (ilk: capyknots); tip, uzunluk, dizi sınırı; bilinmeyen alan atılır, bilinmeyen oyun/olay 400. NaN/Infinity, bool-sayı karışması, iç içe derinlik, satır sonu enjeksiyonu test edilir.
   - Yazım: /var/lib/zepleron/tel/YYYY-MM-DD.jsonl (TR günü), saat dakikaya yuvarlı. IP, UA, istek günlüğü yok. Diske yazılamazsa 503, yarım satır kalmaz.
   - Sınırlar: genel dk/gün, `pid` başına (bellekte, üst sınırlı tablo), ham gün ≤100 MB, dizin ≤2 GB → 429. Yeniden başlatma günlük kotayı sıfırlamaz.
   - GET /api/tel/v1/export?gun=: Bearer (env), anahtar yoksa hep 401, hmac.compare_digest, gzip'li gün de okunur, akışla gönderilir.
   - Komut satırı: `tel.py sil <32hex pid>` (ham + gzip bütün günler, atomik değiştirme, çalışan servisle yarışmaz) ve `tel.py bakim` (geçmiş günleri gzip, 90 günden eskiyi sil).
2. systemd: servis + günlük bakım timer'ı (olay birimleri kalıbı, ayrı kullanıcı/dizin yetkisi, sıkı sandbox).
3. nginx taslağı: `/api/tel/v1` ve `/export` (access_log off, error_log /dev/null, XFF boş, gövde 32k + pay, limit_req bellekte); `/capyknots/play/` için access_log kapalı ve `connect-src https://zepleron.com/api/tel/v1` olan parça. Paket gelmediği için bu location etkin DEĞİL (docs altında örnek). `nginx -t`.
4. Gizlilik eki TR+EN TASLAĞI: `docs/taslak-gizlilik-tel-v1.md` (site/gizlilik'e DOKUNMA). İçerik: neler kaydedilir (hamleler, süre, cihaz türü, ekran ölçüsü, geldiği kaynak), rastgele ziyaret kodu, 90 gün, Frankfurt/Almanya'ya aktarım, "Tanılama gönder" ile kapatma, pid ile silme talebi (support@zepleron.com), bu kayıtta IP tutulmadığı AMA site günlüklerinde IP'nin tutulduğu, veri sorumlusu. "Anonim" deme: takma adlı veri.
5. `docs/tel.md`: kurulum sırası (servis → nginx), kontrol, geri alma, boş disk ölçümü.
6. Testler tek komutla ve hızlı (~1 dk). Olay sayacı testleri/davranışı bozulmamış olmalı.
Rapor: hash, test çıktısı, sözleşmede takıldığın noktalar.

## GÜNCELLEME v1.1 (186e6cc) — yukarıdakilerle çelişirse bu geçerli
- Alan tablosu §5 v1.1'den: `wv`, `touched`, `blown` eklendi; `out` ve `h` YOK; `by` tek sayı ya da dizi; zorunluluklar `k`/`ok`'a bağlı (örn. `turn`+ok → `path`, `gone`, `to`). Ayrıntı: capy-knots-v24 `docs/arch/telemetry-move.md`.
- Tek olay sınırı 4 KB değil **5 KB**. Sunucu `path`'i asla kırpmaz ya da sessizce atmaz.
- Sunucu saati dakikaya değil **SAATE** yuvarlanır.
- `/api/tel/v1`, `/export` ve `/capyknots/play/` altındaki tüm varlıklar: access_log VE error_log kapalı.
- `d` = phone|tablet|desktop, oyundan gelir.
- Oyun şeması kodda tek tablo olsun; yeni sürüm yalnız o tabloyu değiştirsin.
- Gizlilik taslağı: IP cümleleri §6'dan. Günlükte 14 döndürülmüş dosya + o günkü dosya var, yani "14 güne kadar" biraz eksik; site metni ise teknik kayıtlara "en fazla 90 gün" diyor. Taslakta tek ifade kullan, farkı işaretle. Yurt dışı aktarımın dayanağı (K13) açık: yer tutucu bırak, uydurma.
- Örnek olay olarak telemetry-move.md'deki gerçek kayıt testte kullanılsın.
