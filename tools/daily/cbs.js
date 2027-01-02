const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:900}});
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(3000);
await p.evaluate(()=>document.querySelector('#nav [data-view="combo"]').click());await p.waitForTimeout(1500);
console.log((await p.evaluate(()=>document.querySelector('#content').innerText)).slice(0,1400));
await p.screenshot({path:'/tmp/w/cbs.png'});await b.close()})();
