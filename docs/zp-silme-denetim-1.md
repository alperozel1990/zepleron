# zp-silme denetim 1: 5d52d267 (taban eb001184), 23 Ara 2026

Denetçi: Site denetçi (Claude). Salt okunur; testler geçici arşiv kopyasında. Stage/canlıya bağlanılmadı.

**SONUÇ: PASS. Engelleyici bulgu yok; canlıdan önce 1 küçük koruma önerisi.**

## Testler
| Test | Sonuç |
|---|---|
| test_profil | 158/158 (taban 121/121) |
| test_zp | 111/112: tek eksik golden dosyası SKIP (C:/dev/... yok), tabanda da aynı |
| test_pyolu | 257/257 |
| test_skor / test_avatar | 13/13, 14/14 |
| Dice & Decks (verify) | 300/300 |
| test_skor_stage, test_paddle.py | koşulmadı (stage sunucusu ister): UNKNOWN |
| build/zp.js sha256 | c62d81a91a71bacdb9ceb66f249e584f9a53756a5517ab5219cc6027dbeb0ea6 (beklenen) |

## Kendi betiğim (sahte Nakama)
- Silmedeki 17 nk çağrısının her birine hata (bir kez ve o çağrıdan itibaren): silinemeyen hesabın ad/kod kaydı değişmiyor, yeniden deneme temiz bitiyor; hesap gittiyse süpürmeden sonra kimlik kalmıyor; başka hesabın kaydı hiç değişmiyor.
- Silinmiş hesapta ikinci çağrı hata vermiyor (gerçek Nakama'nın oturum/yoksa-silme davranışı UNKNOWN).
- users sorgusu hata ya da null dönerse hiçbir şey silinmiyor; devre dışı hesap korunuyor.
- 400 gün sonra yaşayanın güncel adı ve kodu duruyor. Listeleme ile silme arasında alınan ad korunuyor.
- zp-silme öncesi kalıntılar temizleniyor. Boş uid: 30 gün kimse alamıyor (boş kimlik de), sonra alınabiliyor; dönen oyuncuya ad yeniden ayrılıyor.
- 20 ziyaret = 1 süpürme; 260 süresi geçmiş kayıt sayfa sayfa bitiyor; oturumlu oyuncu zp_pyolu_supur çağıramıyor.

## Bulgular
### 1. ORTA (öneri, canlıdan önce): `zpHesapsiz` sonucu doğrulamıyor
`portal/server/zp.js`, `zpHesapsiz`. users sorgusu hata vermeden BOŞ (ya da `id` alanı beklenenden farklı biçimde) dönerse her kayıt
"hesapsız" sayılıyor: yaşayanların adında uid boşalıyor (ad sıfırlanır), `zp_kod` kayıtları siliniyor. Geri dönüşü yok.
Sahte sorguyla doğruladım; gerçek Nakama'da böyle döndüğüne dair kanıt yok (aynı `::text AS` kalıbı pyolu süpürmede kullanılıyor).
Düzeltme (ucuz): IN listesine `ZP_SYSTEM`'i ekle (users'ta her zaman vardır); sonuçta yoksa hiçbir şeyi sahipsiz sayma ve günlüğe yaz.
Aynı koşulda test ekle.

### 2. DÜŞÜK: ziyaretle tetiklenen süpürme hataları sessiz
`zpGorulme` → `zpKimlikSupur(nk, null, …)`: logger yok; bir koleksiyon sürekli hata verirse imleç başa döner, ilerlemez ve
günlüğe yalnız pyolu çağrısı yazar. Günlük cron'un canlıda olup olmadığı UNKNOWN.

### 3. DÜŞÜK: her silme `names` + `zp_kod`'u tümüyle tarıyor
`zpKimlikTemizle` sorgusu `value->>'uid'` süzüyor (parametreli, enjeksiyon yok). Bugünkü ölçekte sorun değil; on binlerce
adda silme süresi ölçülmeli. Sınır yalnız hesap başına 3/saat.

## Görev maddeleri
1-3 yukarıda: geçti (öneri 1 hariç). 4: yeni ad IP sınırı (`pn:ip`) korunuyor, sil-yeniden aç sayaç sıfırlaması bir şey kazandırmıyor
(yeni hesabın kimliği zaten yeni); istemci süpürmeyi en çok 10 dakikada bir tetikleyebiliyor. `zp_pyolu_supur` yalnız http_key ile;
o anahtar Paddle webhook adresinde de duruyor (bu daldan önce), çağrı tekrarlanabilir ve zararsız.
5: iki ek gerekli (kimlik kalıyordu / kayıtsız ad iki kişide görünebilirdi) ve güvenli. 6: parametreli; bkz. bulgu 3.

## Yayınla birlikte
- Profil notundaki stage adımları koşulmalı (gerçek `storageList` sistem kullanıcısı + imleç, `users` sorgusu, sürümlü silme).
  Ek adım: süpürmeden sonra yaşayan bir deneme hesabının adı ve kodu duruyor mu.
- Gizlilik §9 cümlesi (yasal-metin) bu dal canlıya çıkınca değişmeli. Süresi dolan kayıtlar hemen değil süpürmeyle silinir.

## UNKNOWN
Gerçek Nakama davranışı (yukarıdakiler), canlıdaki zp.js sürümü, silme süresi.

VERDICT: PASS (5d52d267b963a46500d26b74179296579dd80bd4)
