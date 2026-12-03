const fs=require('fs'),path=require('path'),http=require('http');
const {chromium}=require(require.resolve('playwright',{paths:[process.env.BENCH_NODE_MODULES||path.resolve(__dirname,'..')]}));
const root=path.resolve(__dirname,'..');
(async()=>{
 const browser=await chromium.launch({headless:true});
 for(const model of ['gpt-6.2-astra','gpt-6.2-sol']){
  const directory=path.join(root,'results',model,'03-interface');
  const server=http.createServer((req,res)=>{res.writeHead(200,{'Content-Type':'text/html'});res.end(fs.readFileSync(path.join(directory,'index.html')));});
  await new Promise(r=>server.listen(0,'127.0.0.1',r));
  const origin=`http://127.0.0.1:${server.address().port}`;
  const context=await browser.newContext({viewport:{width:390,height:844}});
  await context.route('**/*',r=>r.request().url().startsWith(origin)?r.continue():r.abort());
  const page=await context.newPage();await page.goto(origin);
  await page.screenshot({path:path.join(directory,'mobile-initial.png'),fullPage:true});
  await context.close();await new Promise(r=>server.close(r));
 }
 await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
