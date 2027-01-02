const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1900,height:1000}});
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(3500);
await p.evaluate(()=>document.querySelector('#nav [data-view="display"]').click());await p.waitForTimeout(2500);
const info=await p.evaluate(()=>{const sel=[...document.querySelectorAll('#content select')].map(s=>s.id+':'+[...s.options].map(o=>o.text).slice(0,5).join('/'));const btn=[...document.querySelectorAll('#content button, #content .chip, #content [onclick]')].slice(0,60).map(x=>(x.id||x.className)+'|'+x.innerText.slice(0,25));return {sel,btn}});
console.log(JSON.stringify(info).slice(0,2500));await b.close()})();
