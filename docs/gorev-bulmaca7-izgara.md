# İş emri: ana sayfa ızgarası 7 yeni oyunla (PuzzleGroup1 T3, 30 Ara) — yalnız dal, main'e/canlıya dokunma
Worktree `~/projects/zepleron-website-bulmaca7`, dal `bulmaca7-web` (`370e1024`). arc-implement + arc-check.
Sorun (PuzzleGroup1 ölçtü): yedi oyun birden konunca son kart (merdiven) tek başına bütün satırı kaplıyor, kapağı kırpılıyor.

1. Yerelde `python3 portal/tools/bulmaca_yerlestir.py` ile 7 paketi koy. **Paketleri ve onların ürettiği sayfaları COMMIT ETME** (kapaklar değişiyor, kapı sürüyor); iş sonunda çalışma klasörünü commit'li hale döndür.
2. Nedeni bul (`portal/build.py` ızgara/döşeme + css). Kök çözüm: son satır kaç kart kalırsa kalsın dolu ya da dengeli, hiçbir kapak kırpılmaz. Tek oyuna özel yama yok. Oyunlar tek tek açılacağı için **1, 2, … 7 yeni oyunla** da doğru olmalı. Yeni oyunsuz (bugünkü) ana sayfa görünümü değişmemeli; değişmesi şartsa yaz.
3. "Yeni" rozeti yalnız ilk ikide: kuralı bul, bilerek mi sınırlı yaz. Kuralı değiştirme, öner.
4. Ölç: TR+EN, 360×800, 412×915, 768×1024, 1180×820, 1366×768, 1920×1080; 7 oyunla hepsi, 1-6 için hesap/DOM ölçümü yeter. Taşma 0, yazı ≥12 px, kapak kırpması 0. Görüntüleri aç.
Ağır koşudan önce `flock ~/projects/puzzle-1/.tmp/agir.lock` + `~/.cache/moto-agir.lock`; yayın işleri (D&D, BTN) önde. Arka planda bekleyici bırakma; tarayıcıyı kapat.
Rapor (kısa): neden, commit, 0-7 oyun tablosu, rozet kuralı, kanıt yolu.

## Ek (30 Ara, T4)
PuzzleGroup1 ölçümü: tek kalan son kart 1319x207; kapak yazısı ve amblem kesiliyor, site adı üstüne biniyor (iki yargıç ret). Görüntü `~/projects/puzzle-1/docs/kanit/site/merdiven-genis-kart.png`. Tercih: tek kalan kart tam satıra yayılmasın. Kategori ızgarası da ana sayfa ızgarası gibi 0-7 oyunla ölçülsün.
