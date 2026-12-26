# site-izin denetim 4 (d2c61af3) ve tel-v1 (c6e0e4fd): çalıştırılarak, 23 Ara 2026

Denetçi: Site denetçi (Claude), salt okunur. **SONUÇ: site-izin FAIL (1 yüksek bulgu), tel-v1 PASS.**

## Koşulan testler (telefonda, hazır kopyalarda)
| Test | Sonuç |
|---|---|
| portal/test_izin.py (bütün parçalar, tek koşu) | 267/267 |
| portal/test_oyun_kopru.py | 119/119 |
| portal/server/test_izin_ulke.py düz | 59/59 (yeniden başlatma testi atlandı) |
| aynı, IZIN_NGINX_GEOIP2 = geoip2'li nginx 1.31.8 | 76/76 |
| tel-v1 test_tel.py | 52 test OK |
| tel-v1 test_tel_nginx.py | 5/5 |
| site-izin portal/build.py | izlenen dosyalarda fark yok |

## Bulgular

### 1. YÜKSEK: geri tuşuyla dönülen sayfada oyuna izin değişikliği gitmiyor
`site/assets/portal/oyun-kopru.js`, `ready` işleyicisindeki `pagehide` → `reset()`.
Sayfa bfcache'e girerken oyun çerçevesi de `pagehide` alır ve `live = null` olur. Dönüşte oyun yeniden `ready` demez
(Capy paketi `ready()`'yi yalnız açılışta çağırıyor görünüyor), portal da artık `consent` iletisi göndermez.
Kanıt (gerçek geçmiş geri dönüşü, `Page.navigateToHistoryEntry`, `persisted === true`, çerçeve canlı, sahte oyun):
- Kabul → oyna → başka sayfa → geri → alt bilgiden **Hayır**: portal `denied`, oyunun aldığı tek ileti `init: granted`.
- Sayfadan ayrılıkken başka yerde Hayır → geri: portal `denied`, oyun `granted`.
- Dönüşte kapı `off`: portal `off`, oyun `granted`.
- Kontrol (ayrılmadan Hayır): oyun `consent: denied` alıyor.

Etki: kullanıcı reddettiği hâlde oyun kayda devam eder. Bugün canlı etkisi yok (Capy'de telemetri adresi yok, hiçbir
oyunda `tel: true` yok); `tel: true` verilmeden önce kapanmalı. Uygulayanın testi taklit dönüş kullandığı için görmemiş.

Düzeltme (tarayıcıya bellekten sunarak denedim, dosya değiştirmedim; `once` kalkar):
`win.addEventListener('pagehide', (e) => { if (!e.persisted && live && live.doc === doc) reset(); });`
Bununla dönüşte oyun `pending` → `granted`, Hayır'da `denied` aldı. Teste gerçek geri dönüşü eklenmeli.

### 2. YÜKSEK, bu dallardan ÖNCE de var: otomatik çekme www-data'ya root yolu açıyor
`site/deploy/setup-server.sh` (`safe.directory`, `chown -R www-data`, autopull: root cron, www-data'nın sahibi olduğu
depoda `git fetch` / `git reset --hard`). www-data `.git/config`'e `core.fsmonitor` yazarsa komut root olarak çalışır;
yerel denemede `git reset --hard` betiği çalıştırdı. Aynı betik `zepleron.conf`'u özet denetimi olmadan root ile kuruyor.
Denetim 2 bulgu 4'ün yetki ayrımı bu yol açıkken tam korumaz.
Düzeltme (ayrı iş, yeni sunucuya taşınırken): depo sahibi ayrı bir `deploy` kullanıcısı, çekme o kullanıcıyla,
www-data yalnız okur; nginx dosyası root'a ait kopyadan. Sunucudaki gerçek betiği görmedim (UNKNOWN).
Bu dalların farkı olmadığı için VERDICT'e sayılmadı; sahibe/masaya bildirilmeli.

### 3. DÜŞÜK: depo tamamen kilitliyken verilen "Hayır" depo açılınca kaybolur
`site/assets/portal/izin.js` (`answer`, `canStore`). Kabul → depo yazma+silme reddeder → Hayır → yeni sayfa (kilitli):
`off` (doğru). Depo sonra açılırsa eski kayıt sayılır, oyuna `granted` gider. Çok dar durum; isteğe bağlı: belgeye yaz.

## Senaryolar (kendi betiğim)
- a) geçti (depo kilitliyken); not: bulgu 3.
- b) geçti: dolu depoda `off`, kayıt silindi; yer açılınca yeniden soruyor.
- c) geçti: iki sekme, iki yönde; geç gelen `granted` (kanal ve bayat storage olayı) `denied`'ı ezmiyor.
- d) geçti: saat 1 saat ve 3 gün geride; kilitli depo + gerçek geri dönüşünde de `denied` kalıyor.
- e) portal durumu ve kapının yeniden sorulması geçti; **oyuna iletim KALDI** (bulgu 1).
- f) geçti: 500, zaman aşımı, `off`, bozuk yanıt → daha önce kabul edende de `off`, kayıt durur, oyuna `off`.
- g) geçti: tel'siz sayfada izin.js yok, `/api/izin` isteği 0, şerit ve depo kaydı yok.

