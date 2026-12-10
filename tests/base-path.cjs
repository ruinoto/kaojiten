const {chromium}=require('playwright');
const {spawn,execFileSync}=require('node:child_process');
const assert=require('node:assert/strict');
const origin='http://127.0.0.1:3138';
(async()=>{
 let browser;
 try {
  browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_PATH?{executablePath:process.env.CHROMIUM_PATH}:{})});
  for(const base of ['/', '/kaojiten/']){
   execFileSync('python3',['build.py','--dev','--base',base]);
   const server=spawn('python3',['tests/serve.py','3138',base],{stdio:'ignore'});
   const context=await browser.newContext({locale:'ja-JP',permissions:['clipboard-read','clipboard-write']});
   try {
    for(let n=0;n<60;n++){try{await fetch(origin+base);break;}catch{await new Promise(r=>setTimeout(r,100));}}
    if(base!=='/')assert.equal((await fetch(origin+'/en/')).status,404);
    const page=await context.newPage(),errors=[];
    page.on('pageerror',e=>errors.push(e.message));
    page.on('response',r=>{if(r.status()>=400)errors.push(r.status()+' '+r.url());});
    await page.goto(origin+base);await page.waitForURL(origin+base+'ja/');
    for(const lang of ['en','ja']){
     await page.goto(origin+base+lang+'/?effect=sparkle#gattsu-pose-sparkle');
     await page.waitForFunction(()=>document.body.dataset.ready==='true');
     await page.evaluate(()=>document.fonts.ready);
     const row=page.locator('#gattsu-pose-sparkle');
     assert(await row.evaluate(n=>n.open));
     const catalog=await page.evaluate(async()=>await(await fetch(document.body.dataset.catalog)).json());
     await row.locator('[data-copy]').click();
     assert.equal(await page.evaluate(()=>navigator.clipboard.readText()),catalog.entries.find(e=>e.id==='gattsu-pose-sparkle').glyph);
     await page.locator('[data-language]').click();await page.waitForFunction(()=>document.body.dataset.ready==='true');
     const url=new URL(page.url());assert.equal(url.pathname,base+(lang==='en'?'ja':'en')+'/');
     assert.equal(url.search,'?effect=sparkle');assert.equal(url.hash,'#gattsu-pose-sparkle');
     await page.locator('[name=q]').fill('excited');await page.waitForFunction(()=>new URL(location.href).searchParams.get('q')==='excited');assert.equal(new URL(page.url()).pathname,url.pathname);
     assert.equal(new URL(page.url()).searchParams.get('q'),'excited');
     const source=await page.locator('footer a').getAttribute('href');assert.equal(source,base+'source.json');
     assert.equal((await fetch(origin+source)).status,200);
    }
    await page.goto(origin+base);await page.waitForURL(origin+base+'en/');
    assert.deepEqual(errors,[]);
   } finally {await context.close();server.kill();await new Promise(resolve=>server.once('exit',resolve));}
  }
  console.log('Root and subpath browser checks passed.');
 } finally {if(browser)await browser.close();execFileSync('python3',['build.py','--dev']);}
})().catch(e=>{console.error(e);process.exitCode=1;});
