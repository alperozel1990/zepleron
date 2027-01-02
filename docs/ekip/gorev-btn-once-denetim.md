# Denetim (kısa, yalnız fark): BTN sayfası D&D'siz (T305)
Aday `fefb993b`, dal `btn-once`, taban canlı main `808e8105`, worktree ~/projects/zepleron-website-btnonce. Salt okunur; tarayıcı koşusu gerekmez (aynı sayfa `ae42351d` olarak PASS aldı, kanıtı orada).
Kendin doğrula, benim sözüme güvenme:
1. `git diff --name-only 808e8105 fefb993b`: portal/build.py, games.json, karar.css, 18 BTN karesi, HTML. Hiçbir oyun paketi değişmemiş; BTN paketi (aba078a) aynı.
2. D&D sızıntısı yok: 0e7febe8 / yeni D&D metni, kareleri, videoları, GAME_EXIT_WAITING değişikliği yok. D&D sayfalarında yalnız BTN tanıtım cümlesi değişmiş olmalı.
3. BTN TR+EN sayfası: `ae42351d`'ye göre fark yalnız D&D kartı (tanıtım cümlesi, önizleme karmaları). EN'de raise/fold yok. Play bağlantısı com.zepleron.buynumbers + utm.
4. Öbür sayfalarda BTN tanıtım cümlesi dışında fark yok.
5. `python3 portal/build.py` geçici kopyada aynı çıktıyı üretiyor (çalışma klasörünü kirletme).
Rapor en çok 6 satır; son satır VERDICT: PASS ya da VERDICT: FAIL.
