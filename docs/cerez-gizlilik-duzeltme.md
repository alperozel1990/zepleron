# Çerez ve gizlilik sayfası düzeltmesi (hesap panelinin yerel kayıtları)

Yayın sahip onayında. Aşağısı Uyum uzmanının yanıtı (23 Ara 2026), birebir. Karar: soyad saklanmayacak, metnin o sürümü kullanılacak.

### Uyum ve Gizlilik Uzmanı
**Sonuç:** Listeye tek satır yetiyor, ama istekteki iki bilgi `profil-panel` dalının koduyla (`e6005bdb`, 23 Aralık) uyuşmuyor. Dosya değiştirmedim; bu hukuki danışmanlık değildir.

**Önce düzeltilmesi gerekenler**
- **Soyad saklanıyor:** `zp.google.tam` içine Google'ın tam adı ve soyadı yazılıyor (`portal.js:747`). Eski takma adda gerçek ad geçiyor mu diye bakmak için kullanılıyor.
- **Listede eksik anahtar:** `zp.gname`, Google'dan gelen ilk ad.
- **`zp.ad` yalnız girişliye özgü görünmüyor:** koddaki yoruma göre Zepleron adı olan misafirde de tutuluyor.

**1) Eklenecek satır (bugünkü koda göre)**

TR:
> zp.google, zp.gname, zp.ad, zp.nick — Hesap paneli için: Google ile giriş yaptıysan Google'dan gelen adın, soyadın ve profil resmi adresin; Zepleron adın ve hesap kimliğin; eski takma adın. Google bilgileri çıkışta ve hesap silmede, Zepleron adı kaydı (zp.ad) da aynı şekilde silinir; eski takma ad (zp.nick) Zepleron adı aldığında ya da hesabını sildiğinde silinir.

EN:
> zp.google, zp.gname, zp.ad, zp.nick — For the account panel: if you signed in with Google, your first name, surname and profile picture address from Google; your Zepleron name and account ID; your old nickname. The Google details and the Zepleron name record (zp.ad) are deleted when you sign out or delete your account; the old nickname (zp.nick) is deleted when you get a Zepleron name or delete your account.

Kod soyadı saklamayı bırakırsa (önerim) "soyadın" / "surname" yerine cümle sonuna "Soyadın tarayıcıda saklanmaz." / "Your surname is not stored in the browser." yazılır. Eski kayıtlardaki `tam` alanı da silinmeli.

**2) "Rıza gerektirmez"**
- Kullanıcının istediği giriş ve profil işlevi için gerekli kayıtlar olduğundan genel olarak savunulabilir. Soyad kopyasının gerekliliği ise zayıf.
- Profil resmi Google sunucusundan yükleniyor, yani Google'a IP gidiyor. Bu cümle onu kapsamaz.
- Listenin girişindeki "yalnızca senin cihazında kalır" bu kayıtlar için yanlış, çünkü bir kısmı sunucuda da var. Önerilen metin:
  - TR: "Bunlar cihazında tutulur; bir kısmı sunucumuzda da bulunur. Hizmetin çalışması için gereklidir, bu yüzden rıza gerektirmez:"
  - EN: "These are kept on your device; some are also held on our server. They are needed for the service to work, so they do not require consent:"

**3) Gizlilik sayfası: evet, küçük ekler gerekir** (dalda bu sayfa değişmemiş)
- §3'e Zepleron adı ve bunun sıralamalarda görünüp görünmediği eklenmeli. Şu an yalnız "takma ad" yazıyor.
- Sunucu 16+ beyanını saklıyorsa o da yazılmalı; sunucu tarafını kontrol etmedim.
- "Profil resmin Google sunucularından yüklenir" cümlesi eklenmeli.
- İki sayfanın "Son güncelleme" tarihi yenilenmeli.

DURUM: ONAY GEREK (metin ve yayın sahip onayında)

[exited with code 0]

---
# İkinci okuma (23 Ara 2026), Uyum yanıtı birebir

