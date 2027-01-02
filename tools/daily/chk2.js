const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:1000}});
const errs=[];p.on('pageerror',e=>errs.push(e.message.slice(0,150)));
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(3500);
await p.evaluate(()=>document.querySelector('#nav [data-view="game"]').click());await p.waitForTimeout(2000);
const t=await p.evaluate(()=>document.querySelector('#content').innerText);console.log(errs,t.length,(t.match(/NaN|undefined/g)||[]).length);console.log(t.slice(0,1500));await b.close()})();
