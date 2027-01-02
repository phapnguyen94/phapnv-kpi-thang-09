const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:1000}});
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(4000);
await p.evaluate(()=>document.querySelector('#nav [data-view="rv"]').click());await p.waitForTimeout(1500);
console.log(await p.evaluate(()=>{const t=document.querySelector('#content').innerText;return [...t.matchAll(/NaN|undefined|Infinity/g)].map(m=>t.slice(Math.max(0,m.index-80),m.index+30).replace(/\s+/g,' '))}));await b.close()})();
