const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:1000}});
const errs=[];p.on('pageerror',e=>errs.push(e.message.slice(0,120)));
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(4000);
console.log(await p.evaluate(()=>document.getElementById('monthFilter').value+' | '+document.getElementById('monthFilter').selectedOptions[0].text+' | '+(document.getElementById('periodLabel')||{}).textContent));
const views=await p.evaluate(()=>[...document.querySelectorAll('#nav [data-view]')].map(x=>x.dataset.view));
for(const v of views){errs.length=0;
 await p.evaluate(v=>{document.querySelector('#nav [data-view="'+v+'"]').click()},v);await p.waitForTimeout(1200);
 const t=await p.evaluate(()=>document.querySelector('#content').innerText.replace(/\s+/g,' '));
 console.log('##',v,errs.length,'|',t.slice(0,330))}
await b.close()})();
