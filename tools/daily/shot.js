const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:900}});
await p.goto('file:///home/claude/phapnv-kpi-thang-09/ct-he/index.html');await p.waitForTimeout(4500);await p.evaluate(()=>window.scrollTo(0,0));await p.screenshot({path:'/tmp/w/final1.png'});await b.close()})();
