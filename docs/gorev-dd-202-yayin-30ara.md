# İş emri: Dice & Decks web 2.0.2 + düzeltilmiş sayfa YAYINI (T302, 30 Ara)
**Onay (okundu, kayıt a83759befe32 / 554be4ff, 30 Ara 08:45):** "düzeltilmiş sayfası ekteki 6 görsel ve 2 kısa videoyla, web sürümü 2.0.2 ile birlikte yayınlansın mı?" → ONAY. Başka hiçbir şeye izin vermez.
arc-implement + arc-check. Worktree `~/projects/zepleron-website-dd`; yeni dal `dd-202-yayin`, tabanı origin/main `808e8105`; `dd-yatay` (`2865bf23`) içine birleştirilir (dd-yatay'a dokunma).

## Aşama 1 (bu iş): birleştir, ölç, denetime hazırla. main'e ALMA.
1. Çakışmalar: `docs/DURUM.md`, `portal/build.py`, iki stüdyo sayfası. main'in yeni işleri korunur (Eşik, Motorcycle, RoD, `GAME_EXIT_WAITING`'de RoD'un çıkmış olması). `dicedecks` listeden çıkar. Sayfalar elle değil build ile üretilir.
2. **Kapsam DIŞI, main'deki hali kalır:** geniş kapak (`dicedecks-wide*.webp`), destek sayfası (`site/dicedecks/index.html`, `support.html`), stüdyo sayfası cümlesi (build.py TR+EN). Onayda yoklar; ayrıca sorulacak. Kapak alt metni kalan kapağı anlatsın.
3. Paket: `/storage/emulated/0/Download/dd2-web-2.0.2-0e7febe8.zip` sha256 `294d956b…facde3`; `game.js` `fff10ee6…fa9477`, `theme.css` `53fa4ca4…76503d`. Zip'ten tek fark `legacy/`.
4. Metin: `docs/icerik/web-icerik-2026-12-30.md` 1a ile karşılaştır (TR+EN, JSON-LD dahil): günlük, sıralama, takma ad, WILD, 12 turluk tek oyun, eski klavye tuşları kalmasın; "Son oyun güncellemesi" paketin yayın günü. Kural sayılarını paketteki Yardım/veriyle bir kez doğrula. Yaş ifadesi ekleme (ayrı konu).
5. Ölçüm: paket aynı, 24-25 Ara ölçümleri geçerli. Yalnız birleşmenin etkilediği (site kabuğu: tam ekran geri getirme, çıkış köprüsü, geri tuşu): 1000×564, 873×491, 830×467, Büyük pencere, 1920×1080, 360×800, telefon yatay 915×412 ve 667×320, tablet 1180×820; oyunun kendi çıkışı, site ×/ev yok; 2.0.1 kaydıyla açılış; konsol/CSP 0. Betik `docs/araclar/dd-kapi/kapi.sh`.
   - Öbür oyun sayfaları: main'e göre fark yalnız D&D kartı/listesi ve sürüm karmaları; oyun paketleri aynı. Listele.
   - Ağır koşudan önce `flock ~/projects/puzzle-1/.tmp/agir.lock` ve `~/.cache/moto-agir.lock` (ikisi de); koşu `job run` ile, 1–2 dk'lık parça. Bekleyici ya da alt ajan bırakma.
6. Push, sonra raporla: commit, main'e göre fark özeti, ölçüm tablosu, geri dönüş commit'i ve komutu.

## Aşama 2 (şef işaretiyle; Site denetçi PASS sonrası)
main'e al, canlı doğrula (TR+EN 200, yeni metin, damga `0e7febe8-20261224`, oyun açılıyor, konsol 0), bozulursa hemen geri al. Yeniden tarama, AdSense, Play, sunucu, reklam işlemi YOK. BTN sayfası girmez.

## Aşama 1b: gerçek telefon ölçümü (standart §6/8; D&D 2.0.2 için hiç yapılmamış)
`dd-202-yayin` `6eb58a6d`'yi pr-stage'e koy (12:00'deki stage sırasından ÖNCE bitir; stage'de başkasının süren işi varsa dur ve yaz; önceki stage halini yedekle). Sahibin telefonunda Opera + Chrome: tam ekran 30 sn duruyor, uygulama değiştirip dönme, Android Geri (soruyor), kendi çıkış düğmesi, yatayda düğmeler bir şeye binmiyor. Önce `mwlock al`, sonra `mwlock birak`; açtığın sekmeyi kapat, telefonu bulduğun hale getir. Sahip telefonu kullanıyorsa zorlama, yaz. Rapor: tablo + görüntü yolu.

## Durum (30 Ara): site denetçi A (D&D `6eb58a6d`) PASS, B (BTN `ae42351d`) PASS — `docs/ekip/dd-btn-denetim-1.md`
D&D'nin tek kalan şartı T177 gerçek telefon ölçümü. Geçince sırayla: main ← `6eb58a6d` (düz ilerletme), canlı doğrula; sonra main ← `ae42351d`, canlı doğrula. Geri alma: BTN `git revert --no-edit ae42351d`; D&D `git revert --no-edit -m 1 6eb58a6d` (önce BTN); sonra push + `ssh web /usr/local/bin/zepleron-autopull.sh`. UNKNOWN: geri alınırsa 2.0.2 kaydı 2.0.1'de açılır mı.
Not: profil simgesindeki "1" rozeti 11 px (site geneli, ayrı iş).

## T177 (30 Ara 09:50): Opera ölçüldü, Chrome UNKNOWN → main BEKLİYOR
Mobile Worker servisi kapandı; sahibin Ayarlar › Erişilebilirlik › Mobile Worker'ı açması gerekiyor (bildirim gitti). Sonra: (1) Chrome'da aynı tablo, (2) telefon boşken Opera'da uygulama değiştirip dönme ≥5 kez (4'te 1 sayfa çökmesi, neden UNKNOWN; kayıt sağlam), canlı 2.0.1 ile de aynı sayıda. Stage'de D&D dalı yüklü; önceki hal `~/games/pr-stage/yedek-t177/onceki.tar` (geri koyma denenmedi). Bilinen: Eskalasyon ✓ işareti "×1"e biniyor; dönüşte ilk dokunuşa kadar kartlar ZAR AT'a biniyor.

