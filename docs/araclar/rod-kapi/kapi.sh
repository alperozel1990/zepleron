#!/data/data/com.termux/files/usr/bin/bash
# kapi.sh "<bölüm|-> <görünüm> <dil>" ... : sırayla, aynı anda tek Chromium; tam ekran düşerse 3 deneme
cd "$(dirname "$0")" || exit 2; K=${K:-/storage/emulated/0/Download/rod-yayin/643ea7df}; mkdir -p "$K"
for x in "$@"; do set -- $x; B=${1/-/}; L="$K/log-$2-$3${B:+-$B}.txt"
 for d in 1 2 3; do BOLUM=$B flock -w 1800 ~/.cache/moto-agir.lock flock -w 1800 ~/projects/puzzle-1/.tmp/agir.lock timeout 290 python3 olc.py "$2" "$3" "$K" > "$L" 2>&1
  tail -1 "$L" | tee -a "$K/ozet.txt"; grep -q 'TAM EKRAN DÜŞTÜ' "$L" || break; done; done
echo BITTI | tee -a "$K/ozet.txt"
