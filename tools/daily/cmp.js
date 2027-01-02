const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const R={};
for(const [k,u] of [['dec','nam-2026/'],['jan','']]){const p=await b.newPage({viewport:{width:1700,height:1000}});
await p.goto('file:///home/claude/phapnv-kpi-thang-09/'+u+'index.html');await p.waitForTimeout(4500);
const views=await p.evaluate(()=>[...document.querySelectorAll('#nav [data-view]')].map(x=>x.dataset.view));R[k]={};
for(const v of views){await p.evaluate(v=>document.querySelector('#nav [data-view="'+v+'"]').click(),v);await p.waitForTimeout(1200);
R[k][v]=await p.evaluate(()=>{const c=document.querySelector('#content');return [c.innerText.length,c.querySelectorAll('table').length,c.querySelectorAll('svg,canvas').length,c.querySelectorAll('section,.card,.panel').length,c.querySelectorAll('button').length]})}
await p.close()}
for(const v of Object.keys(R.dec))console.log(v.padEnd(9),'dec',R.dec[v].join(','),'| jan',(R.jan[v]||[]).join(','));
await b.close()})();
