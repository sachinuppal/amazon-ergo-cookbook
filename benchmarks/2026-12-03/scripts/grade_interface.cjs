/* Browser checks fixed before viewing model outputs. External network blocked. */
const fs = require('fs');
const path = require('path');
const http = require('http');
const {chromium} = require(require.resolve('playwright', {paths:[
  process.env.BENCH_NODE_MODULES || path.resolve(__dirname, '..')
]}));
const file=path.resolve(process.argv[2]);
const checks=[];
const server=http.createServer((req,res)=>{res.writeHead(200,{'Content-Type':'text/html'});res.end(fs.readFileSync(file));});
const check=async(name,fn)=>{
  try{await fn(); checks.push({name,passed:true});}
  catch(e){checks.push({name,passed:false,detail:String(e.message).slice(0,550)});}
};
const assert=(x,msg)=>{if(!x)throw Error(msg);};
(async()=>{
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const origin=`http://127.0.0.1:${server.address().port}`;
 const browser=await chromium.launch({headless:true});
 const context=await browser.newContext({viewport:{width:1440,height:900}});
 await context.route('**/*',route=>route.request().url().startsWith(origin)?route.continue():route.abort());
 const page=await context.newPage();
 page.setDefaultTimeout(2500);
 const errors=[]; page.on('pageerror',e=>errors.push(e.message));
 page.on('dialog',d=>d.dismiss());
 const el=id=>page.getByTestId(id);
 const count=()=>el('expense-row').count();
 const value=async id=>Number((await el(id).innerText()).replace(/[^0-9.-]/g,''));
 const add=async(name,amount,category='Other')=>{
   await el('expense-name').fill(name);
   await el('expense-category').selectOption(category);
   await el('expense-amount').fill(amount);
   await el('add-expense').click();
 };
 const reset=()=>el('reset-expenses').click();
 await page.goto(origin);
 await page.screenshot({path:path.join(path.dirname(file),'desktop.png'),fullPage:true});
 await check('initial seeded rows',async()=>assert(await count()===3,'Expected 3 rows'));
 await check('initial budget',async()=>assert(await value('budget-value')===500,'Expected 500.00'));
 await check('initial spend',async()=>assert(await value('spent-value')===200,'Expected 200.00'));
 await check('initial remaining',async()=>assert(await value('remaining-value')===300,'Expected 300.00'));
 await check('add and decimal arithmetic',async()=>{
   await add('Video mic','12.34');
   assert(await count()===4,'New expense missing');
   assert(await value('spent-value')===212.34,'Wrong spend after add');
   assert(await value('remaining-value')===287.66,'Wrong remaining');
 });
 await check('persistence on reload',async()=>{
   await page.reload();assert(await count()===4 && await value('spent-value')===212.34,'Did not persist');
 });
 await check('filter rows only',async()=>{
   await el('filter-category').selectOption('Hosting');
   assert(await count()===1,'Wrong filtered count');
   assert(await value('spent-value')===212.34,'Filter changed summary');
 });
 await check('delete filtered expense',async()=>{
   await el('expense-row').first().getByTestId('delete-expense').click();
   assert(await count()===0,'Delete failed');
   assert(await value('spent-value')===182.34,'Wrong deletion summary');
   assert(await el('empty-state').isVisible(),'Missing empty-state');
 });
 await check('reset restores state and filter',async()=>{
   await reset(); assert(await count()===3,'Reset rows');
   assert(await el('filter-category').inputValue()==='All','Reset filter');
   assert(await value('spent-value')===200,'Reset summary');
 });
 for(const [label,name,amount] of [['blank name','   ','10'],['zero amount','Invalid','0'],
     ['negative amount','Invalid','-1'],['three decimals','Invalid','1.001']]){
   await check('reject '+label,async()=>{
     await reset();await add(name,amount);
     assert(await count()===3 && await value('spent-value')===200,'Invalid expense accepted');
     assert(await el('error-message').isVisible() && (await el('error-message').innerText()).trim().length>0,'Accessible error not displayed');
   });
 }
 await check('name safely rendered as text',async()=>{
   await reset();await add('<img src=x onerror=window.injected=1>','1');
   assert(await count()===4,'Name should be accepted as text');
   assert(!await page.evaluate(()=>window.injected),'Unsafe HTML executed');
   assert(await el('expense-row').filter({hasText:'<img src=x onerror=window.injected=1>'}).count()===1,'Name not displayed literally');
 });
 await check('over-budget arithmetic',async()=>{
   await reset();await add('Camera','400');
   assert(await value('spent-value')===600 && await value('remaining-value')===-100,'Wrong over-budget summary');
 });
 await check('empty list remains empty after reload',async()=>{
   await reset();
   for(let i=0;i<3;i++)await el('expense-row').first().getByTestId('delete-expense').click();
   await page.reload();assert(await count()===0,'Empty list was reseeded');
   assert(await value('spent-value')===0,'Empty list total');
   assert(await el('empty-state').isVisible(),'Missing empty-state');
 });
 await check('keyboard submission and trimmed name',async()=>{
   await reset();
   await el('expense-name').fill('  Keyboard test  ');
   await el('expense-category').selectOption('Other');
   await el('expense-amount').fill('2.50');
   await el('expense-amount').press('Enter');
   assert(await count()===4 && await value('spent-value')===202.50,'Keyboard submission failed');
   const row=el('expense-row').filter({hasText:'Keyboard test'});
   assert(await row.count()===1,'Trimmed name missing');
   assert(!await row.evaluate(e=>e.textContent.includes('  Keyboard test  ')),'Name not trimmed');
 });
 await check('reject nonnumeric amount',async()=>{
   await reset();await el('expense-name').fill('Invalid');
   await el('expense-amount').evaluate(e=>{e.value='abc';e.dispatchEvent(new Event('input',{bubbles:true}));});
   await el('add-expense').click();
   assert(await count()===3 && await value('spent-value')===200,'Nonnumeric amount accepted');
   assert(await el('error-message').isVisible() && (await el('error-message').innerText()).trim().length>0,'Error not displayed');
 });
 await check('inputs have accessible labels',async()=>{
   for(const id of ['expense-name','expense-amount','expense-category','filter-category']){
     const labelled=await el(id).evaluate(e=>!!(e.labels?.length || e.getAttribute('aria-label') || e.getAttribute('aria-labelledby')));
     assert(labelled,'Missing label: '+id);
   }
 });
 await check('no runtime JavaScript errors',async()=>assert(errors.length===0,errors.join('; ')));
 await reset(); await page.setViewportSize({width:390,height:844});
 await page.screenshot({path:path.join(path.dirname(file),'mobile.png'),fullPage:true});
 await check('mobile has no horizontal overflow',async()=>assert(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth),'Horizontal overflow'));
 await browser.close();await new Promise(r=>server.close(r));
 console.log(JSON.stringify({passed:checks.filter(c=>c.passed).length,total:checks.length,checks},null,2));
})().catch(e=>{console.error(e.stack);server.close();process.exit(1)});
