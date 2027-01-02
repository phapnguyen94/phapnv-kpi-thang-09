const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:720,height:900},deviceScaleFactor:5.3333});
for(const f of fs.readdirSync('/tmp/w/tb_out').filter(f=>f.endsWith('.html'))){const p=await c.newPage();await p.goto('file:///tmp/w/tb_out/'+encodeURIComponent(f));await p.waitForTimeout(300);
await p.screenshot({path:'/tmp/w/tb_out/TrungBay_chua_dat_'+f.replace('.html','').replace(/ /g,'_')+'.png',fullPage:true});await p.close()}
await b.close()})()
