# T35 — BTN ↔ Zepleron hesabı bağlama: site tarafı (dal: btn-zp-link, taban origin/main, YAYIN YOK)

Kaynak sözleşme: ~/projects/buynumbers/docs/zp_link.md (okumak yeterli, değiştirme). Depo: ~/projects/zepleron-website
(ana çalışma ağacı 'portal' dalında; yeni worktree aç: git worktree add ../zepleron-website-btnzp -b btn-zp-link origin/main).
Portal sunucusu zp.js DEĞİŞMEZ. Yayın/canlı sunucuya dokunma: dal + denetim; yayın sahip onayı + masa kuralı.

1. SDK (portal/sdk/zepleron-sdk.js): `Zepleron.token(opts)` herkese açık. Geçerli oturum JWT'sini döndürür, süresi dolmaya
   yakınsa refresh ile yeniler. `{strict:true}` ile YENİ anonim cihaz hesabı AÇMAZ: oturum yoksa/yenilenemezse null döner
   (BTN için bu kip gerekli: anonim token zaten zp_anonymous ile reddedilir). Varsayılan (opts yok) mevcut iç davranış
   (gerekirse anonim giriş) — mevcut çağıranları bozma. README'ye token() kullanımı + strict kipi + örnek ekle.
   Test: portal/sdk/test.html / test_profile.mjs kalıbında strict ve varsayılan için küçük test (stub fetch).
2. GET /v2/account cevabında user.id ve user.google_id: stage'de (zp-stage, README'deki host/anahtar; anahtar vault
   games1-zp-stage.env, sohbete yazma) Google bağlı ve anonim hesapla doğrula; yalnız doğrula, kod değişikliği gerekmiyorsa yazma.
   Google bağlı hesap sınaması mümkün değilse (gerçek Google belirteci yok) bunu açıkça yaz; anonim için google_id boş olduğunu göster.
3. BTN web sayfasında (site/buynumbers/play/ — btn-portal dalı main'de; origin/main'e bak) SDK yükleme tarifi: sayfanın
   yüklemesi gereken <script src="/assets/portal/zepleron-sdk.js">, Zepleron.init('buynumbers'), Google girişi için portal
   sayfasının mevcut akışı (GIS + signInGoogle) ya da "Zepleron ile giriş" yönlendirmesi; BTN play CSP'sine eklenecek
   connect-src/script-src (api.zepleron.com, accounts.google.com/gsi vb.) ve BTN sunucusu btn.zepleron.com'a fetch için
   connect-src. Çıktı: docs/ekip/btn-zp-dahil-etme.md, 15-25 satır, kopyalanabilir. BTN tarafını biz EKLEMEYİZ (BTN masası ekler).
4. api.zepleron.com'da hız sınırı/IP kısıtı: zp.js (rateKey/limit) ve games-1 Caddyfile'a bak (salt okuma: ssh yolu
   studio-ops skill'inde). /v2/account için IP kısıtı/hız sınırı var mı? Cevap: yok / var + BTN sunucusu çıkışı için ne
   gerekir. Karşılık gelmeyen kısmı değiştirme, yalnız raporla; değişiklik gerekiyorsa ÖNERİ yaz.
5. Silinmiş hesap: stage'de anonim hesap aç → zp_delete_account → eski Bearer ile GET /v2/account: durum kodu (404/401/200?).
   Sonuç raporda. 200 dönerse (Nakama oturum belirteci silinen kullanıcıda geçerli kalabilir) BTN için bunu BÜYÜK uyar.
6. Site: hesap paneli (portal/build.py account(): ~satır 254) → 'Oyun hesabı bağla → Buy the Numbers' bağlantısı
   (/buynumbers/play/ ya da BTN ayarlar bağlantısı; BTN masasının gerçek yol/parametresini zp_link.md ve BTN web'den doğrula,
   yoksa /buynumbers/play/#zp-link kullan ve raporda işaretle) ve gizlilik metnine (TR+EN, portal gizlilik sayfası ve BTN
   gizlilik) bir satır: "Zepleron hesabı oyun hesabına bağlanabilir; oyun sunucusu yalnız Zepleron kullanıcı kimliğini
   saklar; e-posta paylaşılmaz." Mevcut metin tarzını koru. build.py ile derle, çıktıyı kontrol et.
Çıktı: dal commit(leri), değişen dosyalar, rapor (kısa), token() örneği. Telefona/dokunma yok. Sır yazma.
