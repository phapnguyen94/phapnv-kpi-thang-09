const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:1200,height:800},deviceScaleFactor:3.2});const p=await c.newPage();
await p.goto('file:///tmp/w/gkc/gk_chante_phi.html');await p.waitForTimeout(300);await p.screenshot({path:'/tmp/w/gkc/GanKet_Chante_TranHuuPhi.png',fullPage:true});await b.close()})()
