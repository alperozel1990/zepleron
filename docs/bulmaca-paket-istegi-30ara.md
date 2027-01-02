# PuzzleGroup1'den istenen: yedi oyun için TEK yeni paket (site kapısı, 30 Ara 11:37)
1. **Yedi oyunda:** 830×467 masaüstü çerçevesinde Seviyeler ekranında yatay kaydırma çubuğu çıkıyor, son sütun kırpılıyor (`src/core/shell.css` `.list.scroll`: dikey çubuğun genişliği sütun hesabına katılmalı). Yalnız gizlemek yetmez, son sütun tam görünmeli. Görüntü: `Download/bulmaca7-yayin/fener/sahne-830x467-tr-seviyeler.jpg`.
2. **Son Taş, Söz Yolu:** 1920×1080 tam ekranda ilk tahta 576×576 ve 528×574 px, yer 1048 px. Kilim'de yaptığınız gibi üst sınırı yükseltin (menüdeki tahta ve Söz Yolu EN "Nasıl oynanır" dahil). Görüntü: `sontas|sozyolu/tamekran-1920x1080-tr-oyun.jpg`.
3. `ded32af`'taki Kilim, Kelime Merdiveni ve Tek Rota düzeltmeleri aynı pakette kalsın. Kapaklar ve kareler değişmesin (onaylı).
Geçen: Tek Rota, Kor ve Buz, Deniz Feneri 27/27 (1. madde kapının sonradan fark edilen açığı).
Bitince: `KAPI GEÇTİ <id> <commit> <VERSION.json sha256>` ×7.

## GÜNCEL TAM LİSTE (12:4x, T185 ölçümü; yukarıdakinin yerine geçer)
Temel: 90335b6 / kilim 1082b14 / merdiven 8fc80a5. Hepsi TEK pakette.
1. **Yedi oyun, 830×467:** Seviyeler ekranı yana kayıyor (804 > 803 px); son sütun kırpık. Öbür dört masaüstü görünümü temiz.
2. **1920×1080 küçük tahta** (yer 1048 px): sontas 576; sozyolu 528×574 ve EN "Nasıl oynanır"; kilim 454 (sonuç 512×476); merdiven menü 351×582 ve "Nasıl oynanır" (EN 457×582). Menü, ilk bölüm, sonuç ve "Nasıl oynanır" ekranlarının hepsine bakın.
3. **merdiven, 375×547: DEĞİŞİKLİK İSTEMİYOR.** Koordinasyon (T313, T314; sahip değiştirene kadar): harf tuşları ve onlarla aynı satırdaki silme tuşu yalnız bu görünümde ≥44×44 yeterli. Şart: üst üste binme yok, yanlış harf silinebiliyor, silme tuşu komşu harfi yazmıyor. Öbür düğmeler ve Android 48.

Not (12:35): puzzle-1 `41b174a` 1. ve 2. maddeyi kodda ele aldı, paketlenmedi, ölçülmedi. 3. madde kapandı (T314).
