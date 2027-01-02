const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:1000}});
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(3500);
for(const v of ['overview','rv','mtn','display']){await p.evaluate(v=>{document.querySelector('#nav [data-view="'+v+'"]').click()},v);await p.waitForTimeout(1200);
const t=await p.evaluate(()=>document.querySelector('#content').innerText);console.log(v,(t.match(/\d\d\/12[^\n]{0,40}/g)||[]).slice(0,4))}
await b.close()})()
