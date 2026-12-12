# Aşama 2b (Discord) birleşim notu — profil-a1-zp stage notu 9'un DÜZELTMESİ (güvenlik uzmanı, 2026-12-08)

profil-a1-zp 69b5527'deki `portal/server/profil_a1_stage_notlari.md` madde 9 "bilet geçerliyse dc_ serbest, değilse ret (A1 beyaz listesine düş)" diyor — YANLIŞ.
Doğrusu: origin/zp-guvenlik (2b) kancaları (zpBeforeAuthCustom / zpBeforeLinkCustom, zp.js:250-265, kayıt 2211-2212) daha sıkı: her custom giriş/bağlamada bilet ZORUNLU,
kimliği sunucu `dc_<id>` olarak kendisi koyar; istemci custom id seçemez. Birleşimde:
- 2b kancaları OLDUĞU GİBİ alınır, A1'in `zpCustomKontrol`'ü kaldırılır (biletsiz yola beyaz listeyle geri düşülmez).
- goja: aynı adlı üst düzey fonksiyonların sonuncusu sessizce geçerli olur, kanca ikinci kez kaydedilirse öncekini ezer → hangisinin kaldığı açıkça seçilmeli.
- Birleşim testleri: biletsiz custom girişi → ret; biletsiz `dc_` girişi → ret.
- Discord bağ sayımı: 2b `zpLinked` (customId `dc_`) ya da A1 `profil/bag` — biri seçilir, ikisi de güvenli.
- Yan etki: A1 kurallarıyla stage'de açılmış biletsiz custom id hesaplar 2b sonrası giriş yapamaz (canlıda yok).
2b'nin ilk commit'inde stage notu 9 bu metinle düzeltilecek.
