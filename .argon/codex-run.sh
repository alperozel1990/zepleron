#!/data/data/com.termux/files/usr/bin/bash
# 10 Ara 2026 09:00 (TR) sonra Temiz Claude oturumu incelemesi; sonucu Orkestratör'e yollar.
hedef=0
while [ "$(date +%s)" -lt "$hedef" ]; do sleep 600; done
cd ~/projects/zepleron-website
out=~/projects/zepleron/.argon/claude-review.txt
for i in 1 2 3 4 5 6; do
  aiteam review --diff-file ~/projects/zepleron/.argon/zp-69b5527.diff --author claude --mate claude --focus "$(cat ~/projects/zepleron/.argon/focus.txt)" > "$out" 2>&1
  grep -q '"verdict": "SKIPPED_FAILED"' "$out" || break
  sleep 3600
done
kokpit send "Orkestratör" "Temiz Claude oturumu incelemesi bitti (profil-a1-zp 69b5527, fark 36d2a8a..69b5527 zp.js): sonuç $out — oku, studio-ops'a ilet."
