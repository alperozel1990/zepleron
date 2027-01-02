#!/data/data/com.termux/files/usr/bin/bash
hedef=$(date -d '2026-12-12 09:50' +%s)
while [ "$(date +%s)" -lt "$hedef" ]; do sleep 60; done
kokpit send "Zepleron site uygulayıcı" "TETİK 09:50 (12 Ara, Profil Aşama 0 yayını): hazır ol. main'i yeniden çek, profil-a1-zp (72d5dcc) birleştirmesini dry-run ile tekrarla, build çıktısını hazırla — PUSH ETME. studio-ops 10:00'da zp promote + ~10:05 duman testi yapacak; Orkestratör 'tamam' mesajını iletince push et ve canlı kontrolleri yap."
kokpit send "Orkestratör" "TETİK 09:50: Profil Aşama 0 yayını — uygulayıcıya hazırlan mesajı gitti. studio-ops'un zp promote + duman testi 'tamam' mesajını bekle, gelince uygulayıcıya push dedirt."
