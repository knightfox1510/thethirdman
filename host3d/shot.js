// node shot.js <poses.json> <out pattern with %d> [w] [h] [extra query]
const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');
(async()=>{const [pf,out,w='540',h='960',extra='']=process.argv.slice(2);const poses=JSON.parse(fs.readFileSync(pf));
const srv=spawn('python3',['-m','http.server','8765','-d',__dirname],{stdio:'ignore'});await new Promise(r=>setTimeout(r,1000));
try{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const pg=await b.newPage({viewport:{width:+w,height:+h}});pg.on('console',m=>console.log('CONSOLE',m.text()));pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto(`http://localhost:8765/${process.env.PAGE||'index.html'}?w=${w}&h=${h}${extra}`);await pg.waitForFunction('window.ready===true',null,{timeout:60000});
for(let i=0;i<poses.length;i++){await pg.evaluate(p=>window.pose(p),poses[i]);await pg.screenshot({path:out.replace('%d',String(i).padStart(4,'0')),omitBackground:true});}
await b.close();}finally{srv.kill();}})();
