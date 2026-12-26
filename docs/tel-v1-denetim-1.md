# tel-v1 7934f7bf — bağımsız denetim 1 (temiz Claude, 2026-12-23): REVISE
Çıktı: ~/projects/zepleron/.argon/claude-tel.txt. Hepsi düzeltilecek (yeni commit, force yok):
1. ORTA `tel.py:553` + metin: silme `> 90` → kayıt 91. güne kadar kalıyor, metin "90 gün içinde" diyor. Koşul `>= 90` olsun, gerçek üst sınırı (gün + zamanlayıcı saati) hesapla ve metin bunu AŞMASIN. docs/tel.md ve test aynı kurala.
2. ORTA nginx + kota: tek kaynak ~105 dk'da günlük 100 MB'ı doldurup herkesi 429'a düşürebilir.
   - IPv6 /64'e indirilsin (map).
   - IP başına 30/dk KALSIN: daha düşüğü ortak IP kullanan (mobil operatör, okul) oyuncuların kaydını düşürür.
   - Servis günlük kota %50 / %80 ve dizin %80 geçince bir kez IP'siz uyarı yazsın; docs/tel.md'ye kalan risk + elle temizleme adımı.
3. DÜŞÜK `tel.py:291` scan(): kaybolan dosyada FileNotFoundError → 503. Tek lstat, atla, test.
4. DÜŞÜK `tel.py:530` sil: yarım kalmış `.tmp-*` dosyaları da temizlensin (kilit altında), test.
5. DÜŞÜK `tel.py:599`, export 455: tek bozuk gzip günü kalan günleri durduruyor; zlib.error yakalanmıyor. Dosya başına yakala, adı yaz, devam et, sonunda sıfır olmayan kod. sil bozuk dosyada BAŞARI bildirmesin.
6. DÜŞÜK metin: TR "tam saate yuvarlanır" → "tam saate aşağı yuvarlanır" (EN ve kodla aynı).
Ret sayacı (Analitik'e soruldu): onay gelirse ayrıca iletilecek.

## Ek: ret kuralı (Analitik kararı, studio-ops b511dc9) — ESKİ "eksik alan → paket 400" kuralının yerine
- JSON ya da zarf bozuksa 400. Zarf geçerliyse yalnız kurala uymayan OLAY atılır, kalanlar yazılır, 204 (hepsi atılsa da 204).
- Günlük ret sayacı: (g, build, e, neden) → adet; pid ve değer YOK; export'ta verilir; günde en çok 100 ayrı anahtar, fazlası 'other'.
- Bizim ekimiz: `e` izin listesinde değilse sayaca istemcinin yazdığı ad değil sabit 'unknown' girer; neden sabit bir listeden gelir (istemci metni sayaca sızmasın). Sayaç yeniden başlatmada kaybolmaz, 90 günde silinir, disk kotasına dahildir.
- Boyut: olay sayısı (>50) ve gövde (>32 KB) sınırı paket düzeyinde kalır; 5 KB'ı aşan tek olay yalnız kendisi atılır.
- Test: karışık pakette geçerli olaylar sırasıyla kalır; 101. anahtar 'other'; sayaçta istemci metni ve pid yok.

## Gizlilik + kurulum ekleri (standart 81ba218, Uyum D10; sunucu salt okunur kontrol 23 Ara)
- IP süresi: access.log en eski kayıt 9 Ara → 15 gün tutuyor. Sunucuda başka nginx günlüğü kopyası, syslog/journal'da istemci IP'si ve yedek cron'u bulunmadı.
- AÇIK 1: `/etc/logrotate.d/nginx` `notifempty`: boş günde döndürme atlanır, error.log'daki IP 15 günü geçebilir. Bugün geçmemiş (en eski 9 Ara) ama garanti değil. Kurulum adımı: `ifempty` (sahip onayıyla; docs/tel.md'ye yaz).
- AÇIK 2: DigitalOcean droplet yedeği/snapshot var mı, sunucudan görülemez → UNKNOWN (Platform'a soruldu).
- İkisi kapanana kadar taslakta IP süresi yer tutucu: "en fazla 15 gün" (koşullu), aksi halde "en fazla 90 gün".
- Taslak TR kuralı: §2a (81ba218): saat dilimi Istanbul, tarayıcı dili `tr` ya da oyun dili TR ise hiçbir kayıt gönderilmez. TR metin bunu açıkça söylesin; "Türkiye'den hiç veri alınmaz" diye GARANTİ VERMESİN (kalıntı risk).
- Platform yanıtı (23 Ara): droplet yedeği BİLİNMİYOR, sahibe soruldu. Eski bir snapshot varsa "en fazla 90 gün" de doğru olmaz; bu durumda canlıdaki /gizlilik/ metni de etkilenir.
