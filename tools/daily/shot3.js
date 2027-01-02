const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1800,height:1000}});const er=[];p.on('pageerror',e=>er.push(e.message));
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(2500);
await p.evaluate(()=>{const c=document.querySelector('[data-v-ovtab="grp"]');c&&c.click()});await p.waitForTimeout(1500);
const t=await p.evaluate(()=>{const tb=[...document.querySelectorAll('table')].find(t=>/Ngành hàng \/ Nhóm hàng/.test(t.innerText));return tb?tb.innerText:'none'});
console.log(t.slice(0,900),er);
const t2=await p.evaluate(()=>{const c=document.querySelector('[data-v-ovtab="th"]');c&&c.click();return ''});await p.waitForTimeout(800);
console.log((await p.evaluate(()=>document.querySelector('#content').innerText)).slice(0,900));
await b.close()})()
