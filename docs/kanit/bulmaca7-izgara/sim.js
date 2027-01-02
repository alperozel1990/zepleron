// eski pack() kopyası: şekilleri listeler
const fs=require('fs');const R=process.env.HOME+'/projects/zepleron-website-bulmaca7/';
let G=JSON.parse(fs.readFileSync(R+'portal/games.json')).games;
const SPAN={s:[1,1],m:[2,1],l:[2,2]};
function pack(list,cols,phone){
 const items=list.map(g=>{const [w,h]=phone?[1,1]:SPAN[g.tile||'s'];return{id:g.id,w:Math.min(w,cols),h,r:0,c:0}});
 const cells=[];const free=(r,c)=>c<cols&&!(cells[r]&&cells[r][c]);
 const fits=(r,c,w,h)=>{for(let y=r;y<r+h;y++)for(let x=c;x<c+w;x++)if(!free(y,x))return false;return true};
 const put=it=>{for(let y=it.r;y<it.r+it.h;y++){cells[y]=cells[y]||[];for(let x=it.c;x<it.c+it.w;x++)cells[y][x]=it}};
 for(const it of items){p:for(let r=0;;r++)for(let c=0;c+it.w<=cols;c++)if(fits(r,c,it.w,it.h)){it.r=r;it.c=c;put(it);break p}}
 const rows=cells.length;const holes=[];for(let r=0;r<rows;r++)for(let c=0;c<cols;c++)if(free(r,c))holes.push([r,c]);
 const h0=holes.length;
 for(let guard=rows*cols;guard>0;guard--){let hole=null;for(let r=0;r<rows&&!hole;r++)for(let c=0;c<cols;c++)if(free(r,c)){hole=[r,c];break}
  if(!hole)break;const[r,c]=hole,l=c>0&&cells[r][c-1],u=r>0&&cells[r-1][c];
  const gr=i=>{for(let y=i.r;y<i.r+i.h;y++)if(!free(y,i.c+i.w))return false;i.w++;put(i);return true};
  const gd=i=>{if(i.r+i.h>=rows)return false;for(let x=i.c;x<i.c+i.w;x++)if(!free(i.r+i.h,x))return false;i.h++;put(i);return true};
  if(!(l&&gr(l))&&!(u&&gd(u)))break}
 return{rows,h0,holes,items}}
const web=G.filter(g=>g.status=='web'),tas=G.filter(g=>g.status=='taslak');
for(const [cols,ph] of [[2,1],[3,1],[3,0],[4,0],[6,0]])for(let n=0;n<=7;n++){
 for(const tag of ['','puzzle','solo','strategy','online','card','arcade','racing','sim']){
 let l=[...web,...tas.slice(0,n)];if(tag)l=l.filter(g=>g.tags.includes(tag));else if(ph)l=l.slice(1);
 if(n&&tag&&!['puzzle','solo'].includes(tag))continue;
 const p=pack(l,cols,ph);const odd=p.items.filter(i=>!['1x1','2x1','2x2'].includes(i.w+'x'+i.h)).map(i=>i.id+' '+i.w+'x'+i.h);
 const grown=p.items.filter((i,k)=>{const[w,h]=ph?[1,1]:SPAN[l[k].tile||'s'];return i.w!=w||i.h!=h}).map(i=>i.id+' '+i.w+'x'+i.h);
 console.log(`c${cols}${ph?'tel':''} n${n} ${tag||'hepsi'} kart${l.length} delik${JSON.stringify(p.holes)} buyuyen[${grown}] ${odd.length?'KIRPIK:'+odd:''}`)}}
