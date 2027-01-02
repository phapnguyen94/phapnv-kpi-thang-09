const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:1920,height:1000},deviceScaleFactor:2});
const files=fs.readdirSync('/tmp/w/hv_out').filter(f=>f.endsWith('.html'));
for(const f of files){const p=await c.newPage();await p.goto('file:///tmp/w/hv_out/'+encodeURIComponent(f));await p.waitForTimeout(300);
const n=f.replace('.html','').replace(/ /g,'_');await p.screenshot({path:'/tmp/w/hv_out/HoiVien_'+n+'.png',fullPage:true});await p.close()}
await b.close()})()
