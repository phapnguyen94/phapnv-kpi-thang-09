const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1800,height:1000}});
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(2500);
const t=await p.evaluate(()=>{const tb=[...document.querySelectorAll('table')].find(t=>/Trừ Meat & Beer/.test(t.innerText)&&/PC OFF/.test(t.innerText));return tb?tb.innerText:'none'});
console.log(t.slice(0,1500));
await b.close()})()
