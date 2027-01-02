// yüklenen görselin GERÇEK ölçüsü (naturalWidth) ile kırpma. node gorsel.mjs <site> <n,n>
// node olc.mjs <site klasörü> <n,n,..> : gerçek ana sayfa, 0-7 yeni oyun (kartlar HTML'den çıkarılır), tüm ekranlar, kategoriler; eski portal.js karşılaştırması
import http from 'node:http';import fs from 'node:fs';import path from 'node:path';import {spawn,execSync} from 'node:child_process';import os from 'node:os';
const SITE=process.argv[2],OUT=path.dirname(new URL(import.meta.url).pathname),REPO=os.homedir()+'/projects/zepleron-website-bulmaca7';
const YENI=['tekrota','sontas','fener','korbuz','kilim','sozyolu','merdiven'];
const OLD=execSync('git show 370e1024:site/assets/portal/portal.js',{cwd:REPO,maxBuffer:1e8}).toString();
let N=7,eski=false;const MIME={js:'text/javascript',css:'text/css',html:'text/html; charset=utf-8',webp:'image/webp',svg:'image/svg+xml',json:'application/json',woff2:'font/woff2'};
const srv=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p.endsWith('/'))p+='index.html';const f=path.join(SITE,p);
 if(!f.startsWith(SITE)||!fs.existsSync(f)||p.startsWith('/api/')){r.writeHead(404);return r.end()}
 let b=fs.readFileSync(f);if(p.endsWith('portal.js')&&eski)b=OLD;
 if(p.endsWith('index.html')){b=b.toString();for(const id of YENI.slice(N))b=b.replace(new RegExp(`<article class="tile [^>]*data-id="${id}"[\\s\\S]*?</article>`),'')}
 r.writeHead(200,{'content-type':MIME[p.split('.').pop()]||'application/octet-stream','cache-control':'no-store'});r.end(b)});
