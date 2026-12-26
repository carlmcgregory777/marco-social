const{chromium}=require('playwright'),http=require('http'),fs=require('fs'),p=require('path');
const t={'.html':'text/html','.js':'text/javascript','.png':'image/png','.woff2':'font/woff2'};
const L=[['Pump','#c4200c','Glicerolo 65%=10 g|L-citrullina=6 g|Creatina=3 g|Citicolina=500 mg|e altri 4, sul lato','0 mg di caffeina','20 dosi'],
['Forza','#15161a','Creatina=3 g','Nient\u2019altro','60 dosi'],
['Sali','#0a6ea0','Carboidrati=30 g|Sodio=460 mg|Potassio=150 mg','Per 500 ml','20 dosi'],
['Sonno','#2a2872','Glicina=3 g|Magnesio=150 mg|Melatonina=1 mg','La sera','30 dosi'],
['Focus','#9a5a00','L-teanina=200 mg|Caffeina=100 mg','Al mattino','30 dosi'],
['Cuore','#a30f3a','EPA + DHA=1 g','Nient\u2019altro','30 dosi'],
['Ossa','#565c66','Calcio=400 mg|Vitamina K2=75 \u00b5g|Vitamina D3=25 \u00b5g','Con un pasto','30 dosi'],
['Difese','#12693a','Vitamina C=200 mg|Zinco=10 mg|Selenio=55 \u00b5g','Con un pasto','30 dosi'],
['Intestino','#6e3a1c','Psillio=12 g','Nient\u2019altro','30 dosi']];
http.createServer((q,r)=>{try{const f=p.join(__dirname,q.url.split('?')[0]);r.setHeader('content-type',t[p.extname(f)]||'');r.end(fs.readFileSync(f))}catch{r.statusCode=404;r.end()}}).listen(8125,async()=>{
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const u=l=>'label4.html?'+new URLSearchParams({n:l[0],c:l[1],t:l[2],a:l[3],b:l[4]});
const lab=async([h,o])=>{const g=await b.newPage({viewport:{width:3600,height:1300},deviceScaleFactor:/0$/.test(o)?2:1});g.on('pageerror',e=>console.log(e.message));await g.goto('http://localhost:8125/'+h);await g.waitForFunction(()=>document.title=='ok');await g.screenshot({path:o+'.png'});
if(o=='Q0')console.log(await g.evaluate(()=>[d.getBoundingClientRect().bottom,z.getBoundingClientRect().top,q.scrollWidth]));await g.close()};
const J=L.flatMap((l,i)=>[[u(l),'Q'+i],[u(l)+'#m','K'+i]]);await Promise.all([0,1,2].map(async n=>{for(let i=n;i<J.length;i+=3)await lab(J[i])}));
const jar=async([o,w,h,r])=>{const g=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});g.on('console',m=>m.type()=='error'&&console.log(m.text()));g.on('pageerror',e=>console.log(e.message));await g.goto(`http://localhost:8125/jar4.html?w=${w}&h=${h}&r=${r}`);await g.waitForFunction(()=>document.title=='ok',null,{timeout:90000});await g.screenshot({path:o+'.png'});await g.close()};
const R=[['qb-linea',1350,1560,'0&l=1'],['qb-fronte',1080,1350,'0'],['qb-tre-viste',1800,860,'-126,0,126'],['qb-scaffale',1920,820,'0,0,0,0,0&d=1']];
await Promise.all([0,1].map(async n=>{for(let i=n;i<4;i+=2)await jar(R[i])}));
await b.close();process.exit()});