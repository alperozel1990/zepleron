# İş emri: Opera yatayda sahne 62 px aşağı kayıyor (T192 bulgusu, 30 Ara) — neden + dal; main'e ALMA
Belirti: gerçek telefon, Opera, yatay, "Oyna" ile tam ekran: bazı açılışlarda sahne 62 cihaz px aşağıda, üstte site zemini, altta düğmeler kesik. merdiven 2/10, tekrota 4/10, canlı Capy Knots 1/10. 5 sn ve bir dokunuş düzeltmiyor. Chrome'da görülmedi. Kanıt: `/storage/emulated/0/Download/telefon-30ara/bulmaca/kayma/` (`kayma.jsonl`), ölçüm betiği T192'nin sahibinde ("Zepleron masaüstü layout").
Oku: `site/assets/portal/portal.js` 940–1000 (tam ekran), `portal.css` 465–480 (`.is-full .stage__frame`: fixed, inset 0, 100dvh). `diagnose` skill'i + arc-implement.
1. Kayma anında ölç (stage'de geçici ekran yazısıyla, depoya girmez): innerHeight, visualViewport.offsetTop/height, scrollY, çerçevenin getBoundingClientRect'i, `100dvh` karşılığı. Site mi Opera mı, kanıtla.
2. Site tarafında en küçük düzeltme (ör. fullscreenchange/resize sonrası konumu yeniden kurma). Tarayıcı adına bakan özel yama son çare.
3. Kanıt: aynı betikle Opera merdiven ×20 ve tekrota ×20 kayma 0; Chrome ×5 ve dikey ×5 bozulmamış. `test_oyun_kopru.py` ve `test_ust_cubuk.py` geçer.
Bütçe: 2 düzeltme denemesi sonuç vermezse dur, bulguyla raporla. Telefon: `mwlock`, ağır iş kilidi, sahip kullanıyorsa bekle. Canlıya/main'e dokunma.

## YAYINDA (30 Ara 2026)
main `86036ca3` (önceki `6c431195`), denetçi PASS. Canlıda 54 sayfa + portal.js dalla aynı. Canlı tarayıcı denemesi (915×412, başsız Chromium, takılan çubuk taklit): merdiven, tekrota, capyknots, dicedecks, buynumbers açıldı; tek çağrı, geçmiş aynı, Geri çalışıyor. Betik `~/.cache/gops/canli/opera_canli.mjs`; BTN yüklenirken geçmiş uzunluğu değişebiliyor, düzeltmeden bağımsız.
Denetçi notu: takılmada görünen kayma ~0,7 sn'ye kadar sürebilir (200 ms bekleme dahil).
UNKNOWN: canlı sürüm gerçek Opera'da yeniden ölçülmedi (stage'de ölçüldü); diğer oyunlar; uygulama değiştirip dönme; iPhone/iPad.
Geri alma: `git revert --no-edit 86036ca3 && git push origin main && ssh web /usr/local/bin/zepleron-autopull.sh`. Bulmacaları geri almadan ÖNCE bu geri alınır.
