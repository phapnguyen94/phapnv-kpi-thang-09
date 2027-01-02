const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:1100}});
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(4500);
for(const v of ['bonus','salary','overview']){await p.evaluate(v=>document.querySelector('#nav [data-view="'+v+'"]').click(),v);await p.waitForTimeout(1500);
 const t=await p.evaluate(()=>document.querySelector('#content').innerText.replace(/\s+/g,' '));
 console.log(v,(t.match(/Trận (Xanh|Vàng)[^|]{0,60}/g)||[]).slice(0,4),(t.match(/tối đa [\d.]+ đ/g)||[]),(t.match(/Lương [\d.]+đ/g)||[]).slice(0,3));
 await p.screenshot({path:'/tmp/w/s2_'+v+'.png'})}
await b.close()})();
