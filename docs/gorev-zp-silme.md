# İş emri: zp-silme (hesap silmede kalan kayıtlar)

Taban: `zp-oyun-listesi` (eb001184). O dal sahip onayı bekliyor, DEĞİŞTİRME; yeni dal `zp-silme`. Stage/canlı yok, yalnız dal + test.
1. Hesap silinince ayrılan ad kaydı (`names/<key>`) hesap kimliği taşımasın: `uid` boş, ad + `until` kalsın. Ad değiştirmede bırakılan ad bugünkü gibi kalsın (eski sahibi geri alabiliyor). `uid` boşken bütün kontrolleri dene: boş kimlikle eşleşme, başkasının 30 gün içinde alamaması, süre sonunda alınabilmesi.
2. Süresi dolan ad kayıtları silinsin (sınırlı sayıda, var olan bir akışta; canlıyı yavaşlatan toplu tarama yok). Bugün canlıda kalmış, kimlik taşıyan eski kayıtlar da bu temizliğe girsin.
3. Silmede `rl/ps:u:<kimlik>` ve `rl/gt:u:<kimlik>` sayaçları da silinsin; kimlik taşıyan başka `rl` anahtarı var mı bak. Sayaç silinmesi sınırı aşma yolu açmasın (sil-yeniden aç döngüsü).
4. Yarıda kalan silme yeniden denendiğinde sonuç aynı olsun.
Test: var olan bütün zp testleri + yukarıdakiler. Bitince commit, sha256 ve test sayıları. Denetimi Orkestratör başlatır.
