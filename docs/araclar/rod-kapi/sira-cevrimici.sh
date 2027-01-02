#!/data/data/com.termux/files/usr/bin/bash
# 643ea7df çevrimiçi, 2. tur: oda → telefon hızlı maç → masaüstü sonuç → canlı 106488e0. Kod 9 = yanlış sunucu, 8 = bağlantı döngüsü: dizi durur.
cd "$(dirname "$0")"; K=/storage/emulated/0/Download/rod-yayin/643ea7df/cevrimici; export CANLI=1 DUSUK=1
r(){ L=$K/$1; shift; flock -w 900 ~/.cache/moto-agir.lock flock -w 900 ~/projects/puzzle-1/.tmp/agir.lock timeout 840 "$@" > $L 2>&1; c=$?; echo "$(date +%T) $(basename $L) kod $c · $(tail -1 $L)" | tee -a $K/ozet.txt; case $c in 8|9) echo "DURDU kod $c" | tee -a $K/ozet.txt; exit $c;; esac; sleep 3; }
r log-oda.txt python3 oda_stage.py $K
BOLUM=canli ADRES=https://zepleron.com r canli/log-canli-106488e0.txt python3 olc.py tamekran-1366x768 tr $K/canli
BOLUM=cevrimici r log-844x390-hizli.txt python3 olc.py tel-844x390 tr $K
TEKMAC=1 BOLUM=cevrimici r log-1003x564-hizli-2.txt python3 olc.py sahne-1366x768 tr $K
echo BITTI | tee -a $K/ozet.txt
