const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1900,height:1000}});
const errs=[];p.on('pageerror',e=>errs.push(e.message.slice(0,150)));
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(3500);
await p.evaluate(()=>document.querySelector('#nav [data-view="combo"]').click());await p.waitForTimeout(2000);
const t=await p.evaluate(()=>[...document.querySelectorAll('#content table')].map(t=>[...t.rows].slice(0,5).map(r=>[...r.cells].map(c=>c.innerText.replace(/\n/g,' ')).join(' | '))));
console.log(errs);t.slice(0,1).forEach(x=>console.log(x.join('\n')));await b.close()})();
