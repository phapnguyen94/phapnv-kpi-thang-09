const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:720,height:900},deviceScaleFactor:5.3333});
const MAX=2100;
for(const f of fs.readdirSync('/tmp/w/tb3_out').filter(f=>f.endsWith('.html'))){
 const p=await c.newPage();await p.goto('file:///tmp/w/tb3_out/'+encodeURIComponent(f));await p.waitForTimeout(300);
 const H=await p.evaluate(()=>document.documentElement.scrollHeight);
 const base='/tmp/w/tb3_out/TrungBay_thieu_DS_'+f.replace('.html','').replace(/ /g,'_');
 if(H<=MAX+200){await p.close();continue}
 fs.unlinkSync(base+'.png');
 const cuts=await p.evaluate(()=>[...document.querySelectorAll('.r,.sec,.f')].map(e=>Math.round(e.getBoundingClientRect().top+scrollY)));
 let starts=[0],last=0;
 for(const t of cuts){ if(t-last>MAX){ // cut at previous boundary
   const prev=cuts.filter(x=>x>last&&x<=last+MAX).pop(); if(prev){starts.push(prev);last=prev}}}
 starts.push(H);
 for(let i=0;i<starts.length-1;i++){
  await p.screenshot({path:`${base}_phan${i+1}.png`,clip:{x:0,y:starts[i],width:720,height:starts[i+1]-starts[i]},fullPage:true});}
 await p.close()}
await b.close()})()
