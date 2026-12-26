# T256 — Web oyun sayfalarında dil bilgisi yanlış (küçük düzeltme)
Kaynak: Koordinasyon. Canlı https://zepleron.com/en/game/totemquest/ 'Languages: Turkish, English' diyor, yapısal veride inLanguage [tr,en]; oyunda İngilizce arayüz YOK (~/projects/totem-quest/src'de dil desteği yok, menü sabit Türkçe).
Repo: ~/projects/zepleron-website (çalışma ağacı `portal` dalında/başka işlerde olabilir; ayrı worktree aç, güncel origin/main üstünden dal: oyun-dil). Kaynak büyük olasılıkla portal/games.json + portal/build.py (üretilmiş sayfalar elle düzeltilmez, build ile).
1) Totem Quest dil alanı yalnız Türkçe: TR ve EN oyun sayfası + yapısal veri (inLanguage) + aynı alanı gösteren başka yer (liste/kart) varsa o da.
2) Öteki web oyunlarının dil alanını oyunun GERÇEK diliyle karşılaştır: kanıt canlı/paketteki oyun dosyaları (site/<oyun>/play/) ya da oyunun deposu; her oyun için tek satır kanıt (dosya + nasıl anlaşıldı). Yanlış olanı aynı düzeltmeye kat; emin olamadığını değiştirme, yaz.
3) arc-implement ile uygula, sonunda arc-check (manifest yoksa NOT_RUN yaz). Build + mevcut testler/nginx_check. Dalda commit + push.
YAPMA: main'e alma (ayrı denetçi PASS bekler), hukuki metin, reklam, hesap, sunucu/nginx değişikliği. Disk %96 dolu: büyük çıktı/görüntü bırakma, worktree'yi iş bitince kaldırma (denetçi ve yayın kullanacak) ama ölçüm yapma.
Rapor kısa: dal+commit, değişen dosyalar, oyun başına dil tablosu. Son satır: DURUM: BİTTİ / ENGEL.
