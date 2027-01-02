# Denetim (kısa, yalnız fark): D&D 2.0.2 yeni taban üstünde (T302). Salt okunur, tarayıcı koşusu yok.
Aday `df7c4d74` (dal `dd-202-yayin-2`, worktree ~/projects/zepleron-website-dd), ilk ebeveyn canlı main `fefb993b`, ikinci `6eb58a6d` (PASS almıştın).
1. `git diff --name-only fefb993b df7c4d74`: yalnız D&D (paket 0e7febe8, sayfa, 6 kare, 2 video), onun başka sayfalardaki tanıtım cümlesi/karmaları, `GAME_EXIT_WAITING`. BTN sayfasının içeriği korunmuş.
2. Ağaç, PASS verdiğin `ae42351d` ile aynı mı (`git diff --stat ae42351d df7c4d74` boş)?
3. Paket zip'le aynı: `/storage/emulated/0/Download/dd2-web-2.0.2-0e7febe8.zip`, game.js `fff10ee6…`.
4. Bulmaca commit'i yok. `git revert -m 1 df7c4d74` geçici kopyada denenince ağaç `fefb993b` ile aynı.
5. Telefon ölçümü: `/storage/emulated/0/Download/telefon-30ara/sonuc.md` ve görüntüleri (yazılıyor olabilir). Şart: Chrome tablosu + Opera uygulama değiştirme. Görüntülerden birkaçını AÇ; sonuç kanıtla tutuyor mu? Chrome'da eksik madde varsa UNKNOWN = PASS verme, hangisi olduğunu yaz.
Rapor ≤8 satır; son satır VERDICT: PASS / FAIL.
