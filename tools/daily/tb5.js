const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1900,height:1100}});
const errs=[];p.on('pageerror',e=>errs.push(e.message.slice(0,200)));
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(3500);
await p.evaluate(()=>document.querySelector('#nav [data-view="display"]').click());await p.waitForTimeout(2000);
await p.evaluate(()=>{[...document.querySelectorAll('[data-v-prog-toggle]')].find(x=>x.innerText.includes('Hoá Mỹ')).click()});await p.waitForTimeout(1000);
await p.evaluate(()=>{[...document.querySelectorAll('[data-v-prog-toggle]')].find(x=>x.innerText.includes('Võ Văn Dũng')).click()});await p.waitForTimeout(1200);
const t=await p.evaluate(()=>{const e=[...document.querySelectorAll('[data-v-prog-toggle]')].find(x=>x.innerText.includes('Võ Văn Dũng'));const n=e.nextElementSibling;return n.innerText.split('\n').slice(0,40).join(' / ')});
console.log(errs,t.slice(0,1200));await p.screenshot({path:'/tmp/w/tb5.png'});await b.close()})();
