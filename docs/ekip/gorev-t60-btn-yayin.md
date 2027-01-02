# T60 — BTN web paketi + sekmeler üst orta YAYINI (sahip onaylı, BTN şefi "YAYINLA" verdi)

Repo: zepleron-website (canlı site; main = canlı). Önceki yayınlardaki yöntemin aynısı.

1. btn-sekmeler-ust-orta (4fc90a6, Site denetçi PASS) dalını main'in GÜNCEL ucuna al (rebase/merge; main değiştiyse yeniden doğrula).
2. Paket kaynağı: ~/projects/buynumbers/build/web-vc93/buynumbers/play/ (release-vc93@aba078a, sürüm satırı aba078a-20261211). Önce game.js sha256'sını STAGE'deki ile karşılaştır (stage game.js sha256 e1d69e85…); eşit değilse DUR ve bildir.
3. Paketi site/buynumbers/play/ altına koy (yalnız o klasör + dal değişiklikleri), commit, main'e push.
4. Canlı doğrulama (zepleron.com/buynumbers/play/): canlı game.js sha256 = paket; 915x412 VE 412x915: menü + masa (VS BOTS kurulum/maç); şerit boş, sekmeler üst orta, logoya/kutuya binmiyor; sürüm satırı aba078a-20261211; konsol hatası yok. Ekran görüntülerini docs/kanit/t60/ altına koy.
5. docs/DURUM.md'ye tek satır: main sha, geri alma komutu (git revert ... && git push origin main).
6. Rapor: tek satır sonuç + ekran görüntüsü yolları + geri alma komutu. Sır yazma. Bitmediyse "DURUM: DEVAM (...)" yaz.
