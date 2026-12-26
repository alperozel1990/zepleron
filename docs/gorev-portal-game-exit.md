# Görev: games.json shell.game_exit + portal mesajları (2026-12-23)
Sözleşme: ~/projects/zepleron/docs/portal-oyun-mesaj-sozlesmesi.md. Repo zepleron-website, origin/main'den dal `portal-game-exit`. main'e ALMA, yayın YOK.
1. build.py: `shell.game_exit` (true/false doğrulaması, `confirm_exit:true` şartı); sayfaya yalnız bu oyunlarda yüklenen küçük betik (cikis.js kalıbı).
2. `ready` gelince .stage__tabs telefon kabuğunda VE masaüstü tam ekranda gizlenir; oyun kapanınca durum sıfırlanır, sonraki açılışta yeniden `ready` beklenir.
3. `close`, `fullscreen`, `init`, `mode`, `pause/resume`; origin + source denetimi.
4. Ayarı olmayan oyunların üretilmiş sayfaları bayt bayt aynı kalır (build farkıyla kanıtla).
5. Test: sahte oyun sayfasıyla (site klasörüne girmez) headless: ready yok → sekmeler durur; ready → gizli; close; fullscreen gir/çık; Geri → soru; yanlış origin/source → yok sayılır; 915x412, 412x915, 820x1180, 1180x820, 1366x768.
6. capyknots kaydını EKLEME (paket yok). Rapor: hash + test çıktısı + gerçek cihazda denenmesi gerekenler.