await new Promise(k=>srv.listen(0,'127.0.0.1',k));const B='http://127.0.0.1:'+srv.address().port;
const prof=fs.mkdtempSync(path.join(os.tmpdir(),'b7-'));
const br=spawn('chromium-browser',['--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--remote-debugging-port=0','--host-resolver-rules=MAP * ~NOTFOUND , EXCLUDE 127.0.0.1','--user-data-dir='+prof,'about:blank'],{detached:true});
const stop=()=>{try{process.kill(-br.pid,'SIGKILL')}catch{};srv.close();setTimeout(()=>{fs.rmSync(prof,{recursive:true,force:true});process.exit()},300)};
process.on('SIGTERM',stop);process.on('SIGINT',stop);
const ws0=await new Promise(k=>{let s='';br.stderr.on('data',d=>{s+=d;const m=s.match(/ws:\/\/\S+/);if(m)k(m[0])})});
const port=new URL(ws0).port;const pg=(await(await fetch(`http://127.0.0.1:${port}/json`)).json()).find(x=>x.type=='page');
const ws=new WebSocket(pg.webSocketDebuggerUrl);await new Promise(k=>ws.onopen=k);let id=0;const w={};
ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id&&w[m.id]){w[m.id](m);delete w[m.id]}};
const c=(method,params={})=>new Promise((k,x)=>{const i=++id;w[i]=m=>m.error?x(Error(method+JSON.stringify(m.error))):k(m.result);ws.send(JSON.stringify({id:i,method,params}))});
const ev=async s=>{const r=await c('Runtime.evaluate',{expression:s,awaitPromise:true,returnByValue:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.exception.description);return r.result.value};
await c('Page.enable');
const M=`(()=>{const g=document.querySelector('#grid'),gr=g.getBoundingClientRect(),V=[...g.querySelectorAll('.tile')].filter(t=>getComputedStyle(t).display!='none');
const cs=getComputedStyle(g),cols=cs.gridTemplateColumns.split(' ').length;let area=0;const cell=(gr.width-(cols-1)*parseFloat(cs.columnGap))/cols,gap=parseFloat(cs.columnGap);
const k=V.map(t=>{const r=t.getBoundingClientRect(),i=t.querySelector('.tile__art img'),sw=Math.round((r.width+gap)/(cell+gap)),sh=Math.round((r.height+gap)/(cell+gap));area+=sw*sh;
const wide=/-wide/.test(i.currentSrc||i.srcset),a=wide?1024/500:1,b=r.width/r.height;return{id:t.dataset.id,x:Math.round(r.x-gr.x),y:Math.round(r.y-gr.y),w:Math.round(r.width),h:Math.round(r.height),s:sw+'x'+sh,wide,kirp:+(100*(1-Math.min(a/b,b/a))).toFixed(1)}});
const rows=k.length?Math.round((Math.max(...k.map(x=>x.y+x.h))+gap)/(cell+gap)):0;
let min=99,minT='',tas=[];const tw=document.createTreeWalker(document.querySelector('main'),4);while(tw.nextNode()){const n=tw.currentNode,p=n.parentElement;if(!n.data.trim()||!p.checkVisibility({visibilityProperty:true}))continue;const rr=document.createRange();rr.selectNode(n);const q=rr.getBoundingClientRect();if(q.width<2)continue;const f=parseFloat(getComputedStyle(p).fontSize);if(f<min){min=f;minT=p.className+':'+n.data.trim()}}
for(const n of g.querySelectorAll('.tile__name'))if(n.checkVisibility()&&(n.scrollWidth>n.clientWidth+1||n.scrollHeight>n.clientHeight+1))tas.push(n.textContent);
return{vw:innerWidth,cols,rows,kart:k.length,bos:cols*rows-area,tasma:document.documentElement.scrollWidth-innerWidth,kirp:Math.max(0,...k.map(x=>x.kirp)),min,minT,adKesik:tas,k}})()`;
const SC=[[360,800],[412,915],[768,1024],[1180,820],[1366,768],[1920,1080]];const res=[];
const open=async(W,H,L)=>{await c('Emulation.setDeviceMetricsOverride',{width:W,height:H,deviceScaleFactor:1,mobile:W<1200});await c('Emulation.setTouchEmulationEnabled',{enabled:W<1200});
 await c('Page.navigate',{url:B+(L=='en'?'/en/':'/')+'?'+Math.random()});await ev(`new Promise(k=>{const f=()=>document.readyState=='complete'&&document.querySelector('#grid')?.dataset.cols?k():setTimeout(f,30);setTimeout(f,60)})`)};
const shot=async(name,sel)=>{await ev(`(async()=>{for(const i of document.querySelectorAll('.tile__art img,.hero img'))i.loading='eager';await Promise.race([Promise.all([...document.querySelectorAll('.tile:not([hidden]) .tile__art img')].filter(i=>i.checkVisibility()).map(i=>i.decode().catch(()=>0))),new Promise(k=>setTimeout(k,4000))])})()`);
 const r=await ev(`(()=>{const r=document.querySelector('${sel}').getBoundingClientRect();return{x:0,y:Math.max(0,r.y+scrollY-70),width:innerWidth,height:r.height+90}})()`);
 const d=await c('Page.captureScreenshot',{format:'png',captureBeyondViewport:true,clip:{...r,scale:1}});fs.writeFileSync(path.join(OUT,name),Buffer.from(d.data,'base64'))};
const add=(o,m)=>{const{k,...r}=m;res.push({...o,...r,k});fs.writeFileSync(OUT+`/olcum-${process.argv[3].replace(/,/g,'')}.json`,JSON.stringify(res));
 console.log(Object.values(o).join(' '),`vw${m.vw} ${m.cols}x${m.rows} kart${m.kart} bos${m.bos} tasma${m.tasma} kirp%${m.kirp} yazi${m.min}(${m.minT}) adKesik[${m.adKesik}] 2x1[${k.filter(x=>x.s!='1x1').map(x=>x.id+x.s)}]`)};
try{
 const Q=`(()=>{const o=[];let bek=0;for(const t of document.querySelectorAll('#grid .tile')){if(getComputedStyle(t).display=='none')continue;const i=t.querySelector('.tile__art img'),r=t.getBoundingClientRect(),b=r.width/r.height;if(!i.complete||!i.naturalWidth){bek++;continue}const a=i.naturalWidth/i.naturalHeight,k=100*(1-Math.min(a/b,b/a));if(k>3)o.push(t.dataset.id+' %'+k.toFixed(0)+' '+i.currentSrc.split('/').pop().split('?')[0]+' srcset='+(/-wide/.test(i.srcset)?'wide':'sq'))}return{bek,o}})()`;
 for(const n of process.argv[3].split(',').map(Number)){N=n;for(const L of ['tr','en'])for(const[W,H]of SC){
  await open(W,H,L);await ev(`document.querySelectorAll('.tile__art img').forEach(i=>i.loading='eager')`);
  let out=[];const t0=Date.now();
  for(let i=0;i<40;i++){const q=await ev(Q);if(i==0||i==39)out.push((Date.now()-t0)+'ms bek'+q.bek+' kirpik['+q.o+']');if(i&&!q.bek&&!q.o.length){out.push((Date.now()-t0)+'ms TEMIZ');break}await new Promise(k=>setTimeout(k,150))}
  console.log(n,L,W,out.join(' | '));
  if(n==7&&L=='en'&&W==1180)await shot('n7-en-1180.png','#grid');
 }}
 console.log('BITTI')
}catch(e){console.log('HATA',e.stack)}finally{stop()}
