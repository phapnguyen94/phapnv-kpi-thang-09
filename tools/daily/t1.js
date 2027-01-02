const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:1000}});const er=[];p.on('pageerror',e=>er.push(e.message.slice(0,150)));
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(4000);
for(const v of process.argv.slice(2)){await p.evaluate(v=>document.querySelector('#nav [data-view="'+v+'"]').click(),v);await p.waitForTimeout(1500);
console.log('##',v,er.length,er.slice(0,2).join('|'));console.log(await p.evaluate(()=>document.querySelector('#content').innerText.replace(/\s+/g,' ').slice(0,900)));await p.screenshot({path:'/tmp/w/s_'+v+'.png'})}
await b.close()})();
