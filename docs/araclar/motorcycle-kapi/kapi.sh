#!/data/data/com.termux/files/usr/bin/bash
# kapi.sh <liste adı> "<bölüm|- görünüm dil>" ...  → her koşu ortak ağır iş kilidini ayrı alır (aynı anda tek Chromium)
cd "$(dirname "$0")" || exit 2
K=${K:-/storage/emulated/0/Download/motorcycle-yayin/8bb9b70}; AD=$1; shift; mkdir -p "$K"
export QA=${QA:-$HOME/projects/motorcycle/build/aday-qa/game.js}
for x in "$@"; do set -- $x; B=${1/-/}
 for d in 1 2 3; do   # tam ekran tarayıcıda düşerse en çok 3 deneme
  BOLUM=$B flock -w 3600 ~/.cache/moto-agir.lock timeout 260 python3 olc.py "$2" "$3" "$K" > "$K/log-$2-$3${B:+-$B}.txt" 2>&1
  tail -1 "$K/log-$2-$3${B:+-$B}.txt" | tee -a "$K/ozet-$AD.txt"
  grep -q 'TAM EKRAN DÜŞTÜ' "$K/log-$2-$3${B:+-$B}.txt" || break; done; done
echo "BITTI $AD" | tee -a "$K/ozet-$AD.txt"
