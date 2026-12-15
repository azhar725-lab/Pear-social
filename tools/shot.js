// node tools/shot.js OUTDIR N   -> OUTDIR/ig-1.png.., tt-1.png..  (needs playwright-core and Chrome/Chromium)
const { chromium } = require('playwright-core'); const path=require('path'); const fs=require('fs');
const out=path.resolve(process.argv[2]); const N=+process.argv[3];
const exe=['/usr/bin/google-chrome','/usr/bin/chromium','/usr/bin/chromium-browser'].find(p=>fs.existsSync(p));
(async()=>{const b=await chromium.launch({executablePath:exe,args:['--no-sandbox']});const p=await b.newPage();
for(const [pre,h] of [['ig',1350],['tt',1920]]) for(let i=1;i<=N;i++){await p.setViewportSize({width:1080,height:h});
await p.goto('file://'+out+'/html/'+pre+'-'+i+'.html');await p.evaluate(()=>document.fonts.ready);
const ov=await p.evaluate(()=>{const r=document.querySelector('body>div');return r.scrollHeight-r.clientHeight});if(ov>0)console.log('OVERFLOW',pre,i,ov);
await p.screenshot({path:out+'/'+pre+'-'+i+'.png'});}await b.close();})();
