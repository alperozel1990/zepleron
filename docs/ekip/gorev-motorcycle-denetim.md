# Site denetimi: Motorcycle yayını (26 Ara, T76). Salt okunur.
Sahip "Devam" dedi. Canlıya alma YOK: telefon ölçümü (Motorcycle) bekleniyor. main'e dokunma, push yok.

- Worktree `~/projects/zepleron-website-moto`, dal `motorcycle-yayin` (`9acacb42` site, `39af13f2` paket), taban güncel origin/main. `motorcycle-web` dalı kapsam dışı.
- Deneme: https://pr-stage.158-180-58-125.sslip.io/oyun/motorcycle/ ve /en/game/motorcycle/
- Paket: `~/projects/motorcycle/build/motorcycle-web-8bb9b70.zip`, sha256 `9fed35fda40e22f1c5da4ba1ab3e09dcaa323a66262c2a074ce4a3eb33985b1a`. Oyun kapısı: Motorcycle denetçisi PASS (`~/projects/motorcycle/docs/kanit/masaustu/rapor.md`, d414b03).
- Uygulayıcının kanıtı: `/storage/emulated/0/Download/motorcycle-yayin/8bb9b70/`; betik `~/projects/zepleron/docs/araclar/motorcycle-kapi/kapi.sh`.

## Kontrol
1. Diff origin/main..39af13f2: yalnız Motorcycle'a ait mi; diğer oyunlar, yasal metinler, nginx blokları bozulmuş mu; sır, dış istek, CSP gevşemesi var mı. Paket = zip (dosya dosya). Deneme = dal.
2. Yayın kapısı: görüntüleri KENDİN aç (1000×564, 873×491, 830×467, Büyük pencere, 1920×1080, 360×800, telefon yatay): yazı ≥12 px, kaydırma/kırpılma yok, yarı saydam ×/ev yok, oyunun kendi çıkışı var (`docs/web-cikis-dugmesi-standardi.md`). Yarışta dikeye çevir → çıkış; duraklat ayarlarından çıkış önce sorar. Kanıtı olmayan madde UNKNOWN.
3. Sonuç ekranı deneme derlemesiyle ölçüldü: bunun kabul edilebilirliğini ayrıca değerlendir.
4. main'e alınınca geri alma komutunu yaz.

Telefon belleği: aynı anda tek ağır iş; tarayıcıyı işin bitince kapat. Son satır "VERDICT: PASS" ya da "VERDICT: FAIL".
