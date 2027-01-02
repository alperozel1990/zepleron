# zepleron.com sunucu geçişi — plandaki eksikler (Zepleron, 23 Ara; canlı sunucuda salt okunur döküm)
Plan: studio-ops docs/platform/ubuntu-lts/plan.md
1. **ROD web paketi git'te YOK:** `/var/www/zepleron/site/rideordie/play/` (.gitignore). Yeni makinede yalnız `git clone` yapılırsa /rideordie/play/ 404 verir. Kopyalanıp VERSION.json sha256'larıyla doğrulanmalı.
2. `/var/www/rod-rollback/play.prev` (ROD geri alma sürümü).
3. `/etc/zepleron/olay.env` (0600, özet anahtarı): yalnız şifreli arşiv ya da kasadan.
4. `/etc/letsencrypt/renewal-hooks/deploy/reload-nginx.sh`: yoksa sertifika yenilenir ama nginx eskisini sunar.
5. `/root/.ssh/config` (autopull'un github-zepleron takma adı) + known_hosts; yalnız deploy anahtarı yetmez.
6. nginx yapılandırması mutlak yolla `/var/www/zepleron/site/deploy/nginx/` dosyalarını içerir; yol aynı kalmalı. `nginx -V`'de http_gzip_static olmalı (ROD .gz kopyaları).
7. Sahiplik: `/var/www/zepleron` www-data; olay servisinin kullanıcısı/dizin yetkisi.
8. IPv6: sunucu [::] dinliyor; AAAA kaydı bugün yok, geçişte eklenmesin ya da ayrıca planlansın (ülke kapısı ve /64 sınırı buna bağlı).
9. `ssh web` takma adı ve sunucu anahtarı değişir: ROD paket kurulumu yapan ajanlara bildirilsin.
10. Pencerede yalnız main değil, ROD paket kurulumu da durur (git dışı yol).
11. Yeni makinede logrotate baştan `ifempty`; eski makinedeki "notifempty" açığı taşınmasın.
12. **Öneri:** yeni droplet'te DO otomatik yedeği ve snapshot AÇILMASIN. Her şey git + şifreli yapılandırma arşivinden kurulabiliyor; yalnız olay/puan verisi ayrıca yedeklensin (kimlik yok). Böylece gizlilik metninde N=0 olur, silme sözü yedeğe takılmaz, tel.py'ye silinen kod listesi gerekmez.
Kabul listesine ek: 9 web oyununun /play/ yolu, /rideordie/play/VERSION.json, /profilim/, /api/olay, /api/puan, /api/canli.

## Ek (Platform, 23 Ara): olay sayacı silme süresi
- `zepleron-olay-temizle.service`: `find -mtime +90` günün ilk kaydını ~92. günde siler. İç kural 90 gün (docs/olay-sayaci.md); canlı gizlilik metninde sayaç için süre SÖZÜ YOK (kontrol edildi). Yeni makineye geçerken `-mtime +88`; belgeye "en geç ~90 gün" yazılır. Küçük, geçişle birlikte.
- Yedek: şimdilik YOK. games-1'de git dışı, şifreli, 7 gün silinen dizin önerisi kabul; koşul: games-1 diskinin Oracle tarafında yedeği olmadığı doğrulanacak.
- `puan.jsonl` bilerek süresiz (kimlik yok).

## Ek (23 Ara, banner denetim 2'den)
- Depo eski sunucuda www-data'nın sahipliğinde (`setup-server.sh`, autopull). Root'un okuduğu nginx dosyaları da oradan geliyor; www-data'yı ele geçiren nginx ayarını değiştirebilir. Yeni sunucuda depo root'un olsun, www-data yalnız okusun. Yazılabilir olması gereken bir yer varsa ayrı dizine alınsın.
