const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1900,height:1000}});
const errs=[];p.on('pageerror',e=>errs.push(e.message.slice(0,150)));
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(3500);
await p.evaluate(()=>document.querySelector('#nav [data-view="display"]').click());await p.waitForTimeout(2000);
await p.evaluate(()=>{[...document.querySelectorAll('[data-v-prog-toggle]')].find(x=>x.innerText.includes('Hoá Mỹ')).click()});await p.waitForTimeout(1500);
const t=await p.evaluate(()=>[...document.querySelectorAll('#content table')][1] ? [...[...document.querySelectorAll('#content table')].find(t=>t.rows[0].cells[0].innerText.startsWith('Chương trình')).rows].map(r=>[...r.cells].map(c=>c.innerText.replace(/\n/g,' ')).join(' | ')).slice(2,26):[]);
console.log(errs);console.log(t.join('\n').slice(0,2600));await b.close()})();
