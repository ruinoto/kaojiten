const {chromium}=require('playwright');
const {spawn}=require('node:child_process');
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const origin='http://127.0.0.1:3141';
const data=JSON.parse(fs.readFileSync(path.join('_site/assets',fs.readdirSync('_site/assets').find(f=>/^catalog\..*json$/.test(f)))));
const families=Map.groupBy(data.entries,e=>e.family);
const server=spawn('python3',['tests/serve.py','3141'],{stdio:'ignore'});
(async()=>{let browser;try{
 for(let n=0;n<60;n++){try{await fetch(origin);break;}catch{await new Promise(r=>setTimeout(r,100));}}
 browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_PATH?{executablePath:process.env.CHROMIUM_PATH}:{})});
 const context=await browser.newContext({permissions:['clipboard-read','clipboard-write']});const page=await context.newPage();const errors=[];page.on('pageerror',e=>errors.push(e.message));
 async function ready(url){await page.goto(origin+url);await page.waitForFunction(()=>document.body.dataset.ready==='true');await page.evaluate(()=>document.fonts.ready);}
 async function width(){assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'horizontal overflow');}
 for(const size of [320,390,1440])for(const lang of ['en','ja']){
  await page.setViewportSize({width:size,height:844});await ready(`/${lang}/?view=family`);
  assert.equal(await page.locator('.dictionary .entry:visible').count(),families.size);
  for(const group of families.values()){
   const family=page.locator('.family-section').filter({has:page.locator(`[data-variant="${group[0].id}"]`)});let baseX;
   assert.equal(await family.locator('[data-variant]:visible').count(),group.length);
   for(const e of group){
    const chip=family.locator(`[data-variant="${e.id}"]`);await chip.click();
    assert.equal(await chip.getAttribute('aria-pressed'),'true');
    assert((await chip.getAttribute('aria-label')).includes(e.name.en));assert((await chip.getAttribute('aria-label')).includes(e.name.ja));
    const row=family.locator('.entry:visible');assert.equal(await row.getAttribute('id'),e.id);
    const box=await row.locator('.base').boundingBox();if(baseX!==undefined)assert(Math.abs(baseX-box.x)<1,`base moved: ${e.id}`);baseX=box.x;
    await row.locator('[data-copy]').click();assert.equal(await page.evaluate(()=>navigator.clipboard.readText()),e.glyph);assert.equal(await row.getAttribute('open'),null);
    await row.locator('summary').click();assert(await row.evaluate(n=>n.open));await width();await row.locator('summary').click();
   }
  }
  await width();const foldedHeight=(await page.locator('.dictionary').boundingBox()).height;await page.locator('[data-fold]').click();assert.equal(await page.locator('.dictionary .entry:visible').count(),data.entries.length);assert(foldedHeight<(await page.locator('.dictionary').boundingBox()).height,'folded families should use less vertical space');
  await page.locator('[data-fold]').click();assert.equal(await page.locator('.dictionary .entry:visible').count(),families.size);
  await page.reload();await page.waitForFunction(()=>document.body.dataset.ready==='true');assert(await page.locator('body').evaluate(n=>n.classList.contains('folded')));
  await page.locator('[data-language]').click();await page.waitForFunction(()=>document.body.dataset.ready==='true');assert.equal(new URL(page.url()).searchParams.get('view'),'family');
  for(const e of data.entries){
   await ready(`/${lang}/?view=family#${e.id}`);assert(await page.locator('#'+e.id).isVisible());assert(await page.locator('#'+e.id).evaluate(n=>n.open));assert.equal(await page.locator(`[data-variant="${e.id}"]`).getAttribute('aria-pressed'),'true');
  }
  await ready(`/${lang}/?view=family&effect=sparkle`);
  const matches=data.entries.filter(e=>e.effect==='sparkle');assert.equal(await page.locator('[data-variant]:visible').count(),matches.length);
  for(const e of matches){await page.locator(`[data-variant="${e.id}"]`).click();assert(await page.locator('#'+e.id).isVisible());}
  await page.locator('[name=q]').fill('zzzzzzzzzzzz');assert.equal(await page.locator('.dictionary .entry:visible').count(),0);
  await page.locator('[type=reset]').click();await page.waitForFunction(()=>document.querySelector('.empty').hidden);assert.equal(await page.locator('.dictionary .entry:visible').count(),families.size);
  await page.locator('[data-view]').click();assert(await page.locator('body').evaluate(n=>n.classList.contains('matrix')&&!n.classList.contains('folded')));
  await page.locator('[data-fold]').click();assert(await page.locator('body').evaluate(n=>!n.classList.contains('matrix')&&n.classList.contains('folded')));
 }
 await page.emulateMedia({reducedMotion:'reduce'});await ready('/en/?view=family');
 for(const e of data.entries){await page.locator(`[data-variant="${e.id}"]`).click();assert(await page.locator('#'+e.id).isVisible());assert.equal(await page.locator('.playing').count(),0);}
 await page.locator('[name=q]').focus();await page.keyboard.press('Tab');await page.locator('[name=gesture]').evaluate(n=>n.blur());await page.keyboard.press('j');assert.equal(await page.locator('.entry.selected:visible').count(),1);
 assert.deepEqual(errors,[]);console.log('Folded families passed: all variants, alignment, copy, anchors, filtering, views and reduced motion in both locales.');
}finally{if(browser)await browser.close();server.kill();}})().catch(e=>{console.error(e);process.exitCode=1;});
