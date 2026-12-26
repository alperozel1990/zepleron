# Portal ↔ oyun mesaj sözleşmesi v1 (v1, 2026-12-23; `init.utm` KESİN, alan adı artık değişmez) — ilk deneme: Capy Knots

Kaynak: capy-knots-v24 `docs/arch/web.md` §4 önerisi; Zepleron masası aşağıdaki değişikliklerle kabul etti.
Sahip sözü (23 Ara): "tam ekrandan çıkma butonu bizzat oyunun içinde olsun. Layoutun tam kontrolü bizde olsun." İyi olursa standart olur.

## Açma
`games.json` → `"shell": {"game_exit": true}`. Ayarı olmayan oyunda hiçbir şey değişmez.
Bugünkü `phone_tabs:false` yetmez: yalnız telefon kabuğunu kapsar, masaüstü tam ekranında (ve 1100 px'ten geniş tablette) sekmeler kalır.

## Zarf
`{src:'zp-game'|'zp-portal', v:1, type, ...}`. Hedef köken `location.origin`; alan taraf `origin` ve `source`'u denetler. Bilinmeyen tür yok sayılır.

| Yön | type | Anlamı |
|---|---|---|
| oyun → portal | `ready` `{game, caps:['close','fullscreen','pause']}` | Yüklendim, düğmeleri ben çiziyorum. Sekmeler ANCAK bundan sonra gizlenir |
| oyun → portal | `close` | Oyunu kapat (bugünkü `#close` yolu) |
| oyun → portal | `fullscreen` `{on:true\|false}` | Tam ekrana gir / çık. Tıklama olayının içinde, beklemeden gönderilir (tarayıcı kullanıcı dokunuşu ister) |
| portal → oyun | `init` `{mode, fs, canFs, lang, utm:{src, med, camp}, d, consent:{tel}}` | `ready` yanıtı. `utm` ayrı nesnedir, çünkü zarfın kendi `src` alanı var: olcum.js kuralıyla kampanya etiketi ve cihaz türü (`d` yalnız `mobile`/`desktop`; telemetri v1'in `phone`/`tablet`/`desktop` değeri buradan ALINMAZ, oyun kendisi belirler). `mode`: `page` · `phone` · `fullscreen` |
| portal → oyun | `mode` `{mode, fs}` | Esc, Geri ya da düğmeyle değişince |
| portal → oyun | `consent` `{consent:{tel}}` | İzin değişince. `tel`: `granted` · `notice` · `pending` · `denied` · `off`; yalnız ilk ikisinde kayıt. Ayrıntı: site-izin-banner.md |
| portal → oyun | `pause` / `resume` `{reason}` | "Çıkılsın mı?" sorusu, reklam, üst menü |

Öneriden fark: tek `exit` yerine `close` ve `fullscreen` ayrı; anlam moda göre değişmesin.

## Kurallar
- **Düğme:** `phone` modunda `close`; `fullscreen` modunda `fullscreen {on:false}`. `page` modunda çıkış düğmesi çizilmez (portal çubuğunda var). `canFs:false` (iPhone ve iPad, 24 Ara) ise tam ekran düğmesi çizilmez.
- **Güvenli düşüş:** `ready` gelmezse sekmeler durur. `init` 1 sn'de gelmezse oyun düğme çizmez.
- **Android Geri:** portalda kalır. Oyun iframe'de `history` KULLANMAZ. Geri'nin "Çıkılsın mı?" diye sorması için `confirm_exit:true` (mevcut özellik) birlikte açılır.
- Oyundaki çıkış düğmesi dokunmatikte ≥ 48 dp, farede ≥ 44 px, güvenli alan içinde; yayın kapısı bunu da ölçer.

- **`caps` bağlayıcıdır:** sekme yalnız bildirilen çıkış için gizlenir (telefonda `close`, tam ekranda `fullscreen`). `pause`/`resume` yalnız `caps`'te `pause` varsa gider.
- **`reason`:** `exit` (çıkış sorusu), `menu` (portal penceresi). Reklam nedeni yok: portal reklamı oyun açılmadan önce gösteriliyor.
- `confirm_exit:true` zorunlu; yoksa build durur.

## Doğrulanacak (UNKNOWN)
- iframe'deki tıklamadan gelen mesajla üst sayfanın tam ekrana girmesi: Android Chrome, masaüstü Chrome, Safari/iPad'de denenecek.
