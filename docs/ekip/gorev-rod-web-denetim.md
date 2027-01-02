# Site denetimi: Ride or Die web `334e74cc` (27 Ara, T401). Salt okunur.
Canlıya alma YOK ("yayınla" RoD şefinden gelecek). main'e dokunma, push yok.

- Worktree `~/projects/zepleron-website-rodt`, dal `rod-tapinak` (`fe640eae`), taban güncel origin/main. Deneme https://pr-stage.158-180-58-125.sslip.io/oyun/rideordie/ ve /en/game/rideordie/
- Paket `~/projects/rod-web-tapinak/build/release/rideordie-play-334e74cc.zip`, sha256 `42952fba897bcdbfe8299a1017d8b476f7c87e891a009e4b2a1c75d001e6ed64` (git'e girmez, `portal/rod_play_install.py` ile kurulur). Canlıdaki: `6f9d8035`.
- Kanıt `/storage/emulated/0/Download/rod-yayin/334e74cc/` (`rapor.md`); betik `docs/araclar/rod-kapi/`. Oyun paketi Codex denetimi PASS (RoD masası).

## Kontrol
1. Diff: yalnız RoD (üç harita metni TR+EN, `game_exit`+`confirm_exit`, build_updated); başka oyun/yasal/nginx değişmemiş; deneme = dal + paket.
2. Kapı (`docs/web-cikis-dugmesi-standardi.md` §6 + masaüstü üç görünüm): görüntüleri KENDİN aç. Yazı ≥12 px, kırpılma/kaydırma yok, yarı saydam düğme yok, ÇIKIŞ hiçbir öğeye binmiyor, maçta soruyor. Sol alttaki "Gizlilik Politikası/Destek" düğmeleri kime ait, bir şeye biniyor mu.
3. KARAR SENDE: 844×340 ve 667×320'de maç başında geri sayım rakamı "PARK" yazısına değiyor (uygulayıcı FAIL yazdı, küçük görüyor). Canlıdaki `6f9d8035`'te de var mı; yayını durdurur mu, gerekçeli yaz.
4. §6/8 gerçek telefon kanıtı yeterli mi (`document.fullscreenElement` okunamadı, çubukların yokluğuyla karar verilmiş; Chrome'un kendi bildirimi ~20 sn BAŞLA'yı örtmüş).
5. Geri dönüş komutlarını gözden geçir (site revert + eski paketin yeniden kurulumu).

Telefon belleği: aynı anda tek ağır iş. Son satır "VERDICT: PASS" ya da "VERDICT: FAIL".
