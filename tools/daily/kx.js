var KX_CAT=[['Seasoning','Seasoning'],['Convenience','Convenience Foods'],['Coffee','Coffee'],['HomeCare','Home Care'],['Processed','Processed Meats'],['Refreshment','Refreshment Drinks'],['Nutrition','Nutrition'],['Beer','Beer']];
function kxN(v){return Math.round(v).toLocaleString('vi-VN')}
function kxP(v){return (v*100).toLocaleString('vi-VN',{minimumFractionDigits:1,maximumFractionDigits:1})+'%'}
function kxCol(a,pace){return a>=pace?'#2f9d57':(a>=pace-0.10?'#d9a400':'#d83a3a')}
function kxTeams(){var K=DATA.kpis.filter(function(x){return !state.team||x.team===state.team});var T=[];['Nguyễn Văn Pháp','Lê Ngọc Dự'].forEach(function(t){var L=K.filter(function(x){return x.team===t});if(L.length)T.push([t,L])});return T}
function kxCurve(L,pace){
 var W=640,H=230,pl=20,pr=20,pt=50,pb=52,n=L.length;
 var ac=L.map(function(x){return x.target?x.actual/x.target:0});var mx=Math.max(0.3,pace*1.4,Math.max.apply(null,ac)*1.25);
 var X=function(i){return pl+(W-pl-pr)*(n>1?i/(n-1):.5)},Y=function(v){return pt+(H-pt-pb)*(1-v/mx)};
 var pts=ac.map(function(v,i){return [X(i),Y(v)]});
 var d='M'+pts[0][0]+' '+pts[0][1];for(var i=1;i<n;i++){var a=pts[i-1],b=pts[i],cx=(a[0]+b[0])/2;d+=' C'+cx+' '+a[1]+' '+cx+' '+b[1]+' '+b[0]+' '+b[1]}
 var area=d+' L'+pts[n-1][0]+' '+(H-pb)+' L'+pts[0][0]+' '+(H-pb)+' Z';
 var mxI=ac.indexOf(Math.max.apply(null,ac)),mnI=ac.indexOf(Math.min.apply(null,ac));
 var g='<svg viewBox="0 0 '+W+' '+H+'" style="width:100%;height:auto;display:block"><defs><linearGradient id="kxg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3c623" stop-opacity=".35"/><stop offset="1" stop-color="#f3c623" stop-opacity="0"/></linearGradient></defs>';
 g+='<path d="'+area+'" fill="url(#kxg)"/><path d="'+d+'" fill="none" stroke="#d9a400" stroke-width="3"/>';
 g+='<line x1="'+pl+'" x2="'+(W-pr)+'" y1="'+Y(pace)+'" y2="'+Y(pace)+'" stroke="#e5484d" stroke-dasharray="5 4" stroke-width="1.5"/>';
 L.forEach(function(x,i){var c=kxCol(ac[i],pace),px=pts[i][0],py=pts[i][1],nm=String(x.rep).split(' ').slice(-1)[0];
  g+='<line x1="'+px+'" x2="'+px+'" y1="'+py+'" y2="'+(H-pb)+'" stroke="'+c+'" stroke-opacity=".25"/>';
  g+='<circle cx="'+px+'" cy="'+py+'" r="7" fill="#fff" stroke="'+c+'" stroke-width="3"/>';
  g+='<rect x="'+(px-22)+'" y="'+(py-30)+'" width="44" height="18" rx="9" fill="'+c+'"/><text x="'+px+'" y="'+(py-17)+'" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">'+kxP(ac[i])+'</text>';
  g+='<text x="'+px+'" y="'+(H-pb+18)+'" text-anchor="middle" font-size="12" font-weight="700" fill="'+c+'">'+nm+'</text><text x="'+px+'" y="'+(H-pb+32)+'" text-anchor="middle" font-size="9.5" fill="#7a86a6">'+kxN(x.actual/1e6)+'/'+kxN(x.target/1e6)+'</text>';
  if(i===mnI&&n>2&&ac[mnI]<ac[mxI])g+='<text x="'+(px+10)+'" y="'+(py+18)+'" font-size="9.5" fill="#d83a3a" font-weight="700">▼ thấp nhất</text>'});
 g+='<rect x="'+pl+'" y="6" width="104" height="20" rx="10" fill="#e5484d"/><text x="'+(pl+52)+'" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">TIẾN ĐỘ '+kxP(pace)+'</text></svg>';
 return '<div style="overflow-x:auto">'+g+'</div>'}
