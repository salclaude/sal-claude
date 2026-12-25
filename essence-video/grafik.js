// Langkah 2: teks & slide (DNA CHARMS: Cinzel emas, Cormorant, Great Vibes, ivory) -> PNG lutsinar setiap elemen
// Guna: node grafik.js <folder_font node_modules/@fontsource> <folder_kerja>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [FD,OUT]=process.argv.slice(2);const G=path.join(OUT,'g');fs.mkdirSync(G,{recursive:true});
const b64=(f,w,s='normal')=>{const p=`${FD}/${f}/files/${f}-latin-${w}-${s}.woff2`;return `data:font/woff2;base64,${fs.readFileSync(p).toString('base64')}`};
const ff=(n,f,w)=>`@font-face{font-family:'${n}';font-weight:${w};src:url(${b64(f,w)})}`;
const css=`${ff('Cinzel','cinzel',700)}${ff('Cinzel','cinzel',800)}${ff('Corm','cormorant-garamond',700)}${ff('GV','great-vibes',400)}${ff('Mont','montserrat',800)}${ff('Play','playfair-display',800)}${ff('Pop','poppins',800)}${ff('Pop','poppins',700)}${ff('Anton','anton',400)}${ff('Fred','fredoka',700)}
*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;background:transparent;font-family:Corm;text-align:center}
.e{position:absolute;left:60px;right:60px}
.sc{font:400 104px/1.05 GV;color:#fff1c8;filter:drop-shadow(0 3px 5px rgba(30,14,0,.9)) drop-shadow(0 0 16px rgba(30,14,0,.55))}
.ti{font:800 88px/1.08 Cinzel;filter:drop-shadow(0 4px 4px rgba(40,20,0,.95)) drop-shadow(0 0 18px rgba(30,14,0,.6))}
.ti span,.gold{background:linear-gradient(180deg,#fff3c4,#f0bd4e 50%,#cf8a1b);-webkit-background-clip:text;color:transparent}
.bo{font:700 64px/1.14 Corm;color:#fff;filter:drop-shadow(0 3px 4px rgba(20,10,0,.95)) drop-shadow(0 0 16px rgba(20,10,0,.7))}
.bo em{color:#ffe08a}
.pill{display:inline-block;padding:14px 38px;border-radius:99px;background:linear-gradient(180deg,#f2c15a,#c37a07);color:#fff;font:700 38px/1.1 Cinzel;letter-spacing:.1em;box-shadow:0 6px 16px rgba(60,30,0,.35)}
.cta{display:inline-block;padding:26px 54px;border-radius:99px;background:#E8263C;border:6px solid #fff;color:#fff;font:800 56px/1 Mont;box-shadow:0 10px 26px rgba(40,10,0,.5)}
.cert{display:inline-block;margin:0 9px;padding:14px 26px;border-radius:99px;border:3px solid #e3a932;background:rgba(255,250,240,.95);color:#8a5200;font:700 30px/1.1 Cinzel}
.sn{font:800 78px/1.1 Cinzel;color:#a8650a}.sn span{background:linear-gradient(180deg,#d99a26,#a35f05);-webkit-background-clip:text;color:transparent}
.sb{font:700 58px/1.16 Corm;color:#3b2a14}.ss{font:700 40px/1.2 Corm;color:#7a6542}
.plate{display:inline-block;padding:26px 46px 30px;border-radius:26px;background:rgba(255,250,240,.96);border:4px solid #e3a932;box-shadow:0 12px 30px rgba(30,14,0,.5);font:800 62px/1.12 Cinzel}.plate small{font-size:42px;color:#7a6542;letter-spacing:.08em}.plate span{background:linear-gradient(180deg,#d99a26,#a35f05);-webkit-background-clip:text;color:transparent}
.nt{font:700 28px/1 Corm;color:rgba(255,255,255,.85);filter:drop-shadow(0 2px 3px rgba(0,0,0,.6))}`;
const S={
 A:[['sc',250,'Kulit rasa dehidrasi?'],['ti',375,'<span>Apa langkah</span><br><span>yang kurang?</span>']],
 B:[['bo',262,'Muka berminyak,'],['bo',340,'tapi kulit rasa <em>ketat &amp; kering?</em>'],['bo',1315,'Mungkin kulit anda<br><em>perlukan air, bukan minyak.</em>']],
 C:[['ti',262,'<span>Hidrasi dulu.</span>'],['bo',1200,'Bila kulit cukup lembap,<br><em>ia terasa lebih selesa &amp; anjal.</em>'],['nt',1395,'Visual ilustrasi']],
 D:[['sc',245,'Kenalkan'],['x',1150,'<div class=plate><small>Concentrated</small><br><span>Hydrating Essence</span></div>']],
 E:[['ti',250,'<span style="font-size:80px">Apa ada</span><br><span style="font-size:80px">dalam ni?</span>'],['bo',1330,'<em>Jom baca kotaknya sama-sama</em>']],
 F:[['x',1010,'<div class=pill>Bahan 1/3</div>'],['sn',1105,'<span>2% Nano<br>Hyaluronic Acid</span>'],['sb',1300,'Bantu kulit terasa<br>lembap lebih lama']],
 G:[['x',1010,'<div class=pill>Bahan 2/3</div>'],['sn',1105,'<span>D-Panthenol<br>Vitamin B5</span>'],['sb',1300,'Bantu kulit terasa<br>tenang &amp; lembut']],
 H:[['x',1010,'<div class=pill>Bahan 3/3</div>'],['sn',1105,'<span>Leanor™<br>Ekstrak Buluh</span>'],['sb',1300,'Kaya silika, bantu kulit<br>nampak licin &amp; anjal']],
 I:[['sc',245,'Ringan, tak melekit'],['bo',372,'Pakai <em>selepas cuci muka,</em><br>urut lembut sampai meresap']],
 J:[['sc',240,'Sedia untuk kulit lembap?'],['x',1130,'<div class=cert>100% Vegan</div><div class=cert>Plant Based</div>'],['x',1225,'<div class=cta>TEKAN BEG KUNING</div>'],['bo',1360,'<em>Selagi stok masih ada</em>']],
};
// 6 hook: elemen A & B lain bagi setiap versi (hook.json)
const HK=JSON.parse(fs.readFileSync(path.join(__dirname,'hook.json')));
// Gaya tulisan setiap hook: font + warna + garisan tepi berbeza, semua tebal & jelas
const st=(w,c)=>`-webkit-text-stroke:${w}px ${c};paint-order:stroke fill;stroke-linejoin:round;`;
const none='background:none!important;-webkit-background-clip:border-box!important;';
const TH={
1:`.sc{font:800 60px/1.1 Mont;color:#fff;${st(12,'#111')}}.ti{font:800 82px/1.1 Mont;text-transform:uppercase}.ti span{${none}color:#FFE100;${st(16,'#111')}font-size:inherit!important}
.bo{font:800 48px/1.24 Mont;color:#fff;${st(12,'#111')}}.bo em{font-style:normal;color:#FFE100}.pill{font:800 38px/1.1 Mont;background:#111;color:#FFE100}.sn{font:800 68px/1.12 Mont}.sn span{${none}color:#111}.sb{font:800 46px/1.22 Mont;color:#8a5200}.plate{font:800 58px/1.15 Mont;background:#FFE100;border-color:#111}.plate span{${none}color:#111}.plate small{color:#111}.cert{font:800 30px/1.1 Mont;color:#111;background:#FFE100;border-color:#111}`,
2:`.sc{font:800 72px/1.1 Play;color:#fff;${st(8,'#5b1230')}}.ti{font:800 92px/1.08 Play}.ti span{${none}color:#FFC4D6;${st(12,'#5b1230')}font-size:inherit!important}
.bo{font:800 56px/1.2 Play;color:#fff;${st(9,'#5b1230')}}.bo em{color:#FFC4D6}.pill{font:800 38px/1.1 Play;background:#B3245A}.sn{font:800 74px/1.1 Play}.sn span{${none}color:#B3245A}.sb{font:800 52px/1.18 Play;color:#4a1328}.plate{font:800 66px/1.12 Play;background:#fff;border-color:#B3245A}.plate span{${none}color:#B3245A}.plate small{color:#4a1328}.cert{font:800 32px/1.1 Play;color:#B3245A;border-color:#B3245A;background:#fff}`,
3:`.sc{font:800 64px/1.1 Pop;letter-spacing:.03em;color:#111;${st(12,'#fff')}}.ti{font:800 82px/1.14 Pop;letter-spacing:.025em}.ti span{${none}color:#E8263C;${st(16,'#fff')}font-size:inherit!important}
.bo{font:800 48px/1.3 Pop;letter-spacing:.035em;color:#111;${st(10,'#fff')}}.bo em{font-style:normal;color:#E8263C}.pill{font:700 38px/1.1 Pop;background:#E8263C}.sn{font:800 70px/1.14 Pop}.sn span{${none}color:#111}.sb{font:700 48px/1.24 Pop;color:#E8263C}.plate{font:800 58px/1.16 Pop;background:#fff;border-color:#E8263C}.plate span{${none}color:#E8263C}.plate small{color:#111}.cert{font:700 30px/1.1 Pop;color:#E8263C;border-color:#E8263C;background:#fff}`,
4:`.sc{font:400 78px/1.1 Anton;color:#fff;letter-spacing:.02em;text-transform:uppercase;${st(12,'#06263a')}}.ti{font:400 100px/1.14 Anton;text-transform:uppercase;letter-spacing:.01em}.ti span{${none}color:#7DF3FF;${st(16,'#06263a')}font-size:inherit!important}
.bo{font:400 58px/1.26 Anton;color:#fff;letter-spacing:.02em;${st(12,'#06263a')}}.bo em{font-style:normal;color:#7DF3FF}.pill{font:400 40px/1.1 Anton;background:#0b5c7d}.sn{font:400 78px/1.14 Anton;text-transform:uppercase}.sn span{${none}color:#0b5c7d}.sb{font:400 52px/1.22 Anton;color:#06263a;letter-spacing:.02em}.plate{font:400 78px/1.16 Anton;background:#06263a;border-color:#7DF3FF}.plate span{${none}color:#7DF3FF}.plate small{color:#fff}.cert{font:400 32px/1.1 Anton;letter-spacing:.04em;color:#06263a;border-color:#0b5c7d;background:#DDFBFF}`,
5:`.sc,.bo{filter:none}.ti{filter:none}.sc{font:700 54px/1.1 Pop;color:#111}.ti{font:800 78px/1.32 Pop}.ti span{${none}background:#E8263C!important;color:#fff;padding:4px 26px;border-radius:16px;font-size:inherit!important;-webkit-box-decoration-break:clone}
.box{display:inline-block;background:#fff;border-radius:16px;padding:10px 26px;box-shadow:0 6px 18px rgba(0,0,0,.35)}.bo{font:700 46px/1.26 Pop;color:#111}.bo em{font-style:normal;color:#E8263C}.nt{color:#fff}.pill{font:700 38px/1.1 Pop;background:#E8263C}.sn{font:800 66px/1.34 Pop}.sn span{${none}background:#111!important;color:#fff;padding:4px 24px;border-radius:16px;-webkit-box-decoration-break:clone}.sb{font:700 48px/1.22 Pop;color:#111}.plate{font:800 58px/1.16 Pop;background:#E8263C;border-color:#fff}.plate span{${none}color:#fff}.plate small{color:#fff}.cert{font:700 30px/1.1 Pop;color:#fff;border-color:#fff;background:#111}`,
6:`.sc{font:700 74px/1.1 Fred;color:#fff;${st(14,'#1f5a2a')}}.ti{font:700 100px/1.06 Fred}.ti span{${none}color:#F4FF7A;${st(18,'#1f5a2a')}font-size:inherit!important}
.bo{font:700 58px/1.16 Fred;color:#fff;${st(14,'#1f5a2a')}}.bo em{font-style:normal;color:#F4FF7A}.pill{font:700 40px/1.1 Fred;background:#2f7d3c}.sn{font:700 80px/1.08 Fred}.sn span{${none}color:#1f5a2a}.sb{font:700 54px/1.14 Fred;color:#3b2a14}.plate{font:700 70px/1.1 Fred;background:#F4FF7A;border-color:#1f5a2a}.plate span{${none}color:#1f5a2a}.plate small{color:#1f5a2a}.cert{font:700 34px/1.1 Fred;color:#1f5a2a;border-color:#1f5a2a;background:#F4FF7A}`};
const seal=`<div style="position:absolute;left:20px;top:20px;width:400px;height:400px"><svg width=400 height=400 viewBox="0 0 200 200"><defs><path id=p d="M100 100m-79 0a79 79 0 1 1 158 0a79 79 0 1 1 -158 0"/><path id=q d="M100 100m-77 0a77 77 0 1 1 154 0"/></defs>`;
const BADGE={dermatologist:seal+`<circle cx=100 cy=100 r=98 fill="#fff"/><circle cx=100 cy=100 r=62 fill="#111"/><g fill=none stroke="#111"><text font-family=Mont font-weight=800 font-size=21.5 fill="#111" stroke=none><textPath href="#p" textLength=478 startOffset=0>DERMATOLOGIST TESTED •</textPath></text></g>
<g stroke="#fff" stroke-width=6 fill=none stroke-linecap=round><path d="M72 134H128M100 134V122M108 82a24 24 0 0 1 -6 42M80 122H102"/><path d="M96 66L84 98" stroke-width=15 /><path d="M100 56L98 61" stroke-width=9 /><path d="M74 104L92 111"/></g></svg></div>`,
uthm:seal+`<circle cx=100 cy=100 r=96 fill="#fff" stroke="#c9973a" stroke-width=5 /><text font-family=Mont font-weight=800 font-size=18 fill="#111"><textPath href="#q" startOffset=50% text-anchor=middle>CLINICALLY TESTED</textPath></text><image href="data:image/png;base64,${fs.readFileSync(path.join(__dirname,'aset/uthm.png')).toString('base64')}" x=46 y=52 width=108 height=99 /></svg></div>`};
// Slide ivory berbingkai emas + tetingkap lengkung
const slide=`<svg width=1080 height=1920 xmlns="http://www.w3.org/2000/svg"><defs>
<radialGradient id=a cx=.5 cy=.32 r=.85><stop offset=0 stop-color="#fffdf7"/><stop offset=.55 stop-color="#fdf3da"/><stop offset=1 stop-color="#f1d79b"/></radialGradient>
<linearGradient id=g x1=0 y1=0 x2=1 y2=1><stop offset=0 stop-color="#f8dc8e"/><stop offset=.35 stop-color="#c98a1e"/><stop offset=.6 stop-color="#fff0b8"/><stop offset=1 stop-color="#b8700a"/></linearGradient>
<filter id=s x=-20% y=-20% width=140% height=140%><feGaussianBlur stdDeviation=22 /></filter></defs>
<rect width=1080 height=1920 fill="url(#a)"/>
<rect x=34 y=34 width=1012 height=1852 rx=40 fill=none stroke="url(#g)" stroke-width=4 /><rect x=50 y=50 width=980 height=1820 rx=30 fill=none stroke="url(#g)" stroke-width=1.5 />
<text x=540 y=205 text-anchor=middle font-family=Cinzel font-weight=700 font-size=46 letter-spacing=14 fill="#a8650a">CHARMS</text>
<path d="M210 960V580a330 330 0 0 1 660 0V960Z" fill="#7a4a00" opacity=.35 filter="url(#s)" transform="translate(0 18)"/>
<path d="M196 974V580a344 344 0 0 1 688 0V974Z" fill="url(#g)"/>
<g stroke="#d99a26" stroke-width=3 fill=none><path d="M330 1480H500M580 1480H750"/></g><path d="M540 1462c10 14 16 21 16 29a16 16 0 0 1-32 0c0-8 6-15 16-29Z" fill="#d99a26"/>
<text x=540 y=1560 text-anchor=middle font-family=Corm font-weight=700 font-size=40 fill="#7a6542">Concentrated Hydrating Essence</text></svg>`;
// Gambar buluh (ilustrasi vektor berlapis)
let r=7;const R=()=>(r=(r*16807)%2147483647)/2147483647;
const stalk=(x,w,o,bl,c)=>{let s=`<g opacity=${o} filter="url(#b${bl})">`;let y=-60-R()*160;while(y<900){const h=190+R()*70;
 s+=`<path d="M${x} ${y+6}q${w*.05} ${h/2} 0 ${h-12}q${w/2} 12 ${w} 0q${-w*.05} ${-h/2} 0 ${-(h-12)}q${-w/2} 12 ${-w} 0Z" fill="url(#st${c})"/><path d="M${x-4} ${y+h-6}q${w/2+4} 16 ${w+8} 0v9q${-w/2-4} 16 ${-w-8} 0Z" fill="#e6efb0" opacity=.8 /><path d="M${x+w*.24} ${y+24}q${w*.03} ${h/2-20} 0 ${h-48}" stroke="#fff" stroke-width=${w*.07} opacity=.38 stroke-linecap=round fill=none />`;y+=h}return s+'</g>'};
