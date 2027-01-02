const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:900}});
await p.goto('file:///home/claude/phapnv-kpi-thang-09/du/index.html');await p.waitForTimeout(4000);
console.log(await p.evaluate(()=>{const e=document.getElementById('tmSeg');const c=getComputedStyle(e);return [c.display,c.flexDirection,e.offsetWidth,e.parentElement.offsetWidth,e.children.length,[...e.children].map(x=>x.getBoundingClientRect().top+'/'+x.getBoundingClientRect().left).join(' ')]}));await b.close()})();
