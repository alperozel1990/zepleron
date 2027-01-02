(() => {
  const L = [], t0 = performance.now(), r = (x) => Math.round(x * 10) / 10;
  const p = document.createElement('div'); p.style.cssText = 'position:fixed;left:0;top:0;width:0;height:100dvh;visibility:hidden;padding-top:env(safe-area-inset-top)';
  const q = document.createElement('div'); q.style.cssText = 'position:fixed;left:0;top:0;width:0;height:100lvh;visibility:hidden';
  const s = document.createElement('div'); s.style.cssText = 'position:fixed;left:0;top:0;width:0;height:100svh;visibility:hidden';
  const o = document.createElement('div'); o.style.cssText = 'position:fixed;left:30%;bottom:0;max-width:60%;z-index:300;background:#000;color:#0f0;font:9px monospace;pointer-events:none;overflow-wrap:anywhere';
  document.body.append(p, q, s);
  let tap = '';
  const m = () => {
    const v = visualViewport, f = document.getElementById('frame').getBoundingClientRect(), b = document.body.getBoundingClientRect();
    return { ih: innerHeight, oh: outerHeight, sh: screen.height, ch: document.documentElement.clientHeight, vt: r(v.offsetTop), vp: r(v.pageTop), vh: r(v.height), vs: r(v.scale), sy: r(scrollY), ft: r(f.top), fh: r(f.height), bt: r(b.top), d: r(p.offsetHeight), l: r(q.offsetHeight), s: r(s.offsetHeight), it: getComputedStyle(p).paddingTop, fs: document.fullscreenElement ? 1 : 0, scr: r(screenY) };
  };
  let son = '';
  const y = (k) => { const a = m(), j = JSON.stringify(a); if (j === son && k === '.') return; son = j; L.push([Math.round(performance.now() - t0), k, a.ih, a.vh, a.vt, a.sy, a.ft, a.fs].join('/')); };
  document.addEventListener('fullscreenchange', () => y('FS'));
  addEventListener('resize', () => y('R')); visualViewport.addEventListener('resize', () => y('VR')); visualViewport.addEventListener('scroll', () => y('VS')); addEventListener('scroll', () => y('S'));
  document.querySelector('.stage__play').addEventListener('click', () => { L.length = 0; y('TIK'); }, true);
  new MutationObserver(() => { const i = document.querySelector('#frame iframe'); i && i.addEventListener('load', () => i.contentWindow.addEventListener('pointerdown', (e) => { tap = r(e.clientX) + ',' + r(e.clientY) + ' ekran ' + r(e.screenY); }, true)); i && i.addEventListener('load', () => i.contentWindow.addEventListener('pointerup', dokun, true)); }).observe(document.getElementById('frame'), { childList: true });
  const D = []; let adim = 0; const bosluk = () => r(innerHeight - visualViewport.height);
  const F = document.getElementById('frame'), MV = document.querySelector('meta[name=viewport]'), MV0 = MV.content;
  const dene = [ ['replaceState', () => history.replaceState(history.state, '')] ];
  let parmak = 0;
  const kayd = (k) => setTimeout(() => D.push(k + ' ' + bosluk() + (document.fullscreenElement ? ' fs:' + (document.fullscreenElement.id || 'kok') : ' fs yok')), 1300);
  const dokun = () => { if (!adim) return; parmak++;
    if (parmak === 1) { F.requestFullscreen({ navigationUI: 'hide' }).catch((e) => D.push(e.name)); kayd('ic-ice'); }
    if (parmak === 2) { document.exitFullscreen().then(() => { D.push('cikti ' + bosluk()); }); kayd('icten cik'); }
    if (parmak === 3) { document.exitFullscreen().then(() => document.documentElement.requestFullscreen({ navigationUI: 'hide' })).catch((e) => D.push(e.name)); kayd('cik-gir'); }
  };

  let ac = 0; setInterval(() => { y('.'); const full = document.body.classList.contains('is-full'); if (!full) ac = 0; else if (!ac) ac = performance.now(); if (full && performance.now() - ac < 5000) return; if (!full && !o.isConnected) return; if (full && !adim && bosluk() > 5) { adim = 1; D.push('takili ' + bosluk()); dene.forEach(([k, f], i) => { setTimeout(f, i * 1500); setTimeout(() => D.push(k + ' ' + bosluk()), i * 1500 + 1200); }); }
    if (!full) { adim = 0; parmak = 0; D.length = 0; F.style.top = F.style.bottom = ''; }
    if (full && !o.isConnected) document.body.append(o); if (full) { const j=D.join(', ')+JSON.stringify(m()).replace(/"/g,''), P=['OLC0 '+tap+' '+j.slice(0,150),'OLC1 '+j.slice(150)]; for(let i=0;i<L.length&&i<24;i+=4) P.push('OLC'+(i/4+2)+' '+L.slice(i,i+4).join(' ')); if(P.join()!==o.dataset.p){o.dataset.p=P.join();o.replaceChildren(...P.map(t=>{const d=document.createElement('p');d.style.margin=0;d.textContent=t;return d;}));} } else {o.remove();o.replaceChildren();o.dataset.p='';} }, 250);
})();
