const{chromium}=require('playwright'),http=require('http'),fs=require('fs'),p=require('path');
const t={'.html':'text/html','.js':'text/javascript','.png':'image/png','.woff2':'font/woff2'};
http.createServer((q,r)=>{try{const f=p.join(__dirname,q.url.split('?')[0]);r.setHeader('content-type',t[p.extname(f)]||'');r.end(fs.readFileSync(f))}catch{r.statusCode=404;r.end()}}).listen(8126,async()=>{
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const jar=async([o,w,h,r])=>{const g=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});g.on('console',m=>m.type()=='error'&&console.log(m.text()));g.on('pageerror',e=>console.log(e.message));await g.goto(`http://localhost:8126/river.html?w=${w}&h=${h}&v=${r}`);await g.waitForFunction(()=>document.title=='ok',null,{timeout:90000});await g.screenshot({path:o+'.png'});await g.close()};
const R=[['r-fronte',1080,1350,1],['r-tre-viste',1800,860,2],['r-gira',1080,1080,3]];
await Promise.all([0,1].map(async n=>{for(let i=n;i<3;i+=2)await jar(R[i])}));
await b.close();process.exit()});