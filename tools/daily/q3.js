const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:900}});
await p.goto('file:///home/claude/phapnv-kpi-thang-09/index.html');await p.waitForTimeout(4500);
const n=()=>p.evaluate(()=>document.querySelectorAll('#ov-kpi tr.rep').length);
console.log('before',await n());
for(const t of ['Lê Ngọc Dự','Nguyễn Văn Pháp']){await p.evaluate(t=>document.querySelector('#ov-kpi [data-v-team-toggle="'+t+'A"], #ov-kpi [data-v-team-toggle="'+t+'B"]').click(),t);await p.waitForTimeout(800);console.log(t,await n())}
await p.evaluate(()=>document.querySelector('#ov-kpi [data-v-team-toggle="Nguyễn Văn PhápA"]')&&document.querySelector('#ov-kpi [data-v-team-toggle="Nguyễn Văn PhápA"]').click());await p.waitForTimeout(800);console.log('after',await n());await b.close()})();
