# zp — sonraki işe notlar
- (23 Ara, studio-ops stage) `zpLimitKalici`: aynı IP'den EŞZAMANLI isteklerde 503 dönebiliyor (6 paralelde 66 istekte 1; canlıda da var). Neden: rl/<scope> tek nesnede sürüm yarışı, yeniden deneme bitince kapalı başarısız. Ortak IP'li (mobil operatör, okul) oyuncular görebilir. Fikir: yeniden deneme sayısı + küçük rastgele bekleme; fail-closed ilkesi KALIR. Eşzamanlı istek testi.
- zpAdEskiTemizle: socNameKey ile karşılaştırma (8 Ara).
- Profil sıfırlaması sonrası temizlik düşerse yeniden denenmiyor; profil okuma hatası testi yok (11 Ara).

## Profil/hesap paneli (23 Ara, telefonda görüldü, canlı)
- Hesap panelinde ad "SiccoBoi", `/profilim/`de "Henüz bir adın yok". Panel hesabın görünen adını, profil sayfası seçilmiş Zepleron adını gösteriyor olabilir (doğrulanmadı). Ziyaretçiye çelişkili; metin ya da kaynak düzeltilmeli.
- Paneldeki oyun süresi dar ekranda "4 sa 2…" diye kesiliyor.

## SDK: hesap değişiminde eski oturum (23 Ara, site uygulayıcı koddan gördü, eskiden de vardı)
- Başka sekmede hesap değişince, süresi dolan jetonun yenilenmesi eski oturumu geri yazabilir. `zepleron-sdk.js` oyunlarca paylaşılıyor; profil-panel'e katılmadı. Ayrı dal, önce tekrar üretilsin.

## zp-silme (23 Ara)
- 5d52d267 PASS (docs/zp-silme-denetim-1.md), 75566775 delta PASS (~/.cache/panel-t/yanit9.txt). Son günlük temizliği + stage notu bekleniyor; sonra studio-ops stage. Taban eb001184 olduğu için zp-silme canlıya çıkarsa oyun listesi sürümünü de içerir; sahibe tek onay olarak sunulabilir.

## 24 Ara: test_zp.mjs main'de 109/112 (ürün hatası değil)
- `ZP_WEB_GAMES = games.json`: liste zp-silme dalında düzeltildi, zp canlıya girip dal main'e alınınca geçmeli.
- `frozen clock … 2020 ms`: süre sınırı testi, yük altındaki telefonda birkaç ms aşıyor.
- `sync: … setName once`: test eski davranışı bekliyor. e63aabc9 (profil-panel, PASS) tarayıcıdaki takma adı sunucuya göndermeyi bilerek kaldırdı; test güncellenecek. zp-silme donuk olduğu için canlıdan SONRA ayrı küçük commit.

## Telefonda tam ekran kendiliğinden kapanıyor (25 Ara, site uygulayıcı, canlı Eşik ölçümü)
- Temiz tarayıcının ilk açılışında tam ekran ~4 sn sonra kapanabiliyor; Capy Knots'ta da aynı (site kabuğu). Oyun sayfa içi görünümde açık kalıyor. Neden bulunamadı; gerçek telefonda UNKNOWN. Sahip Android'de 10 sn bekleyip bakacak; adres çubuğu geri gelirse iş açılır.
- (25 Ara, sonuç) Tam ekran geri getirme canlıda (ce8b9f0e); sahip canlıda denedi: "Denedim olmuş eline sağlık". Tarayıcı ve adımlar belirtilmedi: Chrome Android ayrıca doğrulanmış SAYILMAZ. Düşme nedeni UNKNOWN, takipte.

## 26 Ara: ana sayfa Burn Notice kartı (masaüstü)
"bugün 26 oynanış" yazısı "Çok oyunculu" etiketinin üstüne biniyor (site uygulayıcı, T165 sırasında gördü; Motorcycle yayınıyla ilgisiz). Ayrı küçük iş.
