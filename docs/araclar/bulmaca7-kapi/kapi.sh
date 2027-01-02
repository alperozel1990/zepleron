#!/data/data/com.termux/files/usr/bin/bash
# kapi.sh [olc.py seçenekleri]: iş bitene kadar ~1 dk'lık parçalar; her parça ortak ağır iş kilidini ayrı alır (aynı anda tek Chromium).
# Kesilirse aynı komut kaldığı yerden sürer. Ortam: ADRES, K. Özet: $K/ozet.txt, geçmeyenler: $K/gecmeyen.txt
cd "$(dirname "$0")" || exit 2
export K=${K:-/storage/emulated/0/Download/bulmaca7-yayin}; mkdir -p "$K"; bos=0
while :; do
  flock -w 3600 ~/projects/puzzle-1/.tmp/agir.lock flock -w 3600 ~/.cache/moto-agir.lock timeout -k 5 170 python3 olc.py "$@" 2>&1 | tee -a "$K/ozet.txt"; r=${PIPESTATUS[0]}
  case $r in 0|1) break;; 3) bos=0;; *) bos=$((bos+1)); [ $bos -ge 3 ] && break;; esac
  sleep 2
done
echo "BITTI çıkış $r" | tee -a "$K/ozet.txt"; exit "$r"
