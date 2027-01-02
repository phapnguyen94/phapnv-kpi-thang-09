const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:1000}});
const errs=[];p.on('pageerror',e=>errs.push(e.message.slice(0,150)));
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(3500);
const v=await p.evaluate(()=>[...document.querySelectorAll('#nav [data-view]')].map(x=>x.dataset.view+':'+x.innerText.replace(/\n/g,' ').slice(0,25)));console.log(v.join(' | '));
const id=process.argv[2];
await p.evaluate(id=>document.querySelector('#nav [data-view="'+id+'"]').click(),id);await p.waitForTimeout(2500);
console.log(errs);console.log((await p.evaluate(()=>document.querySelector('#content').innerText)).slice(0,3500));
await p.screenshot({path:'/tmp/w/tb.png'});await b.close()})();
