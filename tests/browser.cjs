const {chromium}=require('playwright');
const {spawn,execFileSync}=require('node:child_process');
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const origin='http://127.0.0.1:3137';const server=spawn('python3',['tests/serve.py','3137'],{stdio:'ignore'});
const data=JSON.parse(fs.readFileSync(path.join('_site/assets',fs.readdirSync('_site/assets').find(f=>/^catalog\..*json$/.test(f)))));
const direction=/[\u200e\u200f\u202a-\u202e\u2066-\u2069]/;
(async()=>{let browser;try{
 for(let n=0;n<60;n++){try{await fetch(origin);break;}catch{await new Promise(r=>setTimeout(r,100));}}
 browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_PATH?{executablePath:process.env.CHROMIUM_PATH}:{})});
 const context=await browser.newContext({permissions:['clipboard-read','clipboard-write']});const page=await context.newPage();const errors=[];page.on('pageerror',e=>errors.push(e.message));
 async function ready(url){await page.goto(origin+url);await page.waitForFunction(()=>document.body.dataset.ready==='true');await page.evaluate(()=>document.fonts.ready);}
 async function width(){assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'horizontal overflow: '+page.url());}
 async function copy(locator,glyph){await locator.click();assert.equal(await page.evaluate(()=>navigator.clipboard.readText()),glyph);assert(!direction.test(glyph));}
 for(const size of [320,390,1440]){
  await page.setViewportSize({width:size,height:size===390?844:900});
  for(const lang of ['en','ja']){
   await ready('/'+lang+'/');await width();
   const ids=await page.locator('.dictionary .entry').evaluateAll(nodes=>nodes.map(n=>n.dataset.id));
   assert.deepEqual([...ids].sort(),data.entries.map(e=>e.id).sort(),'every catalogue entry occurs once');
   const last=page.locator('.dictionary .entry').last();await last.scrollIntoViewIfNeeded();
   assert(await last.evaluate(n=>{const r=n.getBoundingClientRect();return r.top<innerHeight&&r.bottom>0;}),'final entry is reachable by scrolling');
   const fonts=await page.locator('.specimen').evaluateAll(ns=>ns.map(n=>parseFloat(getComputedStyle(n).fontSize)));assert(fonts.every(n=>n>=15&&n<=16));
   const tiny=await page.evaluate(()=>[...document.querySelectorAll('body *')].filter(n=>n.getClientRects().length&&[...n.childNodes].some(c=>c.nodeType===3&&c.textContent.trim())&&parseFloat(getComputedStyle(n).fontSize)<11).map(n=>n.outerHTML));assert.deepEqual(tiny,[]);
   const sizes=await page.evaluate(()=>[...new Set([...document.querySelectorAll('body *')].filter(n=>n.getClientRects().length).map(n=>getComputedStyle(n).fontSize))]);assert(sizes.length<=3,JSON.stringify(sizes));
   for(const e of data.entries){
    const row=page.locator(`.dictionary [data-id="${e.id}"]`);assert((await row.boundingBox()).height>=32);
    await copy(row.locator('[data-copy]'),e.glyph);assert.equal(await row.getAttribute('open'),null,'copy must not expand');
    await row.locator('summary').click();assert.notEqual(await row.getAttribute('open'),null);await width();await row.locator('summary').click();
   }
   const xs=await page.locator('#gattsu-pose .base').evaluateAll(ns=>ns.map(n=>n.getBoundingClientRect().x));assert(Math.max(...xs)-Math.min(...xs)<1);
   await page.locator('[name=intensity]').selectOption('2');const x=await page.locator('#gattsu-pose .entry:visible .base').first().boundingBox();assert(Math.abs(x.x-xs[0])<1);
   await page.locator('[type=reset]').click();await page.waitForTimeout(30);
   await page.locator('[data-view]').click();assert(await page.locator('body').evaluate(n=>n.classList.contains('matrix')));await width();
   assert(await page.locator('.matrix-cell[data-effect=sparkle][data-intensity="2"]').count());
   await copy(page.locator('#gattsu-pose-sparkle [data-copy]'),data.entries.find(e=>e.id==='gattsu-pose-sparkle').glyph);
   await page.locator('[data-view]').click();
   const ex=page.locator('#sounanda');assert(await ex.locator('.example-kind').innerText().then(t=>t.includes('Constructed example')&&t.includes('作例')));
   const starts=await ex.locator('.example-face').evaluateAll(ns=>ns.map(n=>n.getBoundingClientRect().x));assert(Math.max(...starts)-Math.min(...starts)<1);
   const documentExampleEntries=new Set(await ex.locator('[data-example-entry]').evaluateAll(nodes=>nodes.map(n=>n.dataset.exampleEntry)));
   for(const e of data.entries.filter(e=>documentExampleEntries.has(e.id))){
    const row=ex.locator(`[data-example-entry="${e.id}"]`);assert.equal(await row.locator('.sentence-face').textContent(),'そうなんだ'+e.glyph);
    await copy(row.locator('[data-copy]'),e.glyph);await row.locator('.reading').click();assert(await page.locator('#'+e.id).evaluate(n=>n.open));
    await page.locator(locationAnchor(await row.locator('.reading').getAttribute('href'))+' .example-backlink').click();assert.equal(new URL(page.url()).hash,'#sounanda');
   }
   await width();
  }
 }
 function locationAnchor(href){return href.slice(href.indexOf('#'));}
 for(const lang of ['en','ja']){
  const sparkle=data.entries.filter(e=>e.effect==='sparkle');
  await ready(`/${lang}/?effect=sparkle`);assert.deepEqual(await page.locator('.dictionary .entry:visible').evaluateAll(ns=>ns.map(n=>n.dataset.id).sort()),sparkle.map(e=>e.id).sort());
  assert((await page.locator('[data-language]').getAttribute('href')).includes('?effect=sparkle'));
  assert((await page.locator('[name=effect] option[value=sparkle]').textContent()).endsWith(`(${sparkle.length})`));
  await page.locator('[name=provenance]').selectOption('original');assert.deepEqual(await page.locator('.dictionary .entry:visible').evaluateAll(ns=>ns.map(n=>n.dataset.id).sort()),sparkle.filter(e=>e.provenance.kind==='original').map(e=>e.id).sort());
  await page.locator('[type=reset]').click();await page.waitForTimeout(30);
  for(const test of JSON.parse(fs.readFileSync('tests/search-queries.json','utf8'))){
   await page.locator('[name=q]').fill(test.q);
   const ids=await page.locator('.dictionary .entry:visible').evaluateAll(nodes=>nodes.map(n=>n.dataset.id));
   for(const id of test.expected)assert(ids.includes(id),`${lang}: ${test.q} missing ${id}`);
   for(const id of test.excluded||[])assert(!ids.includes(id),`${lang}: ${test.q} unexpected ${id}`);
   if(test.empty)assert.equal(ids.length,0);
  }
  for(const concept of data.feelings.concept){
   const expected=data.entries.filter(e=>e.feelings.includes(concept.id)).map(e=>e.id);
   assert(expected.length,`feeling without faces: ${concept.id}`);
   const terms=[...Object.values(concept.label),...(concept.aliases||[]).flatMap(Object.values)];
   for(const term of terms){
    await page.locator('[name=q]').fill(term);
    const ids=await page.locator('.dictionary .entry:visible').evaluateAll(nodes=>nodes.map(n=>n.dataset.id));
    for(const id of expected)assert(ids.includes(id),`${lang}: feeling ${concept.id} / ${term} missing ${id}`);
   }
  }
  await ready(`/${lang}/?q=excited&gesture=pause`);assert.equal(await page.locator('.dictionary .entry:visible').count(),0);
  await ready(`/${lang}/?q=excited`);assert(await page.locator('#gattsu-pose-sparkle').isVisible());
  await page.locator('[data-language]').click();await page.waitForFunction(()=>document.body.dataset.ready==='true');
  assert.equal(new URL(page.url()).searchParams.get('q'),'excited');assert(await page.locator('#gattsu-pose-sparkle').isVisible());
  for(const query of ['Fist pump, combining','結合文字','ｸﾞｯ','( •̀ᴗ•́ )و彡✧']){await page.locator('[name=q]').fill(query);assert(await page.locator('.dictionary .entry:visible').count()>0);}
  await ready(`/${lang}/entry/gattsu-pose-sparkle/`);assert.equal(new URL(page.url()).hash,'#gattsu-pose-sparkle');assert(await page.locator('#gattsu-pose-sparkle').evaluate(n=>n.open));
  await ready(`/${lang}/family/gattsu-pose/`);assert.equal(new URL(page.url()).hash,'#gattsu-pose');
 }
 await ready('/en/');await page.keyboard.press('/');assert(await page.locator('[name=q]').evaluate(n=>n===document.activeElement));await page.keyboard.press('Escape');await page.locator('[name=q]').evaluate(n=>n.blur());
 await page.keyboard.press('j');assert.equal(await page.locator('.selected').getAttribute('id'),'gattsu-pose-plain');await page.keyboard.press('c');assert.equal(await page.evaluate(()=>navigator.clipboard.readText()),data.entries[0].glyph);
 await page.keyboard.press('Enter');assert(await page.locator('.selected').evaluate(n=>n.open));await page.keyboard.press('Enter');await page.keyboard.press('j');assert.equal(await page.locator('.selected').getAttribute('id'),'gattsu-pose-sparkle');await page.keyboard.press('k');assert.equal(await page.locator('.selected').getAttribute('id'),'gattsu-pose-plain');await page.keyboard.press('j');
 const row=page.locator('#gattsu-pose-sparkle'),svg=row.locator('svg');const faceX=await row.locator('.specimen [data-part=face]').evaluate(n=>n.getBoundingClientRect().x);
 await page.keyboard.press('p');await page.waitForFunction(()=>document.querySelector('#gattsu-pose-sparkle').classList.contains('playing'));
 await svg.evaluate(s=>{s.pauseAnimations();s.setCurrentTime(.18);});const mid=await svg.evaluate(s=>({y:s.querySelector('[data-part=arm]').transform.animVal.getItem(0).matrix.f,x:s.querySelector('[data-part=face]').getBoundingClientRect().x}));assert(mid.y<-2);assert(Math.abs(mid.x-faceX)<1);
 await svg.evaluate(s=>s.setCurrentTime(1));assert.equal(await svg.evaluate(s=>{const l=s.querySelector('[data-part=arm]').transform.animVal;return l.numberOfItems?l.getItem(0).matrix.f:0;}),0);
 await copy(row.locator('[data-copy]'),data.entries.find(e=>e.id==='gattsu-pose-sparkle').glyph);
 assert.equal(await page.locator('[data-play]').count(),data.entries.filter(e=>e.performance).length);
 await row.locator('[data-play]').click();await page.emulateMedia({reducedMotion:'reduce'});await page.waitForFunction(()=>[...document.querySelectorAll('[data-play]')].every(n=>n.hidden));assert.equal(await page.locator('.playing').count(),0);assert(await svg.evaluate(s=>s.animationsPaused()));
 await page.emulateMedia({reducedMotion:'no-preference'});await row.locator('[data-play]').waitFor({state:'visible'});
 await ready('/en/');const session=await context.newCDPSession(page);await session.send('DOM.enable');await session.send('CSS.enable');const doc=await session.send('DOM.getDocument');
 const chars=[...new Set(data.entries.map(e=>e.glyph).join(''))];const fontReport={};
 for(let i=0;i<chars.length;i++){
  const char=chars[i];await page.evaluate(({char,i})=>{const n=document.createElement('span');n.id='probe-'+i;n.className='specimen-inline';n.style.fontSize='16px';n.lang='ja';n.textContent=/\p{M}/u.test(char)?' '+char:char;document.body.append(n);},{char,i});
  await page.evaluate(()=>document.fonts.ready);const node=await session.send('DOM.querySelector',{nodeId:doc.root.nodeId,selector:'#probe-'+i});const {fonts}=await session.send('CSS.getPlatformFontsForNode',{nodeId:node.nodeId});
  fontReport['U+'+char.codePointAt(0).toString(16).toUpperCase()]=fonts.map(f=>f.familyName);for(const f of fonts)if(f.glyphCount)assert(f.isCustomFont,`unvendored ${char}: ${f.familyName}`);
  if(char.trim()&&char.codePointAt(0)<128)assert(fonts.length&&fonts.every(f=>f.familyName.includes('BIZ UDGothic')),JSON.stringify({char,fonts}));
  await page.locator('#probe-'+i).evaluate(n=>n.remove());
 }
 for(const char of ['ᴗ','و','✧'])assert(fontReport['U+'+char.codePointAt(0).toString(16).toUpperCase()].length);
 const advances=await page.evaluate(()=>{const n=document.createElement('span');n.className='specimen-inline';n.style.cssText='font-size:16px;white-space:pre';n.textContent='(^_;)｀';document.body.append(n);const widths=Array.from(n.textContent,(_,i)=>{const r=document.createRange();r.setStart(n.firstChild,i);r.setEnd(n.firstChild,i+1);return r.getBoundingClientRect().width;});n.remove();return widths;});
 assert(advances.slice(0,5).every(w=>Math.abs(w-advances[0])<.1));assert(Math.abs(advances[5]-2*advances[0])<.1);
 const order=await page.evaluate(()=>{const n=document.createElement('bdi');n.dir='ltr';n.className='specimen-inline';n.lang='ja';n.style.fontSize='16px';n.textContent='( •̀_•́ )و彡✧';document.body.append(n);const r=c=>{const a=document.createRange(),i=n.textContent.indexOf(c);a.setStart(n.firstChild,i);a.setEnd(n.firstChild,i+1);return a.getBoundingClientRect().x;};const result=[r(')'),r('و'),r('彡')];n.remove();return result;});assert(order[0]<order[1]&&order[1]<order[2]);
 const corpus=JSON.parse(execFileSync('python3',['-c',"import json,font_assets;print(json.dumps(''.join(map(chr,sorted(font_assets.source_characters()|font_assets.page_characters(font_assets.ROOT/'_site'))))))"],{encoding:'utf8'}));
 await page.evaluate(text=>{const n=document.createElement('div');n.id='corpus';n.style.cssText='font-family:JP,Latin,Arabic,Symbols,sans-serif;white-space:pre-wrap';n.textContent=text;document.body.append(n);},corpus);await page.evaluate(()=>document.fonts.ready);const n=await session.send('DOM.querySelector',{nodeId:doc.root.nodeId,selector:'#corpus'});for(const f of(await session.send('CSS.getPlatformFontsForNode',{nodeId:n.nodeId})).fonts)if(f.glyphCount)assert(f.isCustomFont,f.familyName);await page.locator('#corpus').evaluate(n=>n.remove());
 fs.mkdirSync('test-results',{recursive:true});fs.writeFileSync('test-results/font-runs.json',JSON.stringify(fontReport,null,2));
 await page.setViewportSize({width:1440,height:900});await page.emulateMedia({colorScheme:'dark'});await ready('/en/');await page.screenshot({path:'test-results/desktop-dark.png',fullPage:true});
 await page.setViewportSize({width:390,height:844});await page.emulateMedia({colorScheme:'light'});await ready('/ja/');await page.screenshot({path:'test-results/mobile.png',fullPage:true});await width();
 await page.locator('[data-language]').click();await page.goto(origin+'/');await page.waitForURL(origin+'/en/');
 const reduced=await browser.newContext({reducedMotion:'reduce',locale:'ja-JP'});const rp=await reduced.newPage();await rp.goto(origin+'/');await rp.waitForURL(origin+'/ja/');await rp.waitForFunction(()=>document.body.dataset.ready==='true');assert.equal(await rp.locator('[data-play]:visible').count(),0);await rp.locator('[data-play]').evaluate(b=>b.click());assert.equal(await rp.locator('.playing').count(),0);await reduced.close();
 assert.deepEqual(errors,[]);console.log('Browser checks passed: reachability, fonts, anchors, matrix, senses, keyboard, clipboard, bidi and reduced motion.');
}finally{if(browser)await browser.close();server.kill();}})().catch(e=>{console.error(e);process.exitCode=1;});
