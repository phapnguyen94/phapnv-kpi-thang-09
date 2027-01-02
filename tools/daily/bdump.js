const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:1000}});
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(3500);
await p.evaluate(()=>{document.querySelector('#nav [data-view="bonus"]').click()});await p.waitForTimeout(3500);
const t=await p.evaluate(()=>[...document.querySelectorAll('#content table')].map(t=>t.innerText.replace(/\t/g,' | ')).join('\n#####\n'));
require('fs').writeFileSync('/tmp/w/bonus_dump.txt',t);await b.close()})();