const leaf=(x,y,l,a,o,bl,k)=>`<g transform="translate(${x} ${y}) rotate(${a})" opacity=${o} filter="url(#b${bl})"><path d="M0 0C${l*.2} ${-l*.13} ${l*.62} ${-l*.12} ${l} 0C${l*.62} ${l*.1} ${l*.2} ${l*.11} 0 0Z" fill="url(#lf${k})"/><path d="M0 0Q${l*.5} ${-l*.02} ${l*.96} 0" stroke="#eef6c0" stroke-width=2.4 opacity=.7 fill=none /></g>`;
const dew=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})"><ellipse cx=3 cy=8 rx=19 ry=15 fill="#1d3d08" opacity=.35 filter="url(#b1)"/><circle r=17 fill="url(#dw)"/><ellipse cx=-6 cy=-7 rx=5 ry=3.4 fill="#fff" transform="rotate(-35 -6 -7)"/><path d="M-9 8a12 12 0 0 0 19-3" stroke="#fff" stroke-width=2.4 opacity=.75 fill=none stroke-linecap=round /></g>`;
const bam=`<svg width=720 height=800 viewBox="0 0 720 800" xmlns="http://www.w3.org/2000/svg"><defs>
<radialGradient id=bg cx=.62 cy=.25 r=1><stop offset=0 stop-color="#fffbd8"/><stop offset=.4 stop-color="#dfe99c"/><stop offset=1 stop-color="#6f9a35"/></radialGradient>
${[['#4f7d1f','#b9d765','#5d8a26'],['#2f6212','#9cc94a','#3a6e17']].map((c,i)=>`<linearGradient id=st${i}><stop offset=0 stop-color="${c[0]}"/><stop offset=.36 stop-color="${c[1]}"/><stop offset=1 stop-color="${c[2]}"/></linearGradient><linearGradient id=lf${i} x1=0 y1=0 x2=1 y2=.3><stop offset=0 stop-color="${c[0]}"/><stop offset=.6 stop-color="${c[1]}"/><stop offset=1 stop-color="${c[2]}"/></linearGradient>`).join('')}
<radialGradient id=dw cx=.6 cy=.7 r=.75><stop offset=0 stop-color="#fff" stop-opacity=.85 /><stop offset=.6 stop-color="#d9efae" stop-opacity=.45 /><stop offset=1 stop-color="#35600f" stop-opacity=.6 /></radialGradient>
${[0.01,1,4,12].map((v,i)=>`<filter id=b${i} x=-50% y=-50% width=200% height=200%><feGaussianBlur stdDeviation=${v} /></filter>`).join('')}</defs><rect width=720 height=800 fill="url(#bg)"/>
${stalk(60,46,.45,3,0)}${stalk(300,40,.4,3,0)}${stalk(600,60,.5,3,0)}${leaf(420,60,300,150,.5,3,0)}${leaf(80,300,320,20,.4,3,0)}
${stalk(470,84,.95,1,0)}${stalk(180,108,1,0,1)}
${leaf(280,250,330,-28,1,0,1)}${leaf(280,255,360,14,1,0,0)}${leaf(276,262,270,52,1,0,1)}${leaf(186,470,230,205,1,0,0)}${leaf(186,478,250,160,1,0,1)}${leaf(552,520,230,40,1,1,0)}${leaf(552,515,240,-20,1,1,1)}
${leaf(720,40,360,150,.95,1,1)}${leaf(720,800,420,215,.9,2,0)}
${dew(410,192,1)}${dew(480,300,1.25)}${dew(545,330,.7)}${dew(352,352,.9)}${dew(90,440,.9)}${dew(235,120,.8)}</svg>`;
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
 const put=async h=>{await pg.setContent(`<style>${css}</style>${h}`);await pg.evaluate(()=>document.fonts.ready)};
 for(const n of [0,...Object.keys(TH)]){const D=n?`${G}/t${n}`:G;fs.mkdirSync(D,{recursive:true});const X={...S};
  if(n){const h=HK[n];X.A=[['sc',250,h.sc],['ti',345,h.ti.map(t=>`<span>${t}</span>`).join('<br>')]];X.B=[['bo',258,h.b[0]],['bo',n==5?345:338,h.b[1]],['bo',1305,h.b[2]]];X.D=[['sc',245,'Kenalkan'],X.D[1]];X.I=[X.I[0],['bo',352,X.I[1][2]]]}
  for(const k in X){const els=X[k];await put(`<style>${n?TH[n]:''}</style>`+els.map(([c,y,t],i)=>`<div class="e ${c}" id=e${i} style="top:${y}px">${n==5&&(c=='sc'||c=='bo')?`<div class=box>${t}</div>`:t}</div>`).join(''));
   for(let i=0;i<els.length;i++){await pg.evaluate(i=>document.querySelectorAll('.e').forEach((e,j)=>e.style.visibility=i==j?'visible':'hidden'),i);
    const w=await pg.evaluate(i=>{const r=document.createRange();r.selectNodeContents(document.getElementById('e'+i));const b=r.getBoundingClientRect();return[b.left,b.right,b.top,b.bottom].map(Math.round)},i);
    if(w[1]-w[0]>930)console.log('LEBAR',n,k,i,w,els[i][2]);const hh=await pg.evaluate(i=>document.getElementById('e'+i).getBoundingClientRect().height,i);if(hh>(els[i][2].split('<br>').length)*150+40)console.log('PATAH?',n,k,i,hh);
    await pg.screenshot({path:`${D}/${k}${i}.png`,omitBackground:true})}}}
 for(const b in BADGE){await put(BADGE[b]);await pg.screenshot({path:`${G}/badge_${b}.png`,omitBackground:true,clip:{x:20,y:20,width:400,height:400}})}
 await put(slide);await pg.screenshot({path:`${G}/slide.png`});
 await put(`<div style="width:720px;height:800px">${bam}</div>`);await pg.screenshot({path:`${G}/buluh.png`,clip:{x:0,y:0,width:720,height:800}});
 // cover gaya DNA: kotak putih, bingkai cyan + merah jambu
 for(const [f,t] of [['cover','KULIT DEHIDRASI:<br>APA LANGKAH<br>YANG KURANG?'],...Object.keys(HK).map(n=>[`h${n}cover`,HK[n].cover])]){await put(`<div style="position:absolute;left:0;right:0;top:1310px"><div style="display:inline-block;padding:30px 44px;background:#fff;border-radius:22px;box-shadow:-7px -7px 0 #25F4EE,7px 7px 0 #FE2C55,0 18px 40px rgba(0,0,0,.35);font:800 64px/1.2 Mont;color:#111">${t}</div></div>`);await pg.screenshot({path:`${G}/${f}.png`,omitBackground:true});}
 await b.close()})();
