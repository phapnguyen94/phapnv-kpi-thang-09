const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:900}});
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(4500);
console.log(await p.evaluate(()=>[...document.querySelectorAll('#ov-kpi tr.team td.nm, #ov-cat tr.team td.nm, #ov-th tr.team td.nm')].map(x=>x.textContent.trim()+'|'+x.closest('section').id)));
console.log(await p.evaluate(()=>{const w=document.querySelector('#ov-cat .wrap, #ov-cat .ovf');return w?[w.scrollHeight,w.clientHeight,getComputedStyle(w).maxHeight]:null}));
await b.close()})();
