const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:1000}});
const errs=[];p.on('pageerror',e=>errs.push(e.message.slice(0,150)));
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(3000);
await p.evaluate(()=>document.querySelector('#nav [data-view="rv"]').click());await p.waitForTimeout(1500);
console.log((await p.evaluate(()=>document.querySelector('#content').innerText)).slice(0,1500),errs);await b.close()})();
