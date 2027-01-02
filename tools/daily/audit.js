const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1800,height:1000}});
const errs=[];p.on('pageerror',e=>errs.push(e.message.slice(0,150)));
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(3500);
const views=await p.evaluate(()=>[...document.querySelectorAll('#nav [data-view]')].map(x=>x.dataset.view));
const out={};
for(const v of views){await p.evaluate(v=>document.querySelector('#nav [data-view="'+v+'"]').click(),v);await p.waitForTimeout(1500);
 const t=await p.evaluate(()=>document.querySelector('#content').innerText);
 const dates=[...new Set((t.match(/(?:đến|tới|lúc|cập nhật|Cập nhật|to|ngày|tính đến|đơn đến|data)[^\n]{0,18}\d{1,2}\/\d{1,2}(?:\/\d{4})?(?:[^\n]{0,12}\d{1,2}:\d{2})?/gi)||[]).map(x=>x.trim()))].slice(0,6);
 out[v]={dates,head:t.slice(0,160).replace(/\n/g,' | ')};}
console.log(JSON.stringify(out,null,1));await b.close()})();
