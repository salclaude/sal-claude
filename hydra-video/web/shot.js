const {chromium}=require('playwright');const [,,mode,...a]=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('console',m=>{if(m.type()=='error')console.log(m.text().slice(0,600))});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://127.0.0.1:8123/index.html?v='+(process.env.V||'')+'&h='+(process.env.HOOK||''));await p.waitForFunction('window.ready',null,{timeout:60000});
if(mode=='s'){for(const t of a){const s=Date.now();await p.evaluate(t=>seek(t),+t);await p.screenshot({path:`../output/semak_${t}.png`});console.log(t,Date.now()-s)}}
else{const [i,n,tot]=a.map(Number);for(let f=i;f<tot;f+=n){const o=`../${process.env.OUT||'frames'}/${String(f).padStart(4,'0')}.jpg`;if(require('fs').existsSync(o))continue;await p.evaluate(t=>seek(t),f/30);await p.screenshot({path:o,type:'jpeg',quality:96})}}
await b.close()})()
