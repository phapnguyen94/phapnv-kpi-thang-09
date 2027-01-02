const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1900,height:1000}});
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(3500);
await p.evaluate(()=>document.querySelector('#nav [data-view="display"]').click());await p.waitForTimeout(2500);
const t=await p.evaluate(()=>[...document.querySelectorAll('#content table')].map(t=>[...t.rows].map(r=>[...r.cells].map(c=>c.innerText.replace(/\n/g,' ')).join(' | ')).slice(0,22)));
t.forEach((x,i)=>{console.log('TABLE',i,x.length);console.log(x.join('\n'))});await b.close()})();
