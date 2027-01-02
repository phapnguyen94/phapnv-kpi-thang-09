const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:1000}});
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(3500);
await p.evaluate(()=>{document.querySelector('#nav [data-view="bonus"]').click()});await p.waitForTimeout(3500);
const h=await p.evaluateHandle(()=>[...document.querySelectorAll('#content table.bn')].find(t=>t.innerText.includes('% 2 tháng')));
await h.asElement().screenshot({path:'/tmp/w/bn_hl.png'});await b.close()})()
