# İş emri: Ride or Die web yeni paketi (T390, 27 Ara) — YALNIZ HAZIRLIK
**Canlıya alma YOK, main'e merge/push YOK.** Ride or Die şefi "yayınla" diyecek (önce sunucu güncellenecek). Sahip onayı (27.12): "webden de çıkaralım bu arada TAPINAK ı".
Ayrı dal (`rod-tapinak`, güncel origin/main'den) ve ayrı worktree. arc-implement + arc-check.

- Paket: `~/projects/rod-web-tapinak/build/release/rideordie-play-f0fec2b1.zip`, sha256 `a2fd12e72c0e5b211335d982bf2093cf0fc06b358fd3efefa5e9b0a7a78421b8`. Dosyalar KÖKTE (canlıdaki eski zip'te `rideordie-play/` alt klasörü vardı; hedef yolu doğrula). Geri dönüş: canlıdaki `6f9d8035` paketi.
- `portal/games.json`: "dört harita" cümlesi TR+EN üç harita olsun (PARK, ÇÖL, BUZUL / PARK, DESERT, FROZEN DAM) + üretilen sayfalar. Tanıtım klibine DOKUNMA.
- games.json shell: `"game_exit": true, "confirm_exit": true` paketle AYNI commit/yayında.
- Çıkış standardı `docs/web-cikis-dugmesi-standardi.md` §6, sitenin payı: site ×/ev gizli, Android Geri soruyor, gerçek geri, tam ekran maddesi 8. Paket kanıtı `~/projects/rod-web-tapinak/docs/evidence/t385/` (Codex denetimi onlarda).
- Denemeye (pr-stage) koy ve kapıyı koş (masaüstü üç görünüm + §6/5 görünümleri), 1–2 dk'lık parçalar, aynı anda tek ağır iş, tarayıcıyı kapat. Deneme sunucusu çevrimiçi oynamaya bağlanamıyorsa UNKNOWN yaz; canlı oyun sunucularına dokunma.
- Rapor: hazırlık commit'i, geri dönüş komutu, deneme adresi, kapı tablosu, yayını DURDURAN UNKNOWN'lar ve §6'daki dayanağı.

## Durum (27 Ara, T166 sonu)
- Dal `rod-tapinak` `fe640eae`, denemede `f0fec2b1`: kapıda FAIL (ÇIKIŞ logoya biniyor; maçta/dikeye çevirince sormadan kapatıyor; rapor izni kutusu 667×320 ve 844×340'ta kesik/taşık). main/canlı yok.
- `b03ec18e` (sha256 `8984432f56fc83e17d8265afd91e710a9377843cca6c7f48815a22dbdfb8c56b`) çıkmış, ölçülmedi; RoD şefinden iş gelince denemeye + kapı.
- Şef okuması: §6/8 gerçek Android ölçümü yayın şartı (kanıtsız canlı yok); §6/7 iPhone UNKNOWN durdurmaz. Sonrası: site denetçisi, "yayınla", canlıda çevrimiçi maç kontrolü.
- Kanıt `/storage/emulated/0/Download/rod-yayin/f0fec2b1/`, betik `docs/araclar/rod-kapi/`; geri dönüş komutu T166 raporunda (site revert `fe640eae` + 6f9d8035 paketinin `portal/rod_play_install.py` ile geri kurulumu).

## Ek (27 Ara, T395) — düzeltilmiş paket
- `~/projects/rod-web-tapinak/build/release/rideordie-play-26a70db2.zip`, sha256 `aec0f7a9636d3f6d694d8878e705bee7b6312308ca4f0b39b6d42af4a0e42212`. `f0fec2b1` ve `b03ec18e` KULLANILMAZ. Oyun kanıtı `docs/evidence/t392`, `t393`.
- Oyun sunucusu 15:37'de güncellendi ve doğrulandı (RoD şefi). Yine de canlıya ALMA: "yayınla" beklenecek, main'e dokunma.
- Aynı dalda (`rod-tapinak`, güncel origin/main üstünde) paketi denemeye koy, kapıyı yeniden koştur (önceki FAIL'ler: logo, maçta/çevirmede soru, rapor izni kutusu).
- §6 madde 8: gerçek telefonda Opera + Chrome, deneme adresinde (30 sn oyun → `document.fullscreenElement`; uygulama değiştirip dönme; Android Geri). `mw`'den önce `mwlock al`, sonra `mwlock birak`; açtığın sekmeyi kapat.

## Ek (27 Ara, T398) — güncel aday
- `~/projects/rod-web-tapinak/build/release/rideordie-play-1420e7e5.zip`, sha256 `5fc5e1844c4cb5d30b14e6ea3c55d55823b2329fbbee39c1d095a0463a02ed1c` (dosyadan doğrulandı). `26a70db2` ve eskileri KULLANILMAZ. Kanıt `docs/evidence/t392`, `t393`, `t396`.
- T395 adımları aynen (deneme, kapı, §6/8 Opera+Chrome, mwlock). Canlıya ve main'e dokunma. Ayrıca bak: izin kutusu yazısı ≥12 px; portal resume maçı sürdürüyor.
- Başlamadan `job ls`: başka ağır iş (RoD'un kendi ölçümü) koşuyorsa bitmesini bekle.

## Ek (27 Ara, T400)
`1420e7e5` ölçümü durduruldu (site resume oyuncunun duraklatmasını kaldırabiliyor). Sonraki paketin adı+sha256 RoD şefinden gelecek; fark yalnız bu olacak.

## Ek (27 Ara, T401) — SON PAKET (Codex paket denetimi PASS)
- `~/projects/rod-web-tapinak/build/release/rideordie-play-334e74cc.zip`, sha256 `42952fba897bcdbfe8299a1017d8b476f7c87e891a009e4b2a1c75d001e6ed64` (dosyadan doğrulandı), commit `334e74cc`. Öncekiler KULLANILMAZ. Kanıt `docs/evidence/t392`, `t393`, `t396`, `t399`.
- Dal `rod-tapinak` (worktree `~/projects/zepleron-website-rodt`, hazırlık `fe640eae`, güncel origin/main üstünde): denemeye koy, kapıyı baştan koştur, §6/8 Opera+Chrome gerçek telefon (mwlock). Ek bak: izin kutusu yazısı ≥12 px; portal resume maçı sürdürüyor ama oyuncunun kendi duraklatmasını KALDIRMIYOR.
- Canlıya ve main'e dokunma. Sonra site denetçisi (şef verir).

## Durum (27 Ara, denetim bitti)
- Site denetçi VERDICT PASS `fe640eae` + paket `334e74cc` (sha256 `42952fba…6ed64`). "yayınla" bekliyor.
- Yayın sırası: eski zip `rideordie-play-6f9d8035.zip` (sha256 `286caf2198815a89…`) sunucuya konsun → ÖNCE paket, SONRA site. Geri alma: ÖNCE site (`git revert --no-edit fe640eae && git push origin main`, `ssh web /usr/local/bin/zepleron-autopull.sh`), SONRA eski ZİP'ten `portal/rod_play_install.py <açılan> --dest /var/www/zepleron/site/rideordie/play`. `--prev` kopyasından geri kurulum ÇALIŞMIYOR (README.md, nginx.conf.example eksik). Sunucu adımları sunucuda denenmedi.
- Canlıda hemen sonra: çevrimiçi maç, oynama kontrolü. Sonraki paket için: yükseklik <300 px'te ÇIKIŞ FÜZE'ye biniyor (Opera tam ekran düşünce); geri sayım "PARK"a değiyor.

## YAYIN (27 Ara, T402) — sahip onayı: "evet yayınla zaten mobilde oyun yayınlanmadı"
Kapsam YALNIZ: paket `334e74cc` (sha256 `42952fba897bcdbfe8299a1017d8b476f7c87e891a009e4b2a1c75d001e6ed64`) + site `fe640eae`. Patlama efekti ve mağaza yayını İZİN DIŞI. Tanıtım klibine dokunma.
1. ÖNCE `~/projects/ride-or-die/build/release/rideordie-play-6f9d8035.zip` (sha256 `286caf21…`) sunucuya; sha ve açılabilirlik doğrulanır, geri kurulum komutu hazır. O olmadan yayın yok.
2. origin/main `fe640eae` tabanından ilerlediyse: yalnız DURUM/ilgisiz değilse DUR ve bildir (rebase → denetçi delta). Paket ve `fe640eae` AYNI yayında; önce paket, sonra site (arası kısa).
3. CANLIDA: TR+EN sayfa açılıyor, metin üç harita; menüde TAPINAK yok; kayıtlı seçimi TAPINAK olan PARK'ta açılıyor; ÇEVRİMİÇİ bir maç başlıyor; çıkış düğmesi çalışıyor, site ×/ev çakışmıyor; konsol hatası 0; canlı damga 334e74cc.
4. Ciddi sorun: hemen geri al (önce site, sonra eski paket), bildir.
Sunucuda `docker logs --tail` YASAK. Bitince açtığın sekme/süreçleri kapat.

## Durum (27 Ara 18:04) CANLIDA
334e74cc + fe640eae (+DURUM 808e8105). Canlı kontrol PASS (başsız; çevrimiçi maç botlarla başladı). Açık: gerçek telefonda canlı adres, iPhone/iPad, gerçek rakiple maç. Geri dönüş (önce site): `git revert --no-edit fe640eae && git push origin main && ssh web /usr/local/bin/zepleron-autopull.sh`; sonra `ssh web` ile `portal/rod_play_install.py /root/rod-t402/6f9d8035 --dest /var/www/zepleron/site/rideordie/play`. Kanıt /storage/emulated/0/Download/rod-yayin/canli-334e74cc/.
