const {chromium}=require('playwright');
const {spawn,execFileSync}=require('node:child_process');
const assert=require('node:assert/strict');
const terms=JSON.parse(execFileSync('python3',['-c','import json,build,vocabulary;print(json.dumps(vocabulary.load([e for f in build.load()[2] for e in f["entry"]])))'],{encoding:'utf8'}));
const origin='http://127.0.0.1:3141',server=spawn('python3',['tests/serve.py','3141'],{stdio:'ignore'});
(async()=>{let browser;try{
 for(let i=0;i<60;i++){try{await fetch(origin);break;}catch{await new Promise(r=>setTimeout(r,100));}}
 browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_PATH?{executablePath:process.env.CHROMIUM_PATH}:{})});
 const page=await browser.newPage();const errors=[];page.on('pageerror',e=>errors.push(e.message));
 const visible=()=>page.locator('.dictionary .entry:visible').evaluateAll(ns=>ns.map(n=>n.dataset.id).sort());
 async function ready(path){await page.goto(origin+path);await page.waitForFunction(()=>document.body.dataset.ready==='true');}
 for(const lang of ['en','ja']){
  for(const size of [320,390,1440]){
   await page.setViewportSize({width:size,height:900});await ready(`/${lang}/`);
   assert.equal(await page.locator('.vocabulary').getAttribute('open'),null);
   const all=await visible();await page.locator('.vocabulary>summary').click();
   for(const term of terms){
    await page.locator('[name=q]').fill('no-matching-word');
    await page.locator(`[data-term="${term.id}"]`).click();
    assert.deepEqual(await visible(),[...term.entries].sort());
    assert.equal(new URL(page.url()).searchParams.get('term'),term.id);
    assert.equal(await page.locator(`[data-term="${term.id}"]`).getAttribute('aria-pressed'),'true');
    assert.equal(await page.locator('[name=q]').inputValue(),'');
    assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'expanded vocabulary overflow');
    await page.reload();await page.waitForFunction(()=>document.body.dataset.ready==='true');
    assert.deepEqual(await visible(),[...term.entries].sort());
    await page.locator('[data-language]').click();await page.waitForFunction(()=>document.body.dataset.ready==='true');
    assert.deepEqual(await visible(),[...term.entries].sort());
    await page.locator(`[data-term="${term.id}"]`).click();assert.deepEqual(await visible(),all);
   }
   await page.locator(`[data-term="${terms[0].id}"]`).click();await page.locator('[type=reset]').click();
   await page.waitForFunction(()=>!new URL(location.href).searchParams.has('term'));assert.deepEqual(await visible(),all);
  }
  await ready(`/${lang}/?term=unknown`);assert((await visible()).length>0);
  await ready(`/${lang}/?term=shonbori#caret-smile`);assert(await page.locator('#caret-smile').evaluate(n=>n.open));assert(await page.locator('#caret-smile').isVisible());
 }
 assert.deepEqual(errors,[]);console.log('Vocabulary: all terms, associations, locales, URLs, reset, anchors and widths passed.');
}finally{if(browser)await browser.close();server.kill();}})().catch(e=>{console.error(e);process.exitCode=1;});
