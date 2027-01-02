const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:1000}});
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(3000);
const t=await p.evaluate(()=>document.querySelector('#content').innerText);
for(const m of t.matchAll(/.{0,120}đến (17|14)\/12.{0,80}/g))console.log('>>',m[0].replace(/\n/g,' | '));await b.close()})();