**Sonuç:** §3 maddesi doğru ama eksik. Silme istisnası için önce küçük bir kod değişikliği öneriyorum. Dosya değiştirmedim; bu hukuki danışmanlık değildir.

**(1) Zepleron adı maddesi (yerine geçecek metin)**

TR:
> Zepleron adı (isteğe bağlı): Aldığın ad, sana verilen kod, 16 yaşında ya da daha büyük olduğuna dair beyanın ve tarihi, adı alma ve değiştirme tarihlerin, değiştirme sayın, önceki adın ve son ziyaret tarihin sunucumuzda saklanır. Google ile giriş yapmamış bir misafir 90 gün gelmezse adı başkası alabilir. Zepleron adın, koduyla birlikte (Ad#KOD), sıralamalarda takma adın yerine diğer oyunculara görünür ve hesabınla bağlandığın oyunlara iletilir.

EN:
> Zepleron name (optional): The name you take, the code given to you, your declaration that you are 16 or older and its date, the dates you took and changed the name, the number of changes, your previous name and the date of your last visit are stored on our server. If a guest who has not signed in with Google does not return for 90 days, someone else may take the name. Your Zepleron name, together with its code (Name#CODE), is shown to other players on leaderboards instead of your nickname and is passed to games you connect to with your account.

§3'teki "yalnız panelde kendin seçtiğin takma ad ve skorun… görünür" cümlesi bununla çelişiyor. "takma ad" yerine "takma ad ya da Zepleron adı", EN'de "nickname or Zepleron name" yazılmalı.

**(2) Silme istisnası**
- **Kimlik gerekli değil.** Başkasını engellemek için ad ve bitiş tarihi yeter. Silme sırasında `uid` boş yazılabilir; baktığım kontroller bununla çalışmaya devam eder görünüyor, test edilmeli.
- **Kayıt 30 günde silinmiyor.** Süre dolunca ad yalnızca alınabilir oluyor; biri alana kadar kayıt, kimlikle birlikte sunucuda kalıyor. Süresi dolan kayıtları silen bir temizlik de gerekli.

Bu iki düzeltmeden sonra §9'a, sıralama satırları cümlesinin ardına:

TR:
> Bir istisna: Zepleron adın varsa, başkası hemen alıp senin yerine geçmesin diye bu ad silmeden sonra 30 gün ayrılmış tutulur. Bu kayıtta hesap kimliğin yer almaz; süre dolunca kayıt silinir.

EN:
> One exception: if you have a Zepleron name, it stays reserved for 30 days after deletion so that nobody can immediately take it and pose as you. This record does not contain your account ID and is deleted when the period ends.

Kod değişmeden yayınlanacaksa ikinci cümle şöyle olmalı:
- TR: "Bu kayıtta ad ve silinen hesabın kimliği bulunur; başkası bu adı alana kadar sunucuda kalabilir."
- EN: "This record contains the name and the deleted account's ID and may remain on our server until someone else takes the name."

Ayrıca `rl` altındaki `ps:u:<kimlik>` ve `gt:u:<kimlik>` sayaç kayıtları da silmede kalıyor görünüyor. Bunlar da silinsin.

**(3) 30 gün duyurusu:** Bence gerekmez, hemen yayınlanmalı. Metin var olan işlemeyi düzeltiyor; Zepleron adı ise isteğe bağlı ve bilgilendirme ad alınmadan önce görünmeli. §7 düzeltmesi bir güvence iddiasını kaldırdığı için "önemli" sayılabilir, ama yanlış cümleyi 30 gün daha tutmak daha kötü. Kısa bir not yeter: "23 Aralık: yurt dışı aktarım ve Zepleron adı bilgileri güncellendi."

**(4) Soyad cümlesi:** Uygun, hiç yazmayın. `684e3f7f` kodunda yeni girişte soyad saklanmıyor ve eski `tam` alanı temizleniyor. Takma ad yine de gerçek ad olabilir. Önceki yanıtımdaki "soyad saklanıyor" tespiti eski koda aitti.

DURUM: ONAY GEREK (metin, kod değişikliği ve yayın sahip onayında)

[exited with code 0]
