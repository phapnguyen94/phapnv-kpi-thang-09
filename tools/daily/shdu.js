const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:900}});
await p.goto('file:///home/claude/phapnv-kpi-thang-09/du/index.html');await p.waitForTimeout(4000);
await p.screenshot({path:'/tmp/w/du_ov.png'});
await p.evaluate(()=>document.querySelector('#nav [data-view="bonus"]').click());await p.waitForTimeout(1500);await p.screenshot({path:'/tmp/w/du_bn.png'});await b.close()})();