## T177 kapanış durumu (30 Ara 09:55, şef)
Opera PASS + 4 denemede 1 sayfa çökmesi (nedeni UNKNOWN). Chrome ÖLÇÜLMEDİ: `mw` 09:55'te hâlâ connection refused, adb de yok. main 808e8105.
Mobile Worker açılınca kalan (telefon BOŞKEN, `mwlock al`): (1) Chrome'da 1b tablosunun tamamı; (2) Opera'da uygulama değiştirme ≥5, aynı deneme canlı 2.0.1'de ≥5; (3) açık pr-stage sekmesini kapat. Opera'nın geçmiş maddeleri tekrar edilmez.
Karar: 2.0.2 çöker ve 2.0.1 çökmezse yayın yok, D&D masasına döner. İkisi de çökmezse ya da oran benzerse şef karar verir.

## GÜNCEL (30 Ara, T305): BTN önce çıktı, taban değişti
Canlı main `fefb993b` (BTN sayfası). D&D adayı artık **`dd-202-yayin-2` `df7c4d74`** (ilk ebeveyn fefb993b; içerik denetçinin PASS verdiği `ae42351d` ile bayt bayt aynı; paket 0e7febe8, game.js fff10ee6). Eski `6eb58a6d` main'e ALINMAZ.
Kalan: telefon ölçümü. Main o arada bulmacalarla ilerlerse yeniden birleştir + build + kısa fark denetimi. Geri alma: `git revert --no-edit -m 1 <birleştirme>`.

## YAYINDA (30 Ara 13:48, T302)
main `df7c4d74`; denetçi PASS, gerçek telefon (T188) Chrome tamamı + Opera 5/5 PASS. Canlı: TR+EN 200 ve dosyayla aynı, damga 0e7febe8-20261224, 6 kare, 2 video, oyun açılıyor, konsol 0. Kanıt docs/kanit/dd-canli-30ara/, Download/telefon-30ara/.
Geri alma: `git revert --no-edit -m 1 df7c4d74 && git push origin main && ssh web /usr/local/bin/zepleron-autopull.sh`.
D&D masasına (sonraki paket): Opera'da dönüşte ilk dokunuşa kadar el kartları ZAR AT/slotlara biniyor ve o dokunuş oyuna geçiyor; Eskalasyon ✓ "×1"e biniyor. UNKNOWN: iPhone/iPad; ağır yük altında Opera çökmesi (sabah 1/4).
