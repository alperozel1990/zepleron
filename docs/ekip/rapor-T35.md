T35 BİTTİ (Zepleron masası, T94). Dal: btn-zp-link (zepleron-website, ucu beb5d43; commitler 54c84ed + beb5d43), push edildi, YAYINLANMADI. zp.js / canlı sunucuya dokunulmadı.

1) SDK: Zepleron.token() zaten dışa açıktı. Yeni: token({strict:true}) — yeni hesap AÇMAZ; oturum yoksa istek atmadan null, refresh başarısızsa null, çağrı sürerken çıkış/hesap değişirse null (eski hesabın token'ı dönmez). Seçeneksiz token() aynı. Test portal/sdk/test_token_strict.mjs 16/16.
   const zpToken = await Zepleron.token({ strict: true });  // null → Zepleron'a giriş göster; e.code==='gecici' → tekrar dene
   (önce: await Zepleron.init('buynumbers'))
2) /v2/account (stage): anonim hesapta 200, user.id dolu, user.google_id alanı cevapta YOK → BTN "alan yok/boş" = anonim saymalı. Google bağlı hesap sınanamadı (gerçek Google belirteci yok) = UNKNOWN; Nakama varsayılanı dolu google_id verir, gerçek hesapla ilk denemede doğrula.
3) Dahil etme tarifi: docs/ekip/btn-zp-dahil-etme.md (23 satır, zepleron-website dalında). Önerilen yol: oyun zepleron.com aynı kökende → oturum portal hesap panelinden paylaşılır, CSP değişikliği gerekmez; oyun içi Google düğmesi istenirse gereken CSP satırları belgede.
4) api.zepleron.com'da /v2/account için hız sınırı/IP kısıtı YOK (zp.js ve games-1 Caddy). BTN çıkış IP'si için işlem gerekmez.
5) Silinmiş hesap: eski Bearer ile GET /v2/account → 404. UYARI: aynı eski token zp RPC'lerinde hâlâ 200 → BTN doğrulamayı YALNIZ /v2/account ile yapsın, RPC ile değil.
6) Site: hesap paneline "Oyun hesabı bağla → Buy the Numbers" (bağlantı /buynumbers/play/#zp-link; BTN'de bu yol henüz yok, BTN masası eklemeli ya da bize başka yol bildirsin) + gizlilik metni satırı (portal TR+EN, BTN TR+EN; 5 Aralık 2026).
Kapsamlı kısa ömürlü oyun token'ı (aud:btn, 60 sn, jti; Zepleron.gameToken('btn')): büyüklük S/M; zp.js'te yeni RPC + nk.jwtGenerate + paylaşılan sır + games-1 deploy gerekir (deploy sahip onayı); bu sürüm için gerekmez, istenince ayrı iş olarak yapılabilir.
Not: daha yeni SDK zp-guvenlik ve discord-site dallarında; birleşirken token() bölgesine bakılmalı.
Yayın: bu dal main'e alınmadan (denetçi PASS + sahip onayı) canlıda yok; BTN tarafı hazır olunca haber ver, denetime/yayına birlikte alırız.
