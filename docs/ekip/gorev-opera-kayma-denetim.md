# Denetim (kısa, yalnız fark): Opera yatay kayma düzeltmesi (T193). Salt okunur; tarayıcı koşusu ve telefon kullanımı yok.
Aday `86036ca3` (dal `opera-kayma`), ebeveyn canlı main `6c431195`. Repo: ~/projects/zepleron-website.
İş emri: ~/projects/zepleron/docs/gorev-opera-kayma.md. Kanıt: ~/projects/zepleron/docs/kanit/opera-kayma/ (dene.jsonl, görüntüler, dene.py).
1. Fark 56 dosya mı: `site/assets/portal/portal.js` (+12), `portal/test_oyun_kopru.py` (+16), 54 sayfada yalnız `portal.js?v=` damgası? Damga yeni portal.js içeriğiyle tutarlı mı (build.py nasıl hesaplıyorsa)?
2. portal.js bloğunu oku. Bak: `history.replaceState(history.state, '')` adresi, kayıt sayısını ve Geri/popstate akışını (tam ekrandan çıkış, oyundan çıkış) bozabilir mi; her resize'da sonsuz döngüye girebilir mi; tam ekranda ekran klavyesi açılınca (visualViewport küçülür) zararı var mı; `visualViewport` olmayan tarayıcıda hata verir mi; masaüstü ve iPhone'da etkisi ne?
3. Rapordaki sayılar dene.jsonl ile tutuyor mu: düzeltmeyle Opera yatay merdiven 0/20 (3 takılma, hepsi <0,5 sn'de düzelmiş), tekrota 0/29; Chrome yatay 0/5; dikey Opera 0/5, Chrome 0/5? Görüntülerden en az ikisini AÇ. Sayıları kayıttan kendin çıkar; tutmayan ya da kayıtta olmayan varsa yaz.
4. Yeni test gerçekten düzeltmeyi sınıyor mu (kod okuyarak)?
5. Geri dönüş: `git revert --no-edit 86036ca3` geçici kopyada ağacı `6c431195` ile aynı yapıyor mu?
Bilinen UNKNOWN (tek başına ret değil): Capy Knots ve diğer oyunlar düzeltmeyle ayrıca ölçülmedi; uygulama değiştirip dönme telefonda denenmedi; iPhone/iPad.
Rapor ≤10 satır; son satır VERDICT: PASS / FAIL.
