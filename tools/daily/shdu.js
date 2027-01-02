const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:900}});const er=[];p.on('pageerror',e=>er.push(e.message));p.on('console',m=>{if(/kx|setTeam/.test(m.text()))er.push(m.text())});
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(4000);
await p.screenshot({path:'/tmp/w/s_top.png'});
const h=await p.$('#kx-extra');await h.scrollIntoViewIfNeeded();await h.screenshot({path:'/tmp/w/s_kx.png'});
await p.evaluate(()=>window.setTeam('Lê Ngọc Dự'));await p.waitForTimeout(1500);await p.screenshot({path:'/tmp/w/s_du.png'});console.log(er.slice(0,5));await b.close()})();
