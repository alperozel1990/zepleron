#!/data/data/com.termux/files/usr/bin/bash
# yerel.sh <commit> <port> | yerel.sh kapat <port>: sitenin o commit'ini KENDİ nginx ayarıyla (CSP, noindex, 301) 127.0.0.1'de açar.
# Kopyada değişen: reklam etiketi kapalı, /api/* 204, TLS yok, büyük oyunların play/ klasörü yok. Depoya ve pr-stage'e dokunmaz.
set -e; P=$2; D=~/.cache/b7-yerel/$P
if [ "$1" = kapat ]; then [ -f $D/n.pid ] && kill "$(cat $D/n.pid)"; exit 0; fi
[ -f $D/n.pid ] && kill "$(cat $D/n.pid)" 2>/dev/null && sleep 1
rm -rf "$D"; mkdir -p "$D/tmp"; git -C ~/projects/zepleron-website archive "$1" site ':!site/prensesinyolu/play' ':!site/motorcycle/play' ':!site/esik/play' ':!site/dicedecks/play' | tar -x -C "$D"
python3 - "$D" "$P" <<'P'
import re,sys
from pathlib import Path
d,p=Path(sys.argv[1]),sys.argv[2]; s=d/"site"
for h in s.rglob("*.html"):
    if "/play/" in str(h): continue
    t=h.read_text(encoding="utf-8"); h.write_text(re.sub(r"<html(?![^>]*data-ad-script)",'<html data-ad-script="off"',t,count=1),encoding="utf-8")
for c in (s/"deploy/nginx").glob("*.conf"): c.write_text(c.read_text().replace("/var/www/zepleron/site",str(s)))
t=(s/"deploy/nginx/zepleron.conf").read_text(); ana=t[t.rindex("\nserver {"):]; harita="".join(re.findall(r"^map .*?^}\n",t,re.S|re.M))
ana=re.sub(r"^\s*(ssl_\w+|gzip_static|listen|http2|server_name)\b[^;]*;",'',ana,flags=re.M); ana=re.sub(r"proxy_pass [^;]*;","return 204;",ana)
ana=ana.replace("server {",f"server {{ listen 127.0.0.1:{p}; absolute_redirect off;",1)
import os; mt=os.environ["PREFIX"]+"/etc/nginx/mime.types"
tmp="".join(f"{k}_temp_path {d}/tmp/{k};" for k in ("client_body","proxy","fastcgi","uwsgi","scgi"))
(d/"n.conf").write_text(f"worker_processes 1; pid {d}/n.pid; error_log {d}/hata.log;\nevents {{ worker_connections 256; }}\nhttp {{ include {mt}; default_type application/octet-stream; access_log off; {tmp}\n{harita}\n{ana}\n}}\n")
P
nginx -t -q -c "$D/n.conf" -e "$D/hata.log"; setsid nginx -c "$D/n.conf" -e "$D/hata.log"; sleep 1
curl -s -o /dev/null -w "$1 http://127.0.0.1:$P %{http_code}\n" http://127.0.0.1:$P/
