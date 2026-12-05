# ROD gizlilik v2 §4 ↔ Play Data safety — Platform ve Operasyon bulguları (3 Ara 2026)
Kaynak: ~/projects/ride-or-die/docs/rod_privacy_v2.md §2-4. Kalıp: studio-ops docs/platform/beyan/{buynumbers,burnnotice}.json (alanlar.data_safety).
Genel: §4 kodla tutarlı; User IDs, Approximate location, Purchase history, "shared" (AdMob) satırlarının olmaması doğru.

1. Oyuncu takma adı: "Kişisel bilgiler › Diğer" → Play'de "Kişisel bilgiler › Ad" (Name: nickname dahil). BTN/BN de Name. → Name'e taşı.
2. Uygulama etkileşimleri "geçici işleme" işaretli ama sorun raporu "son oyun olayları"nı içeriyor, sunucuda 30 gün. Geçici işaret o türün TÜM toplanışı için geçerli. → (a) rapordaki oyun olaylarını "Diğer teşhis verileri" altında say ve tabloya yaz (önerilen), ya da (b) App interactions'tan "geçici"yi kaldır, amaçlara Teşhis ekle, isteğe bağlı = evet. Seçimi kanıt satırına yaz.
3. "Kullanıcı tarafından oluşturulan içerik › Diğer" üst kategorisi yok → "Uygulama etkinliği › Kullanıcı tarafından oluşturulan diğer içerik".
4. "Aktarımda şifreleme: evet": lobi bağlantısının (takma ad/sıra bilgisi) şifreli olduğu kanıtta yok. Tek şifresiz yol varsa cevap "hayır". → rust/lobby + online.rs için kanıt satırı ekle ya da lobiyi şifreli kanala al.
5. Tabloya iki satır: Hesap oluşturma = yok; Veri silme talebi = support@zepleron.com (hesap silme URL'si gerekmez).
6. Web sürümü: §5 "hesap/analitik yok" web için yanlış olur (portal SDK zp anonim hesap + çerezsiz olay). → "Web sürümü (zepleron.com)" bölümü (anonim portal kimliği, çerezsiz olaylar, saklama süresi, site gizlilik politikasına bağlantı) ya da §5'i "Android uygulamasında" diye sınırla.
7. Gelecek tetikleyiciler: Play Billing → "Satın alma geçmişi"; Android'e zp hesabı → "Kullanıcı kimlikleri"; reklam → AdMob kalıbının tamamı. Her biri §4'ü ve metni değiştirir.
Uyumlu: IP'nin ayrı satır olmaması; DigitalOcean/Let's Encrypt'in paylaşım sayılmaması; çökme/teşhis/kurulum kimliğinin rıza ile isteğe bağlı olması; 30 gün saklama.
