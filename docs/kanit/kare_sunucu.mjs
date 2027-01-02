// Yerel ölçüm: puzzle-1/release paketini aynı kökende iframe'de açar, sürükleme (pointerdown..up) sırasındaki rAF aralıklarını yazar.
// node kare_sunucu.mjs <çıktı.jsonl>   -> http://127.0.0.1:8957/olc/kilim , /olc/sontas
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os';
const R = os.homedir() + '/projects/puzzle-1/release', OUT = process.argv[2], BIG = { kilim: 497, sontas: 499 };
const page = g => `<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>kare ${g}</title><style>*{margin:0}iframe{position:fixed;inset:0;width:100%;height:100%;border:0}</style><script>
const p={s:'2'.repeat(500),best:[],last:${BIG[g]},run:null};localStorage.setItem('${g}.v1',JSON.stringify({v:1,set:{},packs:{all:p}}));
let on=0,f=[],last=0,mv=0,n=0,son='';const step=t=>{if(on){if(last)f.push(t-last);last=t}else last=0;requestAnimationFrame(step)};requestAnimationFrame(step);
function bag(){const w=document.querySelector('iframe').contentWindow;
 w.addEventListener('pointerdown',()=>{on=1;f=[];last=0;mv=0},true);w.addEventListener('pointermove',()=>{mv++},true);
 const bit=()=>{if(!on)return;on=0;if(f.length<60)return;n++;const s=[...f].sort((a,b)=>a-b),q=x=>+s[Math.min(s.length-1,Math.floor(s.length*x))].toFixed(1);
  fetch('/yaz',{method:'POST',body:JSON.stringify({g:'${g}',n,ua:/OPR/.test(navigator.userAgent)?'opera':'chrome',seviye:w.document.body.innerText.match(/Seviye \\d+/)?.[0],kare:f.length,hareket:mv,sure:Math.round(f.reduce((a,b)=>a+b,0)),medyan:q(.5),p95:q(.95),p99:q(.99),enuzun:q(1),ust33:f.filter(x=>x>33.4).length,ust20:f.filter(x=>x>20).length})})};
 w.addEventListener('pointerup',bit,true);w.addEventListener('pointercancel',bit,true)}
</script><iframe src="/${g}/play/?lang=tr" onload="bag()"></iframe>`;
http.createServer((q, r) => { const u = q.url.split('?')[0];
  if (u === '/yaz') { let b = ''; q.on('data', d => b += d); q.on('end', () => { fs.appendFileSync(OUT, b + '\n'); r.end('ok') }); return }
  const m = u.match(/^\/olc\/(kilim|sontas)$/); if (m) { r.writeHead(200, { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store' }); return r.end(page(m[1])) }
  const k = u.match(/^\/(kilim|sontas)\/play\/([\w.]*)$/), f = k && path.join(R, k[1], 'play', k[2] || 'index.html');
  if (!f || !fs.existsSync(f)) { r.writeHead(404); return r.end() }
  r.writeHead(200, { 'content-type': f.endsWith('.js') ? 'text/javascript' : 'text/html; charset=utf-8', 'cache-control': 'no-store' }); r.end(fs.readFileSync(f)) }).listen(8957, '127.0.0.1');
