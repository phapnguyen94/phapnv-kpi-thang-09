const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const [k,u] of [['dec','nam-2026/'],['jan','']]){const p=await b.newPage({viewport:{width:1700,height:1000}});
await p.goto('file:///home/claude/phapnv-kpi-thang-09/'+u+'index.html');await p.waitForTimeout(4500);
for(const v of process.argv.slice(2)){await p.evaluate(v=>document.querySelector('#nav [data-view="'+v+'"]').click(),v);await p.waitForTimeout(1200);
console.log(k,v,await p.evaluate(()=>[...document.querySelectorAll('#content h1,#content h2,#content h3,#content .sec,#content .pnl-t,#content .section-title')].map(x=>x.innerText.replace(/\s+/g,' ').slice(0,60)).join(' | ')))}
await p.close()}
await b.close()})();
