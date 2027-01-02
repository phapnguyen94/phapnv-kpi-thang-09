const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:1000}});
const errs=[];p.on('pageerror',e=>errs.push('PE '+e.message.slice(0,200)));
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html?nam=2027');await p.waitForTimeout(4000);
const views=await p.evaluate(()=>[...document.querySelectorAll('#nav [data-view]')].map(x=>x.dataset.view));
console.log('year',await p.evaluate(()=>document.getElementById('yearFilter').value),await p.evaluate(()=>document.getElementById('periodLabel').textContent));
for(const v of views){errs.length=0;
 await p.evaluate(v=>{document.querySelector('#nav [data-view="'+v+'"]').click()},v);await p.waitForTimeout(600);
 const r=await p.evaluate(()=>({y7:!!document.querySelector('.y7'),ph:!!document.querySelector('.yr27'),tb:document.querySelectorAll('.y7 table').length,nan:(document.getElementById('content').innerText.match(/NaN|undefined|Infinity/g)||[]).length}));
 console.log(v,JSON.stringify(r),'errs',errs.length,errs[0]||'');
 if(['overview','tgt','bonus','display'].includes(v))await p.screenshot({path:'/tmp/w/y7_'+v+'.png'})}
// scenario switch
await p.evaluate(()=>document.querySelector('#nav [data-view="overview"]').click());await p.waitForTimeout(500);
await p.click('.y7-sc[data-s="O"]');await p.waitForTimeout(500);
console.log(await p.evaluate(()=>document.querySelector('.y7-sc.on b').textContent+' | '+document.querySelector('.y7-cards').innerText.replace(/\n/g,' ').slice(0,200)));
await p.click('#y7team [data-t="ALL"]');await p.waitForTimeout(500);
console.log(await p.evaluate(()=>document.querySelector('.y7-cards').innerText.replace(/\n/g,' ').slice(0,160)));
await b.close()})();