## izin_ulke.py eşzamanlılık (sahte nginx -t / reload)
Geçti: `kontrol` sürerken (yavaş `-t` ya da reload) `kapat` → sonuç kapalı; başarısız reload işareti kalıyor, düzelince
uygulanıyor; kilit tutulurken `onbaslat` 3,2-3,3 sn'de CONF_OFF yazıyor; reload sırasında `onbaslat` → reload eden
"not in effect" deyip sonraki `kontrol` açıyor; `kapat` kilit zaman aşımında işaret kalıyor, sonraki `kontrol` kapatıyor
(o ana kadar çalışan nginx açık kalır); geçersiz UTF-8 → CONF_OFF.

## Kurulum belgeleri
İkisi de geçti: önce root geçici dizini, `sha256sum -c`, sonra kurulum; çalışan kopyalar `/usr/local/lib/zepleron`.
Kalan yol: bulgu 2.

## UNKNOWN
Ubuntu 26.04'te paketler ve systemd birimleri; sunucudaki gerçek autopull betiği; gerçek Google CMP (yalnız sahtesiyle);
Safari/Firefox ve gerçek telefon bfcache'i; gerçek Capy istemcisinin `consent` iletisini işlemesi.

VERDICT: FAIL

---

## Ek: delta denetimi, site-izin 0c8e1567 (önceki d2c61af3), 23 Ara 2026

**SONUÇ: PASS. Bulgu 1 kapandı.** Salt okunur; testler kopyanın geçici bir arşivinde koşuldu ve silindi.

### Bulgu 1, kendi betiğimle (gerçek geçmiş geri dönüşü, `persisted === true`, aynı oyun belgesi, sahte oyun)
1366x768, 412x915, 915x412: 33/33.
- Dönüşte kapı yeniden soruluyor: oyun `pending` → `granted` alıyor; gecikmeli kapıda arada `pending` kalıyor.
- Dönüşten sonra Hayır → `denied` (1366; telefonda açık oyun alt bilgiyi örtüyor).
- Ayrılıkken Hayır → `pending` → `denied`, `granted` hiç gitmiyor.
- Dönüşte kapı `off` / 500 / zaman aşımı → `pending` → `off`, `granted` hiç gitmiyor.

### Birleşim
- `portal/build.py` yeniden koşunca fark yok.
- tel:true yokken: hiçbir sayfa `izin.js` yüklemiyor, üretilen sayfa depodakiyle aynı. main'e göre HTML farkı yalnız iki Capy sayfasında `oyun-kopru.js?v=`.
- main..HEAD farkında dokunulmaz yollar boş.

### Testler
izin 276/276, köprü 143/143, ülke kapısı 59/59 (yeniden başlatma atlandı) ve geoip2'li 76/76.

### Açık kalanlar (bu dalı engellemez)
- Bulgu 2 (setup-server.sh autopull: www-data → root) dal dışında, hâlâ ayrı iş bekliyor.
- Bulgu 3 (kilitli depo) düşük.
- Safari/Firefox, gerçek telefon bfcache'i ve gerçek oyun istemcisinin `consent` işlemesi UNKNOWN. İlk `tel: true` oyununda istemci, dönüşte yeni `consent` gelene kadar kayıt göndermemeli (portal iletiyi portal sayfasının `pageshow`'unda yolluyor).

VERDICT: PASS (0c8e1567cc7614a81be67909ca69d3e8772819fc)
