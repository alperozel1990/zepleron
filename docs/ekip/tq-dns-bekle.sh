#!/bin/sh
# tq.zepleron.com healthcheck 200 olunca site uygulayıcıya T77 yayın adımlarını verir (en çok 6 saat)
i=0
while [ $i -lt 180 ]; do
  c=$(curl -s -m 8 -o /dev/null -w '%{http_code}' https://tq.zepleron.com/healthcheck)
  if [ "$c" = 200 ]; then
    kokpit gorev "Zepleron site uygulayıcı" -f /data/data/com.termux/files/home/projects/zepleron/docs/ekip/gorev-t77-totemquest-yayin-adimlari.md
    echo "tetiklendi $(date)"; exit 0
  fi
  i=$((i+1)); sleep 120
done
echo "zaman aşımı: DNS/healthcheck gelmedi"
