{
const fig=document.querySelector('.fig');
const L=JSON.parse(fig.dataset.l);
const svg=fig.querySelector('svg');
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const INK='#0E1B2C',GO='#1E8E4E',STOP='#D3372B',AMB='#F5B400';
const pill=(x,y,w,ic,txt,col,id)=>`<g transform="translate(${x} ${y})"><rect width="${w}" height="44" rx="6" fill="#fff" stroke="${col}" stroke-width="1.5"/><rect width="5" height="44" rx="2" fill="${col}"/><g transform="translate(16 12)" fill="none" stroke="${INK}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">${ic}</g><text x="46" y="27">${txt}</text></g>`;
const icMon='<rect x="0" y="0" width="20" height="14" rx="2"/><path d="M6 19h8M10 14v5M4 10l4-4 3 3 5-5"/>';
const icGrid='<path d="M10 0L4 20M10 0l6 20M5.5 14h9M7 8h6M2 4h16M10 0v4"/>';
const icCloud='<path d="M5 17h11a4 4 0 0 0 .5-8A6 6 0 0 0 5 8a4.5 4.5 0 0 0 0 9z"/>';
function inverter(x,y,s){const w=120*s,h=150*s;return `<g transform="translate(${x} ${y})">
<rect x="6" y="8" width="${w}" height="${h}" rx="8" fill="${INK}" opacity=".08"/>
<rect width="${w}" height="${h}" rx="8" fill="#fff" stroke="${INK}" stroke-width="1.6"/>
<path d="M${w-22*s} 0v${h}" stroke="${INK}" stroke-width="1"/>
${[...Array(9)].map((_,i)=>`<path d="M${w-18*s} ${14*s+i*14*s}h${14*s}" stroke="${INK}" stroke-opacity=".45" stroke-width="1.2"/>`).join('')}
<rect x="${16*s}" y="${20*s}" width="${56*s}" height="${26*s}" rx="3" fill="${INK}"/>
<path d="M${22*s} ${38*s}l${8*s}-${8*s} ${8*s} ${5*s} ${12*s}-${9*s}" fill="none" stroke="${AMB}" stroke-width="1.5"/>
<circle cx="${84*s}" cy="${33*s}" r="${4*s}" fill="${GO}"/>
<rect x="${16*s}" y="${58*s}" width="${56*s}" height="${30*s}" rx="2" fill="none" stroke="${INK}" stroke-opacity=".35"/>
${[0,1,2].map(i=>`<path d="M${21*s} ${(65+i*8)*s}h${(i==0?40:30)*s}" stroke="${INK}" stroke-opacity=".35" stroke-width="1.4"/>`).join('')}
<circle cx="${70*s}" cy="${h-36*s}" r="${9*s}" fill="none" stroke="${INK}" stroke-width="1.3"/><path d="M${64*s} ${h-36*s}h${12*s}" stroke="${INK}" stroke-width="2.4" stroke-linecap="round"/>
<rect x="${16*s}" y="${h-28*s}" width="${18*s}" height="${14*s}" rx="2" fill="${AMB}" stroke="${INK}" stroke-width="1.3"/>
<rect x="${40*s}" y="${h-28*s}" width="${14*s}" height="${14*s}" rx="2" fill="none" stroke="${INK}" stroke-width="1.3" stroke-dasharray="3 2"/>
${[0,1,2].map(i=>`<path d="M${(18+i*14)*s} ${h}v${5*s}h${8*s}v-${5*s}" fill="#fff" stroke="${INK}" stroke-width="1.2"/>`).join('')}
</g>`}
function device(x,y,s){const w=92*s,h=118*s;return `<g transform="translate(${x} ${y})">
<rect x="-28" y="${h/2-9*s}" width="${w+56}" height="${18*s}" fill="#D7DBD6" stroke="${INK}" stroke-width="1"/>
${[...Array(Math.round((w+56)/18))].map((_,i)=>`<rect x="${-22+i*18}" y="${h/2-3*s}" width="9" height="${6*s}" rx="2" fill="#B9BFB8"/>`).join('')}
<rect x="5" y="7" width="${w}" height="${h}" rx="5" fill="${INK}" opacity=".12"/>
<rect width="${w}" height="${h}" rx="5" fill="#EEF0ED" stroke="${INK}" stroke-width="1.6"/>
<rect x="${12*s}" y="${18*s}" width="${w-24*s}" height="${h-36*s}" rx="3" fill="#fff" stroke="${INK}" stroke-width="1.2"/>
${[0,1,2,3].map(i=>`<rect x="${(14+i*17)*s}" y="${4*s}" width="${12*s}" height="${10*s}" rx="1.5" fill="#fff" stroke="${INK}"/><circle cx="${(20+i*17)*s}" cy="${9*s}" r="${2.6*s}" fill="none" stroke="${INK}"/>`).join('')}
<rect x="${12*s}" y="${18*s}" width="${w-24*s}" height="${30*s}" fill="${AMB}"/>
<image href="${fig.dataset.mark}" x="${w/2-12*s}" y="${21*s}" width="${24*s}" height="${24*s}"/>
${[GO,AMB,STOP].map((c,i)=>`<circle cx="${(26+i*14)*s}" cy="${62*s}" r="${3.6*s}" fill="${c}"/>`).join('')}
${[0,1,2].map(i=>`<rect x="${(14+i*17)*s}" y="${h-14*s}" width="${12*s}" height="${10*s}" rx="1.5" fill="#fff" stroke="${INK}"/><circle cx="${(20+i*17)*s}" cy="${h-9*s}" r="${2.6*s}" fill="none" stroke="${INK}"/>`).join('')}
<rect x="${w-26*s}" y="${h-15*s}" width="${16*s}" height="${12*s}" rx="2" fill="#fff" stroke="${INK}"/>
</g>`}
function barrier(x,y){return `<g transform="translate(${x} ${y})"><circle r="13" fill="#fff" stroke="${STOP}" stroke-width="2"/><path d="M-5-5l10 10M5-5l-10 10" stroke="${STOP}" stroke-width="2.4" stroke-linecap="round"/></g>`}
function dots(id,col,rev,dur,begin){if(calm)return '';return `<circle r="4.5" fill="${col}"><animateMotion dur="${dur}s" begin="${begin}s" repeatCount="indefinite" keyPoints="${rev?'1;0':'0;1'}" keyTimes="0;1" calcMode="linear"><mpath href="#${id}"/></animateMotion></circle>`}
function draw(){
 const W=fig.clientWidth,H=fig.clientHeight;let o='';
 if(W>=640){
  const s=Math.max(.75,Math.min(1.1,W/820));
  const iw=120*s,ih=150*s,ix=Math.max(36,W*.06),iy=H/2-ih/2-18;
  const dw=92*s,dh=118*s,dx=Math.round(W*.42-dw/2),dy=H/2-dh/2-10;
  const pw=Math.min(220,Math.max(184,W*.25)),px=W-pw-28;
  const ys=[H*.2,H*.5,H*.8].map(v=>v-22);
  const px0=ix+25*s,py0=iy+ih-14*s,wy=Math.max(iy+ih,dy+dh)+30,t1=dx+20*s,t2=dx+37*s,r=10;
  [[px0-4,t1,AMB,0],[px0+4,t2,INK,8]].forEach(([x0,x1,c,off])=>{o+=`<path d="M${x0} ${py0} V${wy+off-r} Q${x0} ${wy+off} ${x0+r} ${wy+off} H${x1-r} Q${x1} ${wy+off} ${x1} ${wy+off-r} V${dy+dh-6*s}" fill="none" stroke="${c}" stroke-width="2.6"/>`});
  o+=`<text x="${(px0+t1)/2}" y="${wy+32}" text-anchor="middle" class="sm">${L.bus}</text>`;
  {const n=Math.max(4,Math.round(W/150));for(let i=0;i<n;i++){const x=(i+.5)*W/n;o+=`<text x="${x}" y="16" text-anchor="middle" class="z">${i+1}</text>`;if(i)o+=`<path d="M${i*W/n} 0v8" stroke="${INK}" stroke-opacity=".4"/>`}
   ['A','B','C'].forEach((c,i)=>{o+=`<text x="10" y="${(i+.5)*H/3+4}" text-anchor="middle" class="z">${c}</text>`;if(i)o+=`<path d="M0 ${i*H/3}h7" stroke="${INK}" stroke-opacity=".4"/>`})}
  const rx=dx+dw,ry=dy+dh*.5;
  ys.forEach((y,i)=>{const ty=y+22,c=i<2?GO:STOP,dash=i<2?'':'stroke-dasharray="7 6"';
   o+=`<path id="p${i}" d="M${rx} ${ry} C${rx+(px-rx)*.5} ${ry} ${rx+(px-rx)*.5} ${ty} ${px} ${ty}" fill="none" stroke="${c}" stroke-width="2.6" ${dash}/>`;});
  o+=dots('p0',GO,0,2.6,0)+dots('p1',GO,1,2.2,.6)+dots('p1',GO,0,3.1,1.4);
  if(!calm)o+=`<circle r="4.5" fill="${STOP}"><animateMotion dur="2.4s" repeatCount="indefinite" keyPoints="1;0.42" keyTimes="0;1" calcMode="linear"><mpath href="#p2"/></animateMotion><animate attributeName="opacity" values="1;1;0" keyTimes="0;.85;1" dur="2.4s" repeatCount="indefinite"/></circle>`;
  o+=inverter(ix,iy,s)+device(dx,dy,s)+barrier(rx+(px-rx)*.5-0,(ry+ys[2]+22)/2+ (ys[2]+22-ry)*.0);
  o+=`<text x="${ix+iw/2}" y="${iy-12}" text-anchor="middle">${L.inv}</text>`;
  o+=`<text x="${dx+dw/2}" y="${dy-30}" text-anchor="middle" font-weight="600">Vilkio</text><text x="${dx+dw/2}" y="${dy-13}" text-anchor="middle" class="sm">${L.din}</text>`;
  o+=pill(px,ys[0],pw,icMon,L.mon,GO)+pill(px,ys[1],pw,icGrid,L.grid,GO)+pill(px,ys[2],pw,icCloud,L.cloud,STOP);
  o+=`<text x="${px}" y="${ys[0]-10}" class="sm">${L.allowed}</text><text x="${px}" y="${ys[2]+62}" class="sm">${L.blocked}</text>`;
 }else{
  const s=.85,iw=120*s,ih=150*s,ix=24,iy=34;
  const dw=92*s,dh=118*s,dx=W-dw-40,dy=iy+ih/2-dh/2+6;
  {const y=dy+dh*.8;o+=`<path d="M${ix+iw} ${y} H${dx}" fill="none" stroke="${AMB}" stroke-width="2.6"/><text x="${(ix+iw+dx)/2}" y="${y+20}" text-anchor="middle" class="sm">RS485</text>`}
  const tx=dx+dw/2,ty0=dy+dh+6,px=16,pw=tx-px-44,ys=[ty0+40,ty0+104,ty0+168];
  ys.forEach((y,i)=>{const c=i<2?GO:STOP,dash=i<2?'':'stroke-dasharray="7 6"',x=tx-10+i*10,cy=y+22;o+=`<path id="p${i}" d="M${x} ${ty0} V${cy-10} Q${x} ${cy} ${x-10} ${cy} H${px+pw}" fill="none" stroke="${c}" stroke-width="2.6" ${dash}/>`});
  o+=dots('p0',GO,0,2.6,0)+dots('p1',GO,1,2.4,.5);
  o+=inverter(ix,iy,s)+device(dx,dy,s)+barrier(px+pw+(tx-px-pw)/2-4,ys[2]+22);
  o+=`<text x="${ix}" y="${iy-12}">${L.inv}</text><text x="${dx+dw}" y="${iy-12}" text-anchor="end" font-weight="600">Vilkio</text>`;
  o+=pill(px,ys[0],pw,icMon,L.mon,GO)+pill(px,ys[1],pw,icGrid,L.grid,GO)+pill(px,ys[2],pw,icCloud,L.cloud,STOP);
 }
 svg.setAttribute('viewBox',`0 0 ${W} ${H}`);svg.innerHTML=o;
}
const ro=new ResizeObserver(draw);ro.observe(fig);
const f=document.getElementById('pilot-form');
f.addEventListener('submit',async e=>{e.preventDefault();
 const btn=f.querySelector('button'),label=btn.textContent;btn.disabled=true;btn.textContent=f.dataset.wait;f.classList.remove('sent','failed');
 const d=Object.fromEntries(new FormData(f));
 d._subject=f.dataset.subject+': '+(f.elements[2].value||'').trim();d._template='table';d._captcha='false';d.page=location.pathname;
 try{const r=await fetch('https://formsubmit.co/ajax/hello@vilkio.com',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(d)});
  const j=await r.json().catch(()=>({}));if(!r.ok||String(j.success)==='false')throw new Error(j.message||r.status);
  f.classList.add('sent');f.reset();}
 catch(err){f.classList.add('failed');console.warn(err)}
 finally{btn.disabled=false;btn.textContent=label}});
}
