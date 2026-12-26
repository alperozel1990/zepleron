# Denetim: zp-silme 5d52d267 (taban eb001184)

Salt okunur, test koşarak; stage/canlı sunucuya bağlanma. Codex servisine bağlanamıyor, bu yüzden sende.
Hazır kopya: `~/projects/.zw-rev-zp`. Fark: `~/projects/zepleron/.argon/zpsil.diff`. İş emri: `~/projects/zepleron/docs/gorev-zp-silme.md`.

Kendi betiğinle dene:
1. Sıra değişti: ad/kod/sayaç temizliği artık hesap silindikten SONRA. Her adımda hata enjekte et: kimlik kalıcı olarak kalabiliyor mu, onarım gerçekten çalışıyor mu, yarım silinen kişi yeniden deneyebiliyor mu (oturumu geçersizken).
2. Yanlış silme: temizlik, yaşayan bir hesabın adını, kodunu ya da sayacını silebilir mi? Hesap yoklaması hata verince (DB hatası) "hesap yok" sayılıyor mu? Eşzamanlı ad alma/değiştirme ile yarış; sürümlü silme.
3. Boş `uid`: hiçbir yolda eşleşme, ad 30 gün kapalı, sonra alınabilir; 90 gün kuralı ve dönen oyuncu.
4. Kötüye kullanım: sil-yeniden aç ile sınırların aşılması; temizliğin istemciden tetiklenerek yük bindirmesi; `zp_pyolu_supur`u kim çağırabiliyor.
5. İş emrinde olmayan iki ek (rl/zp_kod temizliği, dönen oyuncuya adın yeniden ayrılması) gerekli ve güvenli mi.
6. SQL sorguları: indeks/tam tarama riski, parametreleme, silme çağrısının süresi.
Testler: profil, zp, pyolu, skor, avatar (+ Dice & Decks) sayılarını yeniden koş; build/zp.js sha256 c62d81a9…0ea6 mı.

Rapor: `~/projects/zepleron/docs/zp-silme-denetim-1.md`; bana kısa özet, son satır VERDICT.
