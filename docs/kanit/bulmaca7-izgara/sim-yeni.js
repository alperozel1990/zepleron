// portal.js'teki gerçek place/widen ile 0-7 oyun, tüm kategoriler ve bütün tek/ikili sonuçlar
const fs=require('fs');const R=process.env.HOME+'/projects/zepleron-website-bulmaca7/';
const src=fs.readFileSync(R+'site/assets/portal/portal.js','utf8');
const a=src.indexOf('  function place('),b=src.indexOf('  function pack()');
const {place,widen}=new Function(src.slice(a,b)+';return{place,widen}')();
const G=JSON.parse(fs.readFileSync(R+'portal/games.json')).games,S={s:[1,1],m:[2,1],l:[2,2]};
const web=G.filter(g=>g.status=='web'&&g.tags[0]!='x'&&!YENI().includes(g.id)),tas=YENI().map(i=>G.find(g=>g.id==i));
function YENI(){return['tekrota','sontas','fener','korbuz','kilim','sozyolu','merdiven']}
function run(l,cols,ph){const can=l.map(()=>true),sz=l.map(g=>ph?S.s:S[g.tile||'s']);let k='dogal',p=widen(sz,can,cols);if(!p){k='duz';p=widen(l.map(()=>S.s),can,cols)}if(!p){k='bos';p=place(can.map(()=>S.m),cols)}return{k,...p}}
let bad=0,mx=0;
for(const[cols,ph]of[[2,1],[3,1],[3,0],[4,0],[6,0]])for(let n=0;n<=7;n++)for(const tag of['','puzzle','solo','strategy','online','card','arcade','racing','sim']){
 if(n&&tag&&!['puzzle','solo'].includes(tag))continue;
 let l=[...web,...tas.slice(0,n)];if(tag)l=l.filter(g=>g.tags.includes(tag));else if(ph)l=l.slice(1);
 const t=process.hrtime.bigint(),p=run(l,cols,ph);mx=Math.max(mx,Number(process.hrtime.bigint()-t)/1e6);
 if(p.at.some(i=>!['1x1','2x1','2x2'].includes(i.w+'x'+i.h)))bad++;
 const ch=p.at.map((i,x)=>[l[x].id,i,ph?S.s:S[l[x].tile||'s']]).filter(([,i,s])=>i.w!=s[0]||i.h!=s[1]).map(([d,i])=>d+' '+i.w+'x'+i.h);
 console.log(`c${cols}${ph?'tel':''} n${n} ${tag||'hepsi'} kart${l.length} satir${p.rows} bos${p.holes} ${p.k} [${ch}]`)}
console.log('izinsiz sekil',bad,'en uzun ms',mx.toFixed(1));
