# Site geneli tek izin banner'ı — tasarım v1 (2026-12-23)
Sahip kararı (23 Ara, Random1 üzerinden): oyunda soru YOK; site genelinde TEK banner, bir kez, altta, sayfayı engellemez; çerez + hamle kaydı + gereken her şey; sürtünmesiz.

## Bugünkü durum (koddan ve canlıdan)
- AdSense betiği 26 Kas'tan beri KAPALI (`build.py` ADSENSE_SCRIPT=False). Google CMP o etiketle geldiği için bugün HİÇ çıkmıyor. Çakışma yalnız reklam geri açılınca doğar.
- Sitede bugün rıza isteyen çerez yok; sorulacak tek amaç hamle kaydı.

## Kural: tek karar noktası `izin.js`, aynı anda tek sağlayıcı
| Durum | Kim sorar |
|---|---|
| Reklam kapalı (bugün) | Yalnız bizim banner |
| Reklam açık, AB/BK/CH (TCF `gdprApplies:true`) | Yalnız Google CMP; bizim banner HİÇ çizilmez. Hamle kaydı için Google ayarı "Add purposes for your own use" (TCF amaç 10 adayı); yanıt `__tcfapi`'den okunur |
| Reklam açık, diğer ülkeler | Yalnız bizim banner ve yalnız HAMLE KAYDI için. Reklam satırı YOK: sahip kararı 21 Kas 23:30, kendi reklam izin penceremiz kalktı (ABD eyalet mesajı Google'dan) |
| Sorulacak bir şey yok | Banner ÇIKMAZ |
- Bölge belli olmadan (reklam açıkken) banner çizilmez; belirsizse kayıt yok.
- UNKNOWN: Google yayıncı amacının `tcData.publisher.consents`'e düştüğü belgede yazmıyor; reklam açılmadan denenir. Düşmezse AB'de hamle kaydı YAPILMAZ, ikinci banner çıkarılmaz.
- `window.__tcfapi` / `googlefc` TANIMLAMAYIZ.

## Türkiye (K13 kapanana kadar)
Saat dilimi Istanbul, tarayıcı dili `tr` ya da sayfa dili TR → durum `off`: soru yok, kayıt yok. Yani Türk ziyaretçi bugün banner GÖRMEZ.

## Davranış
- Altta ince şerit, sayfa kayar, odak çalmaz, perde yok. "Kabul et" ve "Hayır" EŞİT görünür (≥48 dp), "Ayrıntı" → gizlilik. İkinci amaç eklenince "Seç" ile ayrı ayrı.
- Yanıtsız = kayıt yok. Hayır da hatırlanır; yeniden sorulmaz (süre: 12 ay, Uyum teyidi bekler). Amaç eklenirse sürüm artar, yalnız yeni amaç sorulur.
- GPC açıksa `denied`, banner yok. Geri alma: alt bilgideki mevcut "Gizlilik ve çerez ayarları".
- Yalnız kaydı olan bir oyun yayındayken etkin (`games.json` `tel:true`). Oynat düğmesini, alt şeridi ve oyun çerçevesini örtmez; oyun açıkken görünmez.
- Saklama: localStorage `zp.izin` `{v, tel, at}`; kimlik yok, sunucuya gitmez.

## Oyuna iletim (sözleşme v1, alan adı KESİN)
`init.consent = {tel}` ve değişince `{type:'consent', consent:{tel}}`.
| `tel` | Oyun ne yapar |
|---|---|
| `granted` | kaydeder, `cs:"granted"` |
| `notice` | kaydeder, `cs:"notice"` (yalnız K13 kapanıp TR açılırsa) |
| `pending` · `denied` · `off` · alan yok · portal yok | KAYDETMEZ, sormaz |
`granted`'dan başka bir duruma geçince gönderim hemen durur, kuyruk silinir. Kabulden önceki hamleler sonradan GÖNDERİLMEZ.

## Uyum D11 (23 Ara) — KESİN metin
- TR: "Oyunları geliştirmek için nasıl oynadığını (hamlelerin dahil) kaydedebilir miyiz? [Kabul] [Hayır] · Ayrıntılar"
- EN: "May we record how you play, including your moves, to improve our games? [Accept] [No] · Details"
- Kabul ve Hayır eşit boy VE renk.
- AB/BK/CH'de kişiselleştirilmiş reklam varsa yalnız Google'ın TCF mesajı; yanıtı telemetriye okunamıyorsa o bölgede telemetri kapalı (tasarımla aynı).
- Bekleyen: D13 (süre, GPC, Google "own use" amacı, reklam satırı).

## Ülke kapısı (sahip: TR riski yok; Uyum D7, 23 Ara) — ZORUNLU
- Sıra: önce tarayıcı işaretleri (saat dilimi, dil, sayfa dili) → biri TR ise `off`, istek bile yapılmaz. Değilse aynı köken `GET /api/izin` → yalnız `{"tel":"ask"}` ya da `{"tel":"off"}`; ülke kodu DÖNMEZ.
- `off`: ülke TR, ülke bilinmiyor, veritabanı yok/bozuk/eski, istek hata verdi ya da 3 sn'de dönmedi. Banner yalnız `ask` gelince çizilir.
- Daha önce "Kabul" demiş ziyaretçi TR IP'siyle gelirse o ziyarette `off` (yanıtı saklı kalır, kayıt yok). Sonuç yalnız bellekte; localStorage'a yazılmaz.
- IP yalnız nginx belleğinde ülkeye bakmak için kullanılır; günlük (access VE error) kapalı, arka servise geçmez.
- Ek emniyet: `/api/tel/v1`'e TR/bilinmeyen ülkeden gelen paket tel.py'ye ulaşmadan 204 ile atılır.
- Gizlilik metni (Uyum onaylar): ülke kontrolü, IP'nin saklanmadığı, veritabanı atfı gerekiyorsa o.
- Kalıntı: VPN ve veritabanı hatası. Sahibe kurulum onayında söylenecek.
- Kurulum + aylık güncelleme sunucu değişikliğidir: sahip onayı.
### Veritabanı seçimi (araştırma 23 Ara, birincil kaynaklardan)
- **DB-IP Lite Country, MMDB** + Ubuntu paketi `libnginx-mod-http-geoip2`. CC BY 4.0, ticari kullanım serbest, hesap/anahtar gerekmez, aylık, IPv6 var. Kurulum denenmedi.
- Atıf: sonucu kullanan sayfalarda bağlantı: "IP Geolocation by DB-IP" (https://db-ip.com). Banner'ı yükleyen sayfaların alt bilgisi + gizlilik sayfası.
- Elenenler: GeoLite2 (hesap + anahtar, eski sürümü 30 günde silme yükü), IPinfo Lite (hesap belirteci, paylaşım-benzer lisans).
- Doğruluk: Türkiye IPv4'te %96,5; sabit hat %99,2; MOBİL %91,3 (rakip bir firmanın tek günlük örneklemi, 15.022 IP; Lite sürümü mü belirtilmiyor). IPv6 UNKNOWN. Yani ülke kapısı tek başına YETMEZ, saat dilimi + dil kuralı kalır.
- `geo` direktifinin `ranges` modu yalnız IPv4; bu yüzden modül yolu.
- `ZZ` ya da boş ülke = bilinmiyor = `off`. Veritabanı 60 günden eskiyse `off`.

## Uyum D13 (23 Ara) — KESİN
- Tek amaçlı bugünkü banner yeterli. Hatırlama 12 ay, Kabul ve Hayır için aynı.
- İleride ikinci amaç eklenirse: ayrı satır + ilk ekranda "Seç" şart (bugün planlanmıyor; reklam penceremiz yok, sahip 21 Kas).
- GPC = hayır. Alt bilgi ayarında: "Tarayıcınız GPC gönderdiği için kapalı" (EN eşdeğeri).
- Google CMP yolu: amaç 10 VE 8, ikisi de "Consent" olarak ayarlı ve ikisi de onaylı ise `granted`. Okunamazsa AB'de kayıt yok. Reklam açılmadan denenir.
- Oyundaki "Tanılama gönder" anahtarı kalır.

## Uyum D16 (23 Ara) — KESİN
- Ülke kapısı VE saat dilimi + dil kuralı birlikte. Ülke TR / bilinmiyor / hata → kapalı.
- IP ve sorgu sonucu saklanmaz, günlük yok, yanıt önbelleksiz (`no-store`).
- Ülke kapısı kurulmadan telemetri HİÇ açılmaz (kurulum sırası: kapı → sınama → tel ucu → istemci adresi).
- Metin + hukuki sebep: studio-ops docs/analitik/tel-v1-uyum-d16.md (tel-v1 taslağına girecek; D12'nin "yalnız cihaz ayarları" cümlesinin yerine).
- DB-IP lisansını Uyum doğrulamadı; bizim araştırma: CC BY 4.0, ticari serbest, atıf bağlantısı şart (db-ip.com indirme sayfası). Kurulumdan önce lisans metni bir kez daha okunur.
