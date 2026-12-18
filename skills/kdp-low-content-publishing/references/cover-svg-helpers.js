// Reusable SVG/HTML snippets from the Paw & Page Press covers (load into the REPL, then build cover HTML and print with page.pdf()).
// Set KDIR/TMPD yourself before use.
globalThis.COVFONTS='<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable.min.css"><link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&display=block" rel="stylesheet">';
globalThis.GOLD='<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6e3a8"/><stop offset=".45" stop-color="#d4a94f"/><stop offset=".7" stop-color="#f1d58e"/><stop offset="1" stop-color="#b3842f"/></linearGradient>';
globalThis.check=(c)=>`<svg width="11pt" height="11pt" viewBox="0 0 24 24" style="flex:none"><circle cx="12" cy="12" r="11" fill="${c}"/><path d="M7 12.5l3.2 3.2L17 9" stroke="#1b2235" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
globalThis.pawPattern=(id,col,op)=>`<pattern id="${id}" width="64" height="64" patternUnits="userSpaceOnUse" patternTransform="rotate(-18)"><g fill="${col}" opacity="${op}"><ellipse cx="16" cy="20" rx="5" ry="4.2"/><circle cx="10.5" cy="13.5" r="1.9"/><circle cx="14.2" cy="10.6" r="1.9"/><circle cx="18.3" cy="10.8" r="1.9"/><circle cx="21.6" cy="13.8" r="1.9"/><g transform="translate(32,32)"><ellipse cx="16" cy="20" rx="5" ry="4.2"/><circle cx="10.5" cy="13.5" r="1.9"/><circle cx="14.2" cy="10.6" r="1.9"/><circle cx="18.3" cy="10.8" r="1.9"/><circle cx="21.6" cy="13.8" r="1.9"/></g></g></pattern>`;

globalThis.dogArt2=()=>`<defs><radialGradient id="dFur" cx=".5" cy=".38" r=".7"><stop offset="0" stop-color="#f6cf8e"/><stop offset=".7" stop-color="#e3a553"/><stop offset="1" stop-color="#cf8d3c"/></radialGradient><linearGradient id="dEar" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c98a3a"/><stop offset="1" stop-color="#9b5f1f"/></linearGradient><linearGradient id="dBody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d99a45"/><stop offset="1" stop-color="#b8782c"/></linearGradient></defs>
<path d="M-135,175 C-135,100 -92,48 0,44 C92,48 135,100 135,175 Z" fill="url(#dBody)"/>
<path d="M-50,56 C-34,38 34,38 50,56 C58,100 36,150 0,166 C-36,150 -58,100 -50,56 Z" fill="#fbe9c8"/>
<path d="M-60,56 C-34,80 34,80 60,56 L57,72 C30,98 -30,98 -57,72 Z" fill="#c0392b"/>
<path d="M-56,62 C-30,84 30,84 56,62" stroke="#f1d58e" stroke-width="1.4" stroke-dasharray="3 3" fill="none"/>
<circle cx="0" cy="96" r="12.5" fill="url(#gold)"/>
<g transform="translate(0,97) scale(.55)" fill="#8a6420"><ellipse cx="0" cy="5" rx="7" ry="6"/><circle cx="-7.5" cy="-4" r="2.8"/><circle cx="-2.6" cy="-8" r="2.8"/><circle cx="2.6" cy="-8" r="2.8"/><circle cx="7.5" cy="-4" r="2.8"/></g>
<path d="M-56,-40 C-94,-44 -108,12 -92,58 C-84,80 -62,76 -56,52 C-50,22 -46,-8 -38,-32 Z" fill="url(#dEar)"/>
<path d="M56,-40 C94,-44 108,12 92,58 C84,80 62,76 56,52 C50,22 46,-8 38,-32 Z" fill="url(#dEar)"/>
<path d="M0,-74 C46,-74 68,-46 68,-6 C68,42 42,76 0,76 C-42,76 -68,42 -68,-6 C-68,-46 -46,-74 0,-74 Z" fill="url(#dFur)"/>
<path d="M0,-74 C16,-74 24,-60 22,-40 C20,-22 11,-12 0,-12 C-11,-12 -20,-22 -22,-40 C-24,-60 -16,-74 0,-74 Z" fill="#fadca6" opacity=".95"/>
<path d="M0,6 C34,6 46,28 44,46 C42,68 20,76 0,76 C-20,76 -42,68 -44,46 C-46,28 -34,6 0,6 Z" fill="#fdf0d6"/>
<ellipse cx="-27" cy="-6" rx="11" ry="12.5" fill="#2a1a10"/><ellipse cx="27" cy="-6" rx="11" ry="12.5" fill="#2a1a10"/>
<ellipse cx="-27" cy="-4" rx="8" ry="9.5" fill="#4a2c18"/><ellipse cx="27" cy="-4" rx="8" ry="9.5" fill="#4a2c18"/>
<circle cx="-23" cy="-11" r="4.2" fill="#fff"/><circle cx="31" cy="-11" r="4.2" fill="#fff"/>
<path d="M-40,-26 Q-27,-34 -14,-27" stroke="#b9792f" stroke-width="3.4" fill="none" stroke-linecap="round"/><path d="M40,-26 Q27,-34 14,-27" stroke="#b9792f" stroke-width="3.4" fill="none" stroke-linecap="round"/>
<path d="M-14,16 C-14,6 14,6 14,16 C14,27 5,32 0,32 C-5,32 -14,27 -14,16 Z" fill="#241610"/>
<path d="M0,32 L0,42 M0,42 Q-11,54 -23,44 M0,42 Q11,54 23,44" stroke="#241610" stroke-width="2.8" fill="none" stroke-linecap="round"/>
<path d="M-10,48 Q-10,70 0,70 Q10,70 10,48 Q0,54 -10,48 Z" fill="#ea7a82"/>
<ellipse cx="-44" cy="26" rx="8" ry="5" fill="#f08f86" opacity=".4"/><ellipse cx="44" cy="26" rx="8" ry="5" fill="#f08f86" opacity=".4"/>`;

globalThis.catArt2=()=>`<defs><radialGradient id="cFur" cx=".5" cy=".35" r=".75"><stop offset="0" stop-color="#f7b266"/><stop offset=".75" stop-color="#ee9a48"/><stop offset="1" stop-color="#d9822f"/></radialGradient><linearGradient id="cBody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e98f3f"/><stop offset="1" stop-color="#c8741f"/></linearGradient></defs>
<path d="M-132,175 C-132,100 -90,52 0,48 C90,52 132,100 132,175 Z" fill="url(#cBody)"/>
<path d="M-46,58 C-30,42 30,42 46,58 C54,100 34,150 0,166 C-34,150 -54,100 -46,58 Z" fill="#fff3e2"/>
<path d="M-58,58 C-32,80 32,80 58,58 L55,73 C30,97 -30,97 -55,73 Z" fill="#1f9d94"/>
<circle cx="0" cy="98" r="12" fill="url(#gold)"/><path d="M-12,98 h24" stroke="#b3842f" stroke-width="1.6"/>
<path d="M-64,-18 L-60,-98 L-12,-62 Z" fill="#e48c3a"/><path d="M64,-18 L60,-98 L12,-62 Z" fill="#e48c3a"/>
<path d="M-56,-30 L-54,-80 L-24,-58 Z" fill="#f5b3b3"/><path d="M56,-30 L54,-80 L24,-58 Z" fill="#f5b3b3"/>
<path d="M0,-70 C48,-70 76,-40 76,2 C76,46 44,74 0,74 C-44,74 -76,46 -76,2 C-76,-40 -48,-70 0,-70 Z" fill="url(#cFur)"/>
<path d="M-16,-68 L-9,-40 M0,-70 L0,-36 M16,-68 L9,-40" stroke="#b9661a" stroke-width="5.5" stroke-linecap="round"/>
<path d="M-76,-4 L-54,0 M-75,12 L-54,12 M-72,28 L-52,22 M76,-4 L54,0 M75,12 L54,12 M72,28 L52,22" stroke="#b9661a" stroke-width="4.6" stroke-linecap="round"/>
<path d="M0,12 C30,12 42,30 40,46 C38,64 18,72 0,72 C-18,72 -38,64 -40,46 C-42,30 -30,12 0,12 Z" fill="#fff3e2"/>
<ellipse cx="-28" cy="-2" rx="13" ry="14.5" fill="#33432f"/><ellipse cx="28" cy="-2" rx="13" ry="14.5" fill="#33432f"/>
<ellipse cx="-28" cy="-1" rx="11" ry="12.5" fill="#9fcf6e"/><ellipse cx="28" cy="-1" rx="11" ry="12.5" fill="#9fcf6e"/>
<ellipse cx="-28" cy="0" rx="4.6" ry="10" fill="#1d251f"/><ellipse cx="28" cy="0" rx="4.6" ry="10" fill="#1d251f"/>
<circle cx="-24" cy="-6" r="4" fill="#fff"/><circle cx="32" cy="-6" r="4" fill="#fff"/>
<path d="M-8,26 L8,26 L0,36 Z" fill="#e7838c" stroke="#e7838c" stroke-width="3.4" stroke-linejoin="round"/>
<path d="M0,37 L0,42 M0,42 Q-9,52 -18,44 M0,42 Q9,52 18,44" stroke="#5a3f33" stroke-width="2.6" fill="none" stroke-linecap="round"/>
<path d="M-26,34 L-96,24 M-26,41 L-94,44 M-24,47 L-86,62 M26,34 L96,24 M26,41 L94,44 M24,47 L86,62" stroke="#fff" stroke-width="2" stroke-linecap="round"/>
<ellipse cx="-48" cy="28" rx="8" ry="5" fill="#f08f86" opacity=".38"/><ellipse cx="48" cy="28" rx="8" ry="5" fill="#f08f86" opacity=".38"/>`;

// o.artSvg (vector, with artY/artS) OR o.imgData (raster, with imgW, imgTop)
globalThis.petCover3=(o)=>{
 const W=899.856,H=666,SP=17.856,BX=441,FX=BX+SP,TR=W-9,FW=TR-FX,CX=FX+FW/2,gold='#e9cd8a';
 const art = o.imgData
  ? `<img class="abs" src="${o.imgData}" style="left:${CX-o.imgW/2}pt;top:${o.imgTop}pt;width:${o.imgW}pt;height:${o.imgW}pt;-webkit-mask-image:radial-gradient(ellipse 50% 50% at 50% 50%, #000 62%, transparent 100%);mask-image:radial-gradient(ellipse 50% 50% at 50% 50%, #000 62%, transparent 100%)">`
  : '';
 return `<!doctype html><html><head>${COVFONTS}<style>@page{size:${W}pt ${H}pt;margin:0}*{margin:0;padding:0;box-sizing:border-box}html,body{width:${W}pt;height:${H}pt;-webkit-print-color-adjust:exact;print-color-adjust:exact}body{position:relative;overflow:hidden;background:${o.bg};font-family:"Pretendard Variable",sans-serif;color:#f4ecdc}.abs{position:absolute}.serif{font-family:"DM Serif Display",serif;font-weight:400}.tag{font-size:7.6pt;font-weight:700;letter-spacing:.32em;color:${gold};text-transform:uppercase}</style></head><body>
 <svg class="abs" style="left:0;top:0" width="${W}pt" height="${H}pt" viewBox="0 0 ${W} ${H}"><defs>${GOLD}${pawPattern('pp',gold,o.imgData?0.045:0.06)}
  <radialGradient id="glow" cx="${CX}" cy="${o.glowY||470}" r="280" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="${o.glow}" stop-opacity=".45"/><stop offset="1" stop-color="${o.glow}" stop-opacity="0"/></radialGradient>
  <radialGradient id="vig" cx=".5" cy=".42" r=".78"><stop offset="0" stop-color="#fff" stop-opacity=".04"/><stop offset="1" stop-color="#000" stop-opacity=".3"/></radialGradient></defs>
  <rect width="${W}" height="${H}" fill="url(#pp)"/><rect width="${W}" height="${H}" fill="url(#vig)"/>
  <rect x="${FX}" width="${W-FX}" height="${H}" fill="url(#glow)"/>
  <rect x="${BX}" width="${SP}" height="${H}" fill="${o.spine}"/>
  ${o.artSvg?`<g transform="translate(${CX},${o.artY}) scale(${o.artS})">${o.artSvg}</g>`:''}
  <g transform="translate(${BX+SP/2},${H/2}) rotate(90)"><text x="0" y="2.6" text-anchor="middle" font-family="Pretendard Variable" font-weight="800" font-size="7.2" letter-spacing="1.6" fill="url(#gold)">${o.spineText}</text></g>
  <g transform="translate(${BX+SP/2},${H-60}) scale(.42)" fill="url(#gold)"><ellipse cx="0" cy="5" rx="7" ry="6"/><circle cx="-7.5" cy="-4" r="2.8"/><circle cx="-2.6" cy="-8" r="2.8"/><circle cx="2.6" cy="-8" r="2.8"/><circle cx="7.5" cy="-4" r="2.8"/></g>
 </svg>
 ${art}
 <div class="abs" style="left:${FX}pt;width:${FW}pt;top:58pt;text-align:center">
  <div class="tag">Pet Health Record</div>
  <div class="serif" style="font-size:56pt;line-height:1;color:${gold};margin-top:13pt">${o.t1}</div>
  <div class="serif" style="font-size:30pt;line-height:1.08;color:${gold};margin-top:5pt">&amp; Vaccination Log Book</div>
  <div style="width:60pt;height:1.2pt;background:${gold};margin:13pt auto 0;opacity:.8"></div>
  <div style="font-size:9.6pt;font-weight:500;letter-spacing:.06em;margin-top:10pt;color:#efe4cc;line-height:1.55">${o.sub}</div>
 </div>
 <div class="abs" style="left:${FX}pt;width:${FW}pt;bottom:40pt;text-align:center;font-size:7pt;font-weight:700;letter-spacing:.36em;color:${gold}">PAW &amp; PAGE PRESS</div>
 <div class="abs" style="left:36pt;width:${BX-72}pt;top:58pt">
  <div class="tag">Pet Health Record</div>
  <div class="serif" style="font-size:25pt;line-height:1.12;color:${gold};margin-top:10pt">${o.backHead}</div>
  <div style="font-size:9.4pt;line-height:1.6;color:#efe4cc;margin-top:12pt">${o.backText}</div>
  <div style="margin-top:20pt;border:1pt solid rgba(233,205,138,.55);border-radius:8pt;padding:14pt 16pt;background:rgba(255,255,255,.05)">
   <div class="tag" style="font-size:7pt">What\u2019s inside</div>
   ${o.inside.map(x=>`<div style="display:flex;align-items:center;gap:8pt;margin-top:8.5pt;font-size:9.4pt;font-weight:600;color:#f4ecdc">${check(gold)}<span>${x}</span></div>`).join('')}
  </div>
  <div style="margin-top:16pt;font-family:'DM Serif Display',serif;font-size:12pt;font-style:italic;color:${gold}">${o.quote}</div>
 </div>
 <div class="abs tag" style="left:36pt;bottom:40pt;font-size:7pt;letter-spacing:.28em">6" \u00D7 9" \u00B7 110 pages</div>
 </body></html>`;
};
globalThis.DOGB={bg:'#1f2f4d',spine:'#172440',glow:'#5d7bb5',t1:'Dog Health',sub:'Vaccines \u00B7 Vet Visits \u00B7 Medications<br>Weight \u00B7 Walks \u00B7 Daily Care',spineText:'DOG HEALTH &amp; VACCINATION LOG',backHead:'Everything about your dog\u2019s health, in one place.',backText:'Bring it to every vet appointment, hand it to your pet sitter, or keep it by the food bowl. From puppy shots to senior check-ups, this log keeps the details you never want to forget.',inside:['Vaccination records &amp; reminders','20 vet visit logs','Normal vital signs &amp; routine care guide','Weight tracker &amp; 12 monthly health checks','12 weekly care logs','Walks, training &amp; grooming'],quote:'Your vet will thank you.'};
globalThis.CATB={bg:'#2c2340',spine:'#231b34',glow:'#8b6bc0',t1:'Cat Health',sub:'Vaccines \u00B7 Vet Visits \u00B7 Litter Box<br>Food \u00B7 Weight \u00B7 Spay / Neuter',spineText:'CAT HEALTH &amp; VACCINATION LOG',backHead:'The health record made just for cats.',backText:'Most pet logs are written for dogs. This one tracks what cat owners actually need: litter box habits, food and water, hairballs and spay/neuter recovery, plus every vaccine and vet visit.',inside:['Vaccination records &amp; reminders','Normal vital signs &amp; routine care guide','12 weekly litter box logs','12 weekly food &amp; water logs','Spay / neuter &amp; recovery record','Hairball, grooming &amp; play'],quote:'Cats hide illness well. Your notes don\u2019t.'};

globalThis.renderCover=async(html,W,H)=>{ await wc.evaluate((h)=>{document.open();document.write(h);document.close();},html);
 await wc.evaluate(async()=>{ await new Promise(r=>setTimeout(r,600)); await document.fonts.ready; await document.fonts.load('400 20px "DM Serif Display"'); for (const w of [500,600,700,800]) await document.fonts.load(`${w} 10px "Pretendard Variable"`); await Promise.all([...document.images].map(i=>i.decode().catch(()=>{}))); });
 return Buffer.from(await wc.pdf({width:W+'pt',height:H+'pt',printBackground:true,preferCSSPageSize:true,margin:{top:0,right:0,bottom:0,left:0}})); };
globalThis.ensureLibs=async()=>{ await wc.evaluate(async()=>{ if(window.PDFLib&&window.pdfjsLib) return; const load=src=>new Promise((res,rej)=>{const s=document.createElement('script');s.src=src;s.onload=res;s.onerror=rej;document.head.appendChild(s);}); await load('https://unpkg.com/pdf-lib@1.17.1/dist/pdf-lib.min.js'); await load('https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js'); pdfjsLib.GlobalWorkerOptions.workerSrc='https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js'; }); };
globalThis.fixAndFront=async(buf,W,H,fx,fw,h=760)=>{ await ensureLibs(); return await wc.evaluate(async([b,W,H,fx,fw,h])=>{ const d=await PDFLib.PDFDocument.load(Uint8Array.from(atob(b),c=>c.charCodeAt(0))); const pgs=d.getPages(); for(let i=pgs.length-1;i>0;i--) d.removePage(i); const p=d.getPages()[0]; p.setMediaBox(0,0,W,H); p.setCropBox(0,0,W,H); p.setTrimBox(0,0,W,H); p.setBleedBox(0,0,W,H); d.setTitle(''); d.setProducer('Paw & Page Press'); const bytes=await d.save(); let s=''; for(let i=0;i<bytes.length;i+=0x8000) s+=String.fromCharCode.apply(null,bytes.subarray(i,i+0x8000)); const out=btoa(s);
  const pd=await pdfjsLib.getDocument({data:bytes.slice()}).promise; const pg=await pd.getPage(1); const v1=pg.getViewport({scale:1}); const sc=h/v1.height; const vp=pg.getViewport({scale:sc}); const c=document.createElement('canvas'); c.width=vp.width;c.height=vp.height; await pg.render({canvasContext:c.getContext('2d'),viewport:vp}).promise; const cc=document.createElement('canvas'); cc.width=fw*sc; cc.height=vp.height; cc.getContext('2d').drawImage(c,fx*sc,0,fw*sc,vp.height,0,0,fw*sc,vp.height); return [out,cc.toDataURL('image/jpeg',0.88),v1.width,v1.height]; },[buf.toString('base64'),W,H,fx,fw,h]); };
