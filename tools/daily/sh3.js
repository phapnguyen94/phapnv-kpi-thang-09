const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:900}});const er=[];p.on('pageerror',e=>er.push(e.message));
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(4500);
for(const [id,f] of [['ov-th','a'],['ov-cat','b']]){const h=await p.$('#'+id);if(h){await h.scrollIntoViewIfNeeded();await h.screenshot({path:'/tmp/w/s3_'+f+'.png'})}}
const w=await p.evaluate(()=>{const t=[...document.querySelectorAll('#content *')].filter(x=>/PHƯỜNG|phường/i.test(x.textContent)&&x.children.length<4).slice(0,3).map(x=>x.tagName+':'+x.textContent.slice(0,80));return t});console.log(w);console.log(er.slice(0,3));await b.close()})();
