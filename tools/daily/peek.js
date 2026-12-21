const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:1000}});
const errs=[];p.on('pageerror',e=>errs.push(e.message.slice(0,200)));
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(3500);
for(const v of process.argv.slice(2)){await p.evaluate(v=>{document.querySelector('#nav [data-view="'+v+'"]').click()},v);await p.waitForTimeout(3500);
 const t=await p.evaluate(()=>document.querySelector('#content').innerText);console.log('=====',v,t.length);console.log(t.slice(0,1200));await p.screenshot({path:'/tmp/w/pk_'+v+'.png'})}
console.log(errs);await b.close()})();
