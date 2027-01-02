#!/data/data/com.termux/files/usr/bin/bash
# tel-gec.sh <etiket> <paket> <tapx> <tapy> <no...> : Kokpit'e geç, 7 sn, dön; durumu yaz
D=/storage/emulated/0/Download/telefon-30ara; e=$1 p=$2 x=$3 y=$4; shift 4
durum(){ local s t; s=$(mw status); t=$(mw tree 2>&1); bar=$(grep -c 'id=url_bar\|id=url_field' <<<"$t"); cok=$(grep -ciE 'Hay aksi|Eyvah|Aw, Snap|yeniden yükle|çöktü|crash' <<<"$t"); oy=$(grep -oE 'TextView "[0-9]+"|Deste [0-9]+|YENİ RUN|DEVAM[A-Z ]*|"Duraklat[^"]*"' <<<"$t" | tr '\n' ' '); btn=$(grep -E 'Button' <<<"$t" | grep -oE '"[^"]+"' | tr '\n' ' ' | cut -c1-160); echo "$(cut -d· -f2,3 <<<"$s")| adres çubuğu:$bar çökme:$cok | $oy| $btn"; }
for n in "$@"; do
 mwlock tazele >/dev/null; mw status | grep -q "$p" || { echo "$n: ön plan beklenmedik: $(mw status)" | tee -a $D/sonuc.md; exit 2; }
 mw open local.kokpit >/dev/null; sleep 7; f=$(free -m | awk 'NR==2{print $7}'); mw open "$p" >/dev/null; sleep 4
 a=$(durum); mw shot $D/$e-gec$n-donus.jpg --scale 0.4 >/dev/null; mw tap $x $y >/dev/null; sleep 3; b=$(durum); mw shot $D/$e-gec$n-dokunus.jpg --scale 0.4 >/dev/null
 { echo "- $(date +%T) geçiş $n (boş bellek $f MB)"; echo "  - dönünce: $a"; echo "  - ilk dokunuştan sonra: $b"; } | tee -a $D/sonuc.md
done
