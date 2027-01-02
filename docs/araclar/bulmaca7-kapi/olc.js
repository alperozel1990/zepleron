// Oyun çerçevesinde çalışır: (win, {cikis, dokunma, tahta}) => ölçüm. Yalnız okur.
(w, P) => {
  const d = w.document, W = w.innerWidth, H = w.innerHeight, kotu = [], uyari = [];
  const gor = e => { if (!e.checkVisibility({ checkVisibilityCSS: true, checkOpacity: true })) return null; const r = e.getBoundingClientRect(); return r.width > 1 && r.height > 1 ? r : null; };
  const kay = e => { for (let p = e.parentElement; p; p = p.parentElement) if (/auto|scroll/.test(w.getComputedStyle(p).overflowY) && p.scrollHeight > p.clientHeight + 1) return p; return null; };
  // kaydırılan bir listede görünmeyen parça ölçülmez (seviye listesi)
  const icte = (r, k) => { if (!k) return true; const q = k.getBoundingClientRect(); return r.top >= q.top - 1 && r.bottom <= q.bottom + 1; };
  const disi = r => r.left < -1 || r.top < -1 || r.right > W + 1 || r.bottom > H + 1;
  const ad = e => e.dataset.hit || e.id || e.dataset.shell || e.getAttribute('aria-label') || (e.textContent || '').trim().slice(0, 20) || e.tagName;
  const kutu = r => ({ x: +r.x.toFixed(1), y: +r.y.toFixed(1), w: +r.width.toFixed(1), h: +r.height.toFixed(1) });
  // üstte pencere açıksa arkasındaki öğeler elementFromPoint ile elenir (Capy: overlay; bulmacalar tek ekran)
  const pencere = [...d.querySelectorAll('.overlay,dialog[open]')].filter(gor).pop() || d;
  // silme tuşu harf ızgarasının içinde mi: bir harf tuşuyla aynı satırda (üst kenar ve boy aynı)
  const izgarada = r => [...d.querySelectorAll('[data-hit=key]')].some(k => { const q = gor(k); return q && Math.abs(q.top - r.top) <= 1 && Math.abs(q.height - r.height) <= 1; });
  const hedef = [];
  for (const e of pencere.querySelectorAll('button,a[href],input,select,[data-hit],[role=button]')) {
    const r = gor(e), k = kay(e); if (!r || e.closest('[inert]') || !icte(r, k)) continue;
    const tahta = !!e.closest(P.tahta), dug = e.tagName === 'BUTTON' && !tahta && !k, esik = P.dokunma ? (tahta && /^(cell|row|grip)$/.test(e.dataset.hit || '') ? P.tahtaEsik : tahta && (e.dataset.hit === 'key' || (e.dataset.hit === 'erase' && izgarada(r))) ? P.tusEsik : 48) : dug ? 44 : 24, m = Math.min(r.width, r.height);
    const t = { e, r, tahta, id: ad(e), ...kutu(r) }; hedef.push(t);
    if (m < esik - 0.5) kotu.push(`hedef ${t.id} ${Math.round(r.width)}x${Math.round(r.height)}<${esik}`); else if (m < 32 || (P.dokunma && m < 47.5)) uyari.push(`${t.id} ${Math.round(m)}`);
    if (disi(r)) kotu.push(`ekran dışı hedef ${t.id}`);
    else if (!e.disabled && !tahta) { const u = d.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2); if (u && u !== e && !e.contains(u) && !u.contains(e)) kotu.push(`örtülü ${t.id} < ${ad(u)}`); }
  }
  for (let i = 0; i < hedef.length; i++) for (let j = i + 1; j < hedef.length; j++) {
    const a = hedef[i], b = hedef[j]; const tus = x => /^(key|erase)$/.test(x.e.dataset.hit || ''); if ((a.tahta && b.tahta && !(tus(a) && tus(b))) || a.e.contains(b.e) || b.e.contains(a.e)) continue;
    if (Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left) > 1 && Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top) > 1) kotu.push(`kesişen ${a.id} × ${b.id}`);
  }
  const yazi = [], gez = d.createTreeWalker(pencere === d ? d.body : pencere, NodeFilter.SHOW_TEXT);
  for (let n; (n = gez.nextNode());) {
    const e = n.parentElement, s = n.data.trim(); if (!s || /^(SCRIPT|STYLE|TITLE)$/i.test(e.tagName) || !gor(e)) continue;
    const g = d.createRange(); g.selectNodeContents(n); const r = g.getBoundingClientRect(), k = kay(e); if (r.width < 2 || r.height < 2 || !icte(r, k)) continue;
    const m = e.getScreenCTM?.(), z = m ? Math.hypot(m.a, m.b) : e.offsetWidth ? e.getBoundingClientRect().width / e.offsetWidth : 1;
    const px = parseFloat(w.getComputedStyle(e).fontSize) * z; yazi.push({ id: ad(e), text: s.slice(0, 40), ...kutu(r), size: +px.toFixed(1) });
    if (px < 11.95) kotu.push(`yazı '${s.slice(0, 20)}' ${px.toFixed(1)}px`);
    if (disi(r)) kotu.push(`ekran dışı yazı '${s.slice(0, 20)}'`);
    for (let p = e; p && p !== d.body; p = p.parentElement) {
      const c = w.getComputedStyle(p), q = p.getBoundingClientRect(); if (p === k) break;
      if (c.overflowX !== 'visible' && c.display !== 'inline' && (r.right > q.right + 1.5 || r.left < q.left - 1.5 || r.bottom > q.bottom + 3 || r.top < q.top - 3)) { kotu.push(`kesik yazı '${s.slice(0, 20)}'`); break; }
      if (p.tagName === 'BUTTON') { if (r.right > q.right + 1.5 || r.left < q.left - 1.5 || r.bottom > q.bottom + 3 || r.top < q.top - 3) kotu.push(`düğmeden taşan yazı '${s.slice(0, 20)}'`); break; }
    }
  }
  // iç kaydırma alanı yana kaymaz (T312: 830x467'de dikey çubuk son sütunu kesiyordu, sayfa ölçüsü bunu görmüyor)
  for (const e of d.querySelectorAll('*')) { const c = w.getComputedStyle(e); if (/auto|scroll/.test(c.overflowX + c.overflowY) && gor(e) && (e.scrollWidth > e.clientWidth || e.offsetHeight - e.clientHeight - parseFloat(c.borderTopWidth) - parseFloat(c.borderBottomWidth) > 2)) kotu.push(`iç alan yana kayıyor .${String(e.className).trim().replace(/\s+/g, '.')} ${e.scrollWidth} > ${e.clientWidth}, yatay çubuk ${e.offsetHeight - e.clientHeight}px`); }
  const D = d.documentElement; if (D.scrollHeight > H + 1 || D.scrollWidth > W + 1) kotu.push(`çerçeve kayıyor ${D.scrollWidth}x${D.scrollHeight} > ${W}x${H}`);
  let cikis = null; const c = hedef.find(t => t.e.matches(P.cikis));
  if (c) {
    const ara = Math.min(...hedef.filter(t => t !== c && !c.e.contains(t.e)).map(t => Math.hypot(Math.max(0, t.r.left - c.r.right, c.r.left - t.r.right), Math.max(0, t.r.top - c.r.bottom, c.r.top - t.r.bottom))), 999);
    const s = w.getComputedStyle(c.e); cikis = { ...kutu(c.r), ara: +ara.toFixed(1), dolu: !/, 0(\.\d+)?\)$|transparent/.test(s.backgroundColor) && +s.opacity === 1 };
    if (ara < 7.95) kotu.push(`çıkışın komşusu ${ara.toFixed(1)}px < 8`); if (!cikis.dolu) kotu.push('çıkış düğmesi dolu değil'); if (!c.e.getAttribute('aria-label') && !c.e.textContent.trim()) kotu.push('çıkışın adı yok');
  }
  // boş tahta da "taşma yok" der: oyun / sonuç ekranında çizimin kapladığı alan ayrıca ölçülür
  let tahta = null; const T = [...pencere.querySelectorAll(P.tahta)].find(gor);
  if (T) {
    const q = T.getBoundingClientRect(); let l = 1e9, t = 1e9, r = -1e9, b = -1e9, n = 0;
    for (const e of T.querySelectorAll('*')) { const c = w.getComputedStyle(e), svg = e instanceof w.SVGElement && e.tagName !== 'svg' && e.tagName !== 'g'; const z = gor(e); if (!z || !(svg || e.tagName === 'CANVAS' || !/, 0\)$|transparent/.test(c.backgroundColor) || parseFloat(c.borderTopWidth) > 0 || [...e.childNodes].some(x => x.nodeType === 3 && x.data.trim()))) continue; n++; l = Math.min(l, z.left); t = Math.min(t, z.top); r = Math.max(r, z.right); b = Math.max(b, z.bottom); }
    tahta = { parca: n, en: Math.round(Math.max(0, r - l)), boy: Math.round(Math.max(0, b - t)), alan: [Math.round(q.width), Math.round(q.height)] };
    if (Math.max(tahta.en / q.width, tahta.boy / q.height) < 0.6) kotu.push(`tahta boş ya da küçük: ${tahta.en}x${tahta.boy}, yeri ${tahta.alan.join('x')}`);
  }
  const temiz = ({ e, r, tahta, ...t }) => t;
  return { kotu: [...new Set(kotu)], uyari: [...new Set(uyari)], cikis, tahta, W, H, targets: hedef.map(temiz), texts: yazi, enYazi: Math.min(...yazi.map(t => t.size), 99), enHedef: Math.round(Math.min(...hedef.map(t => Math.min(t.w, t.h)), 999)) };
}
