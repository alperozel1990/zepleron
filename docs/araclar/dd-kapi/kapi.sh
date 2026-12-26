#!/usr/bin/env bash
# D&D web kapısı, tek koşu. Kullanım: SURUM=<commit8> [PAKET=<açılmış paket klasörü>] [KOK=<site worktree>] bash kapi.sh <kanıt klasörü>
# PAKET yoksa worktree'deki site/dicedecks/play ölçülür. Önkoşul: DEPO/src aynı commit'te ve build/dd2-web-qa derlenmiş, DEPO/eski = 2.0.1.
# Tek Chromium: adımlar sırayla. Çıkış 0 = hepsi geçti, 1 = FAIL / UNKNOWN / yarım kalan adım var.
set -u; : "${SURUM:?SURUM gerekli}"; export KANIT="${1:?kanıt klasörü}" SURUM; mkdir -p "$KANIT"; KANIT=$(realpath "$KANIT"); D=$(dirname "$(realpath "$0")"); cd "$D"; unset BOS
[ -z "$(ls -A "$KANIT")" ] || { echo "kanıt klasörü boş değil (eski sonuç karışmasın): $KANIT"; exit 1; }
SRC="${DEPO:-$HOME/.cache/panel-t/dd202}/src"; H=$(git -C "$SRC" rev-parse HEAD); case "$H" in "$SURUM"*) ;; *) echo "kaynak $H, beklenen $SURUM"; exit 1;; esac
grep -q "$SURUM" "$SRC"/build/dd2-web-qa/game.js || { echo "QA derlemesi $SURUM değil"; exit 1; }
kotu=0
adim(){ local ad=$1 sn=$2; shift 2; timeout "$sn" python3 kabuk.py "$@" >"$KANIT/$ad.txt" 2>&1; local c=$?; local f; f=$(grep -cE '^(FAIL|UNKNOWN)' "$KANIT/$ad.txt"); local o; o=$(grep -c '^ok' "$KANIT/$ad.txt")
  [ $c = 0 ] && [ "$f" = 0 ] && [ "$o" -gt 0 ] || kotu=1; echo "$ad: ok $o, FAIL/UNKNOWN $f, çıkış $c"; grep -E '^(FAIL|UNKNOWN)' "$KANIT/$ad.txt" | cut -c1-260; }
adim uret 60 uret
for v in ${GORUNUM:-sahne-1003x564 sahne-873x491 sahne-830x467 buyuk-pencere tamekran-1366x768 tamekran-1920x1080 tel-915x412 tel-844x390 tel-844x340 tel-667x320 ipad-1180x820 ipad-1366x1024 dik-360x800,dik-412x915,ipad-dik-820x1180}; do adim "tara-$v" 200 tara "$v"; done
if [ -z "${GORUNUM:-}" ]; then
  for v in tel-667x320 tel-844x340 tel-844x390 sahne-830x467 ipad-1180x820; do adim "runbitti-$v" 90 iki sonda "$v"; done
  adim kayit 240 akis kayit; adim cikis 280 akis cikis; adim geri 90 akis geri; adim masa 90 akis masa; adim yon 100 yon
fi
python3 - <<'P'
import glob,json,os
K=os.environ["KANIT"]; L=[json.load(open(f)) for f in sorted(glob.glob(K+"/tara-uiq-*.json"))]; json.dump(L,open(K+"/probe-girdi.json","w"))
P
uiq probe "$KANIT/probe-girdi.json" --out "$KANIT/probe.json" >/dev/null
python3 - <<'P' || kotu=1
import json,os,sys
r=json.load(open(os.environ["KANIT"]+"/probe.json"))["results"]; f=[x for x in r if x["status"] not in("PASS","NA","WARN")]
d=[x for x in f if not("04-catalog" in x["screen_id"] and x["rule_id"]=="ERG04")]
print("uiq probe:",len(r),"sonuç;",len(f)-len(d),"FAIL katalog listesinin kayan kartları (beklenen); diğer",len(d),[(x["rule_id"],x["screen_id"],x["msg"][:80]) for x in d[:5]]); sys.exit(bool(d) or not r)
P
[ $kotu = 0 ] && echo "KAPI: GEÇTİ" || echo "KAPI: KALDI"; exit $kotu
