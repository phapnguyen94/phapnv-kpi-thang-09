const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:1000}});
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(4500);
await p.evaluate(()=>document.querySelector('#nav [data-view="bonus"]').click());await p.waitForTimeout(1500);
console.log(await p.evaluate(()=>{const o=[];const w=(e,d)=>{[...e.children].forEach(c=>{o.push('  '.repeat(d)+c.tagName+'.'+(c.className||'').toString().slice(0,40)+'#'+c.id+' | '+c.innerText.replace(/\s+/g,' ').slice(0,60));if(d<2&&c.children.length<30)w(c,d+1)})};w(document.querySelector('#content'),0);return o.join('\n')}));await b.close()})();
