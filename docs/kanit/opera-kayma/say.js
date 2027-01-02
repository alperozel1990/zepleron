(() => { // oyun açıkken ekrana hiçbir şey yazmaz; oyun kapanınca sayaç
  let T = 0, D = 0, ms = [], t = 0, acik = false; const v = visualViewport, g = () => innerHeight - v.height;
  const o = document.createElement('p'); o.style.cssText = 'position:fixed;left:30%;bottom:0;margin:0;z-index:300;background:#000;color:#0f0;font:12px monospace;pointer-events:none';
  const R = history.replaceState.bind(history); let cagri = 0; history.replaceState = (...a) => { cagri++; if (!t) t = performance.now(); return R(...a); };
  let bekle = false;
  const full = () => document.fullscreenElement && document.body.classList.contains('is-full');
  setInterval(() => { const f = full(); if (f) { acik = true; o.remove(); if (cagri && !bekle) { bekle = true; T++; } if (bekle && g() < 2) { D++; ms.push(Math.round(performance.now() - t)); bekle = false; cagri = 0; t = 0; } }
    else { if (!document.body.classList.contains('is-full')) { if (acik) { acik = false; o.textContent = 'SAY takildi ' + T + ' duzeldi ' + D + ' ms ' + ms.join(','); document.body.append(o); } bekle = false; cagri = 0; t = 0; } } }, 50);
})();
