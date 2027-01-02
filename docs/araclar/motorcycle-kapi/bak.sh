#!/data/data/com.termux/files/usr/bin/bash
# bak.sh <liste adı> [en çok sn]: yeni sonuç gelene kadar bekler, özet + hata satırlarını basar
cd "${K:-/storage/emulated/0/Download/motorcycle-yayin/8bb9b70}"; f=ozet-$1.txt; n=$(cat .gor-$1 2>/dev/null || echo 0); t=$((SECONDS+${2:-55}))
while [ $SECONDS -lt $t ]; do m=$(cat $f 2>/dev/null | wc -l); [ $m -gt $n ] && break; sleep 2; done
m=$(cat $f 2>/dev/null | wc -l); [ $m -gt $n ] && sed -n "$((n+1)),${m}p" $f; echo $m > .gor-$1
find . -name 'log-*.txt' -mmin -3 | xargs -r grep -HE '^(FAIL|UNK|Trace)|Error' | cut -c1-600
echo "[$(date +%T)] kilitte: $(ps -A -o args | grep -E 'node docs/kanit|python3 olc.py' | grep -vE 'grep|flock|timeout' | head -2 | cut -c1-70)"