function kxCat(L,pace){
 var cats=KX_CAT.map(function(c){var t=0,a=0;L.forEach(function(x){t+=x['sellout'+c[0]+'Target']||0;a+=x['sellout'+c[0]+'Actual']||0});return {n:c[1],t:t/1e6,a:a/1e6}}).sort(function(x,y){return y.t-x.t});
 var W=620,H=260,pb=70,pt=34,mxv=Math.max.apply(null,cats.map(function(c){return Math.max(c.t,c.a)}))||1,bw=22,step=(W-20)/cats.length;
 var g='<svg viewBox="0 0 '+W+' '+H+'" style="width:100%;height:auto;display:block">';
 cats.forEach(function(c,i){var x0=12+i*step+step/2,ht=(H-pb-pt)*c.t/mxv,ha=(H-pb-pt)*c.a/mxv,ach=c.t?c.a/c.t:0,col=kxCol(ach,pace);
  g+='<rect x="'+(x0-bw-1)+'" y="'+(H-pb-ht)+'" width="'+bw+'" height="'+Math.max(ht,1)+'" rx="3" fill="#7c83f3"/><rect x="'+(x0+1)+'" y="'+(H-pb-ha)+'" width="'+bw+'" height="'+Math.max(ha,1)+'" rx="3" fill="'+col+'"/>';
  g+='<rect x="'+(x0-24)+'" y="'+(H-pb-ht-28)+'" width="48" height="18" rx="9" fill="'+col+'"/><text x="'+x0+'" y="'+(H-pb-ht-15)+'" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">'+kxP(ach)+'</text>';
  g+='<text x="'+(x0+bw/2)+'" y="'+(H-pb-ha-4)+'" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1d2a55">'+kxN(c.a)+'</text>';
  g+='<text transform="translate('+(x0+4)+','+(H-pb+12)+') rotate(-35)" text-anchor="end" font-size="11" font-weight="700" fill="#1d2a55">'+c.n+'</text>'});
 return g+'</svg>'}
function kxCard(t,L,body,sub){var T=0,A=0;L.forEach(function(x){T+=x.target;A+=x.actual});var pace=DATA.meta.progress||0,ach=T?A/T:0;
 return '<div style="flex:1 1 420px;min-width:0;background:#fff;border-radius:16px;border-top:3px solid #6a6ff0;box-shadow:0 2px 12px rgba(30,50,120,.08);padding:14px 16px"><div style="display:flex;justify-content:space-between;align-items:flex-start;gap:8px"><b style="font:800 18px system-ui;color:#14214f;border-left:4px solid #3a5bd9;padding-left:8px">'+TN[t]+'</b><div style="text-align:right;font:600 11px system-ui;color:#7a86a6">TH / CHỈ TIÊU<br><b style="font-size:15px;color:#14214f">'+kxN(A/1e6)+' / '+kxN(T/1e6)+'</b> Tr <span style="background:'+kxCol(ach,pace)+';color:#fff;border-radius:10px;padding:2px 8px;font-size:12px;margin-left:4px">'+kxP(ach)+'</span></div></div>'+'<div style="max-width:720px;margin:0 auto">'+body(L,pace)+'</div></div>'}
function kxBanner(n,t){return '<div style="display:flex;align-items:center;gap:10px;margin:22px 0 10px"><span style="background:#3a5bd9;color:#fff;border-radius:8px;padding:3px 9px;font:800 13px system-ui">'+n+'</span><b style="font:800 13px system-ui;color:#27407f;letter-spacing:.3px">'+t+'</b></div><div style="background:linear-gradient(90deg,#1b2b6b,#2f55d4);color:#fff;border-radius:12px;padding:14px 18px;font:800 16px system-ui;margin-bottom:12px;border-left:5px solid #f3c623">'+t.charAt(0)+t.slice(1).toLowerCase()+'</div>'}
function kxRender(){try{var ey=document.querySelector('.eyebrow');if(ey)ey.textContent='SALES INTELLIGENCE / '+((PHAP_TEAM&&TN[PHAP_TEAM])?TN[PHAP_TEAM].toUpperCase():'CẢ 2 TEAM SS');if(state.view!=='overview')return;var c=document.getElementById('content');if(!c||c.querySelector('#kx-extra'))return;var T=kxTeams();if(!T.length)return;
 var w=document.createElement('div');w.id='kx-extra';w.style.cssText='margin:8px 0 30px';
 w.innerHTML=kxBanner('A','%TH DOANH SỐ THEO TỪNG ĐDKD SO VỚI TIẾN ĐỘ')+'<div style="display:flex;gap:16px;flex-wrap:wrap">'+T.map(function(p){return kxCard(p[0],p[1],kxCurve)}).join('')+'</div>'+kxBanner('B','THỰC HIỆN THEO NGÀNH HÀNG (TRIỆU)')+'<div style="display:flex;gap:16px;flex-wrap:wrap">'+T.map(function(p){return kxCard(p[0],p[1],kxCat)}).join('')+'</div>';
 c.appendChild(w)}catch(e){console.log('kx',e)}}
