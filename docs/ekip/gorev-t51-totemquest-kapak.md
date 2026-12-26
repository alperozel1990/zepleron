# T51 — Totem Quest kapağı (dal totemquest-hazirlik, main'e DEĞİL)
Çalışma ağacı: ~/projects/zepleron-website-tq (dal totemquest-hazirlik, 1169fb8). Kaynak: ~/projects/totem-quest/qa/kapak/totemquest-kapak-1200x800.webp (+ .png), 3:2.
1. Geçici kapakları (site/assets altında totemquest-{256,384,512}.webp, -wide.webp, -wide-640.webp; sizin build.py'nin beklediği boyut/oran neyse ona) bu kapaktan üret: kare kart küçük resimleri için orta kırpma (konu kaybolmuyorsa, yoksa kenar boşlukla), geniş olanlar 3:2'den. Kırpmayı gözle kontrol et (görüntüyü aç), yazı/totem kesilmesin.
2. Build + nginx_check geçsin; oyun sayfası ve ana sayfa kartı OG/JSON-LD görselleri yeni dosyaya işaret etsin; boyutlar (KB) makul.
3. Commit + push yalnız dal totemquest-hazirlik. Main'e ALMA. Rapor: sha, dosya boyutları, önizleme yolu (/storage/emulated/0/Download/ altına kart önizlemesi).
