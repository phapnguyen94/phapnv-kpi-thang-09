const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:900}});
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(4500);
const n=()=>p.evaluate(()=>[document.querySelectorAll('#ov-kpi tr.rep').length,document.querySelectorAll('#ov-kpi tr.team').length]);
console.log('init',await n());
await p.evaluate(()=>document.querySelector('#ov-kpi [data-v-team-toggle="Lê Ngọc DựA"]').click());await p.waitForTimeout(800);console.log('open Du',await n());
await p.evaluate(()=>{for(const v of ['mbs','combo','growth','display']){}});
for(const v of ['mbs','combo','display']){await p.evaluate(v=>document.querySelector('#nav [data-view="'+v+'"]').click(),v);await p.waitForTimeout(1200);console.log(v,await p.evaluate(()=>[...document.querySelectorAll('#content tr.team td.nm')].map(x=>x.textContent.trim()).join(' | ')))}
await b.close()})();
