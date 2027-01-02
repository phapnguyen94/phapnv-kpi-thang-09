const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const d of ['','ct-he/','ct-e/','nam-2026/']){const p=await b.newPage({viewport:{width:1700,height:1000}});const er=[];p.on('pageerror',e=>er.push(e.message.slice(0,100)));
await p.goto('file:///home/claude/phapnv-kpi-thang-09/'+d+'index.html');await p.waitForTimeout(4500);
console.log(d||'root',er.length,await p.evaluate(()=>[document.getElementById('yearFilter')&&yearFilter.value,document.getElementById('ctFilter')&&ctFilter.value,document.getElementById('periodLabel').textContent,(document.querySelector('#content').innerText.match(/[\d.,]+ ?tr/g)||[]).slice(0,4).join(' ; ')].join(' | ')));await p.close()}
await b.close()})();
