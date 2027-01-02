const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:1000}});
const errs=[];p.on('pageerror',e=>errs.push('PE '+e.message.slice(0,150)));p.on('console',m=>{if(m.type()==='error')errs.push('CE '+m.text().slice(0,150))});
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(3500);
const views=await p.evaluate(()=>[...document.querySelectorAll('#nav [data-view]')].map(x=>x.dataset.view));
await p.selectOption('#yearFilter','2027');await p.waitForTimeout(1500);
console.log('months',await p.evaluate(()=>document.querySelectorAll('#monthFilter option').length),await p.evaluate(()=>document.getElementById('periodLabel').textContent));
for(const v of views){errs.length=0;
 await p.evaluate(v=>{document.querySelector('#nav [data-view="'+v+'"]').click()},v);await p.waitForTimeout(700);
 const r=await p.evaluate(()=>({h:(document.querySelector('.yr27-hero h2')||{}).textContent,t:document.getElementById('pageTitle').textContent,nan:(document.getElementById('content').innerText.match(/NaN|undefined|Infinity/g)||[]).length}));
 console.log(v,JSON.stringify(r),'errs',errs.filter(e=>!/version.json|Failed to fetch|file:/.test(e)).length)}
await p.selectOption('#monthFilter','2027-03');await p.waitForTimeout(600);console.log(await p.evaluate(()=>document.getElementById('periodLabel').textContent));
await p.screenshot({path:'/tmp/w/y27.png'});
await p.selectOption('#yearFilter','2026');await p.waitForTimeout(2500);
console.log('back',await p.evaluate(()=>[document.getElementById('periodLabel').textContent,document.getElementById('updatedDate').textContent,document.getElementById('monthFilter').value,document.body.className,(document.getElementById('content').innerText.match(/NaN/g)||[]).length]));
await p.screenshot({path:'/tmp/w/y26.png'});
await b.close()})();
