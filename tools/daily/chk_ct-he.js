const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:1000}});
const errs=[];p.on('pageerror',e=>errs.push('PE '+e.message.slice(0,150)));p.on('console',m=>{if(m.type()==='error')errs.push('CE '+m.text().slice(0,150))});
await p.goto('file:///home/claude/phapnv-kpi-thang-09/ct-he/index.html');await p.waitForTimeout(3500);
const views=await p.evaluate(()=>[...document.querySelectorAll('#nav [data-view]')].map(x=>x.dataset.view));
console.log(views.join(','));
for(const v of views){errs.length=0;
 await p.evaluate(v=>{document.querySelector('#nav [data-view="'+v+'"]').click()},v);await p.waitForTimeout(1500);
 const r=await p.evaluate(()=>{const t=document.querySelector('#content')?document.querySelector('#content').innerText:document.body.innerText;return {nan:(t.match(/NaN|undefined|Infinity/g)||[]).length,len:t.length}});
 console.log(v,'errs',errs.filter(e=>!/version.json|Failed to fetch|file:/.test(e)).length,'nan',r.nan,'len',r.len,errs.filter(e=>!/version.json|Failed to fetch|file:/.test(e)).slice(0,2).join(' | '))}
await b.close()})();
