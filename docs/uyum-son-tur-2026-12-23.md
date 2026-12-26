# Uyum son tur yanıtı (23 Ara 2026), birebir

### Uyum ve Gizlilik Uzmanı
Dosya değiştirmedim; bu hukuki danışmanlık değildir.

**(1) Onay sorusu: değişsin.** Satın alma kayıtları, yedekler ve ad kaydı kaldığı için "tüm verilerin" yanlış.
- TR: `data-ask="Hesabın ve tüm verilerin silinecek. Emin misin?"` → `data-ask="Hesabın silinecek. Bu işlem geri alınamaz. Emin misin?"`
- EN: `data-ask="Your account and all its data will be deleted. Are you sure?"` → `data-ask="Your account will be deleted. This cannot be undone. Are you sure?"`

**(2) Profilim: değişsin.**
- TR: `"Hesabını ve tüm verilerini silmek için:"` → `"Hesabını silmek için:"`
- EN: `"To delete your account and all its data:"` → `"To delete your account:"`

**(3) §8 "hesabını silene kadar": KALSIN.** İstisnalar aynı bölümde ve §9'da yazıyor.

**(4) §11: yalnız TR değişsin.** EN "promptly" KALSIN.
- TR: `hemen sileriz.` → `en kısa sürede sileriz.`

**(5) Silme sayfasındaki veri listesi: değişsin.**
- TR: `varsa Google hesap kimliğin ve takma adın,` → `varsa Google hesap bilgilerin (kimlik, e-posta, ad, profil resmi), takma adın, Zepleron adın ve 16+ beyanın,`
- EN: `your Google account id and nickname if you signed in,` → `your Google account details (id, email, name, profile picture) and nickname if you signed in, your Zepleron name and 16+ declaration if you have them,`

**(6) Üst not: UYGUN**, iki dilde de yazdığınız gibi.

**(7) Totem Quest satırı** (iki listede `{legal(...)}` ifadesinin ardından, `<ul>` içine):
- TR: `<li>Totem Quest: oyunda Ayarlar › Hesabımı sil (maçtayken silinemez; önce maçtan çık). Bu sayfadaki düğme Totem Quest hesabını silmez.</li>`
- EN: `<li>Totem Quest: in the game, "Ayarlar" (Settings) › "Hesabımı sil" (Delete my account); this is not possible during a match, so leave the match first. The button on this page does not delete your Totem Quest account.</li>`

Bu turun dışında kalan tek açık: Totem Quest'in hangi veriyi tuttuğu gizlilik sayfasında hâlâ görünmüyorsa, `docs/uyum/totemquest-metin.md` içindeki §3, §8 ve §9 ekleri de yayınlanmalı. Oyun web'de açık olduğu için bunu ertelemeyin.
