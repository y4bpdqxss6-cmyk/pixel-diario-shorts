const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');
const [,,w,...ts]=process.argv;
const srv=http.createServer((q,r)=>{const f=path.join(__dirname,q.url.split('?')[0]);if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':f.endsWith('js')?'text/javascript':'text/html'});r.end(fs.readFileSync(f))}).listen(0,async()=>{
 const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();p.on('console',m=>console.log(m.text()));p.on('pageerror',e=>console.log('ERR',e.message));
 await p.goto(`http://localhost:${srv.address().port}/index.html?w=${w}`);await p.waitForFunction('window.listo',{timeout:60000});
 fs.mkdirSync('f',{recursive:true});const L=ts[0]=='todo'?[...Array(150).keys()].map(i=>[i,i/30]):ts.map((t,i)=>['p'+i,+t]);
 for(const [i,t] of L){const d=await p.evaluate(t=>window.dibuja(t),t);fs.writeFileSync(`f/${typeof i=='number'?String(i).padStart(4,'0'):i}.jpg`,Buffer.from(d.split(',')[1],'base64'))}
 await b.close();srv.close()});
