const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const d of ['','ct-he/','ct-e/']){const p=await b.newPage({viewport:{width:1700,height:1000}});
await p.goto('file:///home/claude/phapnv-kpi-thang-09/'+d+'index.html');await p.waitForTimeout(4500);
console.log(d||'O',await p.evaluate(()=>{const t=document.querySelector('#content').innerText.replace(/\s+/g,' ');const i=t.search(/CHỈ TIÊU/);return t.slice(i,i+120)+' || '+Math.round(T12_DATA.reps.reduce((a,r)=>a+r.ct,0)/1e4)/100}));await p.close()}
await b.close()})();
