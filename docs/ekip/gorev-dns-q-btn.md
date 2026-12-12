İŞ DNS-2 (Site uygulayıcı PC; SAHİP TALİMATI 2026-12-04: "GoDaddy kayıtlarını sormadan yapın"; ~10 dk; PC'de aynı anda tek ajan):
GoDaddy DNS, zepleron.com, sahibin PC Chrome oturumu (dd.zepleron.com 18 Kas'ta aynı yoldan açıldı, docs/ekip/gorev-dns-dd.md).
Giriş/2FA/ödeme/kimlik isterse DUR ve "GoDaddy girişi gerekiyor" yaz; şifre yazma, yeni oturum/izin verme.

1) ÖNCE mevcut kayıt listesinin ekran görüntüsü (kırpılmış, yalnız DNS tablosu) → /storage/emulated/0/Download/dns-q-btn/once.png (phone put). Kayıt sayısını yaz.
2) Yalnız iki YENİ A kaydı ekle, TTL 600:
   - q   → 158.180.58.125   (Quiver sunucu adı, games-1)
   - btn → 158.180.58.125   (Buy the Numbers sunucu adı, games-1)
   q ya da btn adında herhangi bir kayıt ZATEN VARSA dokunma, dur ve bana yaz. Başka HİÇBİR kayda dokunma (apex, www, api, dd, bn, rod, NS, MX, TXT, _domainconnect aynen).
3) SONRA ekran görüntüsü → sonra.png; sayı önce+2 olmalı.
4) Doğrula, çıktıyı aynen yaz: nslookup q.zepleron.com 1.1.1.1 ; nslookup btn.zepleron.com 8.8.8.8 ; nslookup q.zepleron.com ns49.domaincontrol.com ; nslookup btn.zepleron.com ns49.domaincontrol.com
5) Tarayıcı sekmesini kapat. Play Console/AdMob'a girme. Commit yok.
Rapor: önce/sonra sayısı, nslookup çıktıları, görüntü yolları.
