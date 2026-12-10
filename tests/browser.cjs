/* Repeatable browser checks. npm install; npx playwright install chromium; node tests/browser.cjs */
const {chromium}=require('playwright');
const {spawn,execFileSync}=require('node:child_process');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const port=3137,origin=`http://127.0.0.1:${port}`;
const server=spawn('python3',['-m','http.server',String(port),'--bind','127.0.0.1','--directory','_site'],{stdio:'ignore'});
const data=JSON.parse(fs.readFileSync(path.join('_site/assets',fs.readdirSync('_site/assets').find(f=>/^catalog\..*json$/.test(f)))));
const controls=/[\u200e\u200f\u202a-\u202e\u2066-\u2069]/;
(async()=>{
 let browser;
 try{
  for(let n=0;n<60;n++){try{await fetch(origin);break;}catch{await new Promise(r=>setTimeout(r,100));}}
  browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_PATH?{executablePath:process.env.CHROMIUM_PATH}:{})});
  const context=await browser.newContext({permissions:['clipboard-read','clipboard-write']});
  const page=await context.newPage();const errors=[];page.on('pageerror',e=>errors.push(e.message));
  async function ready(url){await page.goto(origin+url);await page.evaluate(()=>document.fonts.ready);await page.waitForFunction(()=>document.querySelector('.filters')?document.querySelector('[name=intensity]').getAttribute('aria-valuetext'):true);await page.waitForTimeout(150);}
  async function width(){assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'horizontal overflow at '+page.url());}
  for(const size of [320,390,1440]){
   await page.setViewportSize({width:size,height:900});
   for(const lang of ['en','ja']){
    await ready(`/${lang}/`);await width();
    for(const e of data.entries){
     await page.locator(`[data-copy="${e.id}"]`).click();
     const actual=await page.evaluate(()=>navigator.clipboard.readText());assert.equal(actual,e.glyph);assert(!controls.test(actual));
    }
    for(const family of new Set(data.entries.map(e=>e.family))){
     await ready(`/${lang}/family/${family}/`);await width();
     const xs=await page.locator('.base').evaluateAll(nodes=>nodes.map(n=>n.getBoundingClientRect().x));assert(Math.max(...xs)-Math.min(...xs)<1);
     const original=xs[0];await page.locator('[name=intensity]').fill('2');
     const after=await page.locator('.entry:visible .base').first().boundingBox();assert(Math.abs(after.x-original)<1);
    }
    for(const e of data.entries){await ready(`/${lang}/entry/${e.id}/`);await width();}
   }
  }
  for(const lang of ['en','ja']){
   await ready(`/${lang}/?effect=sparkle`);assert.equal(await page.locator('.entry:visible').count(),2);
   assert((await page.locator('[data-language]').getAttribute('href')).endsWith('?effect=sparkle'));
   await page.locator('button[type=reset]').click();await page.waitForTimeout(50);
   for(const query of ['Quiet success','静かな成功','ｸﾞｯ','( •̀ᴗ•́ )و彡✧']){
    await page.locator('[name=q]').fill(query);assert(await page.locator('.entry:visible').count()>0,query);
    if(query.includes('彡'))assert.equal(await page.locator('.entry:visible').first().getAttribute('data-id'),'gattsu-pose-sparkle');
   }
  }
  await ready('/en/');
  // Actual fallback coverage through browser font runs, not just document.fonts.check.
  const session=await context.newCDPSession(page);await session.send('DOM.enable');await session.send('CSS.enable');
  const doc=await session.send('DOM.getDocument');
  const nodes=await session.send('DOM.querySelectorAll',{nodeId:doc.root.nodeId,selector:'.specimen [data-part]'});
  const fontNames=new Set();for(const nodeId of nodes.nodeIds){const {fonts}=await session.send('CSS.getPlatformFontsForNode',{nodeId});for(const f of fonts){if(f.glyphCount){assert(f.isCustomFont,`unvendored font ${f.familyName}`);fontNames.add(f.familyName);}}}
  assert([...fontNames].some(n=>n.includes('Arabic')));assert([...fontNames].some(n=>n.includes('Symbols')));
  // Exercise the full page and dynamic-UI repertoire against the actual browser
  // font stack, not only a manifest or document.fonts.check().
  const corpus=JSON.parse(execFileSync('python3',['-c',"import json,font_assets;print(json.dumps(''.join(map(chr,sorted(font_assets.source_characters()|font_assets.page_characters(font_assets.ROOT/'_site'))))))"],{encoding:'utf8'}));
  await page.evaluate(text=>{const probe=document.createElement('div');probe.id='font-coverage-probe';probe.style.cssText='font-family:JP,Latin,Arabic,Symbols,sans-serif;white-space:pre-wrap';probe.textContent=text;document.body.append(probe);},corpus);
  await page.evaluate(()=>document.fonts.ready);
  const probeNode=await session.send('DOM.querySelector',{nodeId:doc.root.nodeId,selector:'#font-coverage-probe'});
  const probeFonts=await session.send('CSS.getPlatformFontsForNode',{nodeId:probeNode.nodeId});
  assert(probeFonts.fonts.length);for(const f of probeFonts.fonts)if(f.glyphCount)assert(f.isCustomFont,`Page corpus fell back to ${f.familyName}`);
  await page.locator('#font-coverage-probe').evaluate(n=>n.remove());
  const order=await page.evaluate(()=>{
   const fixture=document.createElement('bdi');fixture.dir='ltr';fixture.lang='ja';fixture.style.cssText='font-family:JP,Latin,Arabic,Symbols,sans-serif;font-size:40px;white-space:pre';fixture.textContent='( •̀_•́ )و彡✧';document.body.append(fixture);
   const text=fixture.firstChild;const rect=c=>{const i=text.textContent.indexOf(c),r=document.createRange();r.setStart(text,i);r.setEnd(text,i+1);return r.getBoundingClientRect().x;};
   const result=[rect(')'),rect('و'),rect('彡')];fixture.remove();return result;
  });assert(order[0]<order[1]&&order[1]<order[2],JSON.stringify(order));
  assert.equal(await page.locator('.play:visible').count(),data.entries.filter(e=>e.performance).length);
  const row=page.locator('[data-id="gattsu-pose-sparkle"]');const svg=row.locator('svg');
  const faceX=await row.locator('.specimen [data-part=face]').evaluate(n=>n.getBoundingClientRect().x);
  await row.locator('.play').click();
  await svg.evaluate(s=>{s.pauseAnimations();s.setCurrentTime(.18);});
  const mid=await svg.evaluate(s=>{const arm=s.querySelector('[data-part=arm]'),face=s.querySelector('[data-part=face]');return {y:arm.transform.animVal.getItem(0).matrix.f,x:face.getBoundingClientRect().x};});
  assert(mid.y < -2);assert(Math.abs(mid.x-faceX)<1,JSON.stringify({mid,faceX}));
  await svg.evaluate(s=>s.setCurrentTime(1));
  const rest=await svg.evaluate(s=>{const list=s.querySelector('[data-part=arm]').transform.animVal;return list.numberOfItems?list.getItem(0).matrix.f:0;});assert.equal(rest,0);
  await row.locator('[data-copy]').click();assert.equal(await page.evaluate(()=>navigator.clipboard.readText()),data.entries.find(e=>e.id==='gattsu-pose-sparkle').glyph);
  await row.locator('.play').click();
  await page.emulateMedia({reducedMotion:'reduce'});
  await page.waitForFunction(()=>[...document.querySelectorAll('.play')].every(b=>b.hidden));assert.equal(await page.locator('.play:visible').count(),0);assert.equal(await page.locator('.playing').count(),0);
  assert(await svg.evaluate(s=>s.animationsPaused()));
  await page.emulateMedia({reducedMotion:'no-preference'});await page.locator('.play').waitFor({state:'visible'});assert.equal(await page.locator('.play:visible').count(),1);
  await page.emulateMedia({colorScheme:'dark'});await width();
  fs.mkdirSync('test-results',{recursive:true});await page.screenshot({path:'test-results/desktop-dark.png',fullPage:true});
  await page.setViewportSize({width:390,height:844});await page.emulateMedia({colorScheme:'light'});await ready('/ja/family/gattsu-pose/');await page.screenshot({path:'test-results/mobile.png',fullPage:true});
  // Explicit language selection survives root navigation.
  await page.locator('[data-language]').click();await page.goto(origin+'/');await page.waitForURL(origin+'/en/');
  const ja=await browser.newContext({locale:'ja-JP'});const jp=await ja.newPage();await jp.goto(origin+'/');await jp.waitForURL(origin+'/ja/');await ja.close();
  const reduced=await browser.newContext({reducedMotion:'reduce'});const rp=await reduced.newPage();await rp.goto(origin+'/en/');await rp.waitForTimeout(300);assert.equal(await rp.locator('.play:visible').count(),0);await rp.locator('.play').evaluate(b=>b.click());await rp.waitForTimeout(100);assert.equal(await rp.locator('.playing').count(),0);await reduced.close();
  assert.deepEqual(errors,[]);console.log('Browser checks passed: exact clipboard, routes, search, widths, fonts, bidi and performances.');
 }finally{if(browser)await browser.close();server.kill();}
})().catch(e=>{console.error(e);process.exitCode=1;});
