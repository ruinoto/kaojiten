'use strict';
(async () => {
 const language = document.documentElement.lang;
 document.querySelectorAll('[data-language]').forEach(a => {
  a.search = location.search;
  a.addEventListener('click', () => {try {localStorage.setItem('kaojiten-language', a.dataset.language);} catch (_) {}});
 });
 const data = await (await fetch(document.body.dataset.catalog)).json();
 const t = key => data.ui[key][language];
 const entries = new Map(data.entries.map(e => [e.id, e]));
 const fold = value => Array.from(value.normalize('NFKC'), c => data.fold[c] || c.toLowerCase()).join('');
 const grams = value => {const a=Array.from(fold(value));return new Set(a.flatMap((_,i)=>[2,3].filter(n=>i+n<=a.length).map(n=>a.slice(i,i+n).join(''))));};
 const similarity = (a,b) => {const x=grams(a),y=grams(b);return [...x].filter(g=>y.has(g)).length/Math.max(1,new Set([...x,...y]).size);};
 document.querySelectorAll('[data-copy]').forEach(button => button.addEventListener('click', async () => {
  const status=button.querySelector('.status');
  try {await navigator.clipboard.writeText(entries.get(button.dataset.copy).glyph); status.textContent=t('copied')+' ✓';}
  catch (_) {status.textContent=t('failed');}
 }));
 const motion=matchMedia('(prefers-reduced-motion: reduce)');
 const players=[...document.querySelectorAll('[data-play]')];
 function stop(row){row.classList.remove('playing'); const svg=row.querySelector('svg');svg.pauseAnimations();svg.setCurrentTime(0);}
 function motionChanged(){players.forEach(button=>{button.hidden=motion.matches;if(motion.matches)stop(button.closest('.entry'));});}
 motion.addEventListener('change',motionChanged);motionChanged();
 players.forEach(button=>button.addEventListener('click',async()=>{
  if(motion.matches)return;
  await document.fonts.ready;if(motion.matches)return;
  const row=button.closest('.entry'),svg=row.querySelector('svg'),specimen=row.querySelector('.specimen');
  stop(row);
  const origin=svg.getBoundingClientRect(),font=getComputedStyle(specimen);
  svg.style.fontSize=font.fontSize;svg.style.fontWeight=font.fontWeight;
  for(const node of specimen.querySelectorAll('[data-part]')){
   const range=document.createRange();range.selectNodeContents(node);const rect=range.getBoundingClientRect();
   const text=svg.querySelector('[data-part="'+node.dataset.part+'"]');
   text.setAttribute('x',rect.left-origin.left);text.setAttribute('y',rect.top-origin.top);
  }
  const animations=[...svg.querySelectorAll('animate,animateTransform')];
  svg.setCurrentTime(0);svg.unpauseAnimations();row.classList.add('playing');
  animations[0].beginElement();
  const last=animations[animations.length-1];
  last.addEventListener('endEvent',()=>row.classList.remove('playing'),{once:true});
 }));
 window.addEventListener('resize',()=>players.forEach(b=>stop(b.closest('.entry'))));
 const form=document.querySelector('.filters');if(!form)return;
 const rows=[...document.querySelectorAll('.entry')];
 const controls=['q','gesture','effect','intensity'];
 function readURL(){const p=new URLSearchParams(location.search);for(const k of controls)form.elements[k].value=p.get(k)??(k==='intensity'?'-1':'');}
 function update(write=true){
  const values=Object.fromEntries(controls.map(k=>[k,form.elements[k].value]));
  if(write){const p=new URLSearchParams();for(const [k,v] of Object.entries(values))if(v && v!=='-1')p.set(k,v);history.replaceState(null,'',location.pathname+(p.size?'?'+p:''));}
  document.querySelectorAll('[data-language]').forEach(a=>a.search=location.search);
  const level=values.intensity;
  // Labels come from the shared catalog, including all four intensity labels.
  const label=level==='-1'?t('all'):data.intensity[level][language];
  document.querySelector('#intensity-label').textContent=label;
  form.elements.intensity.setAttribute('aria-valuetext',label);
  const query=fold(values.q.trim());const reverse=/[^\p{L}\p{N}\s]/u.test(query);
  let count=0;
  for(const row of rows){const e=entries.get(row.dataset.id);const score=query?similarity(query,e.glyph):0;
   const match=(!query||e.search.includes(query)||(reverse&&score>.12))&&(!values.gesture||e.gesture===values.gesture)&&(!values.effect||e.effect===values.effect)&&(level==='-1'||e.intensity===Number(level));
   row.hidden=!match;row.dataset.score=String(score);if(match)count++;
  }
  document.querySelector('.empty').hidden=count>0;
  document.querySelectorAll('.family-section').forEach(s=>{const members=rows.filter(r=>r.parentElement===s);members.sort((a,b)=>reverse?Number(b.dataset.score)-Number(a.dataset.score):rows.indexOf(a)-rows.indexOf(b));members.forEach(r=>s.append(r));s.hidden=!members.some(r=>!r.hidden);});
 }
 readURL();update(false);form.addEventListener('submit',e=>e.preventDefault());form.addEventListener('input',()=>update());form.addEventListener('reset',()=>setTimeout(()=>update(),0));window.addEventListener('popstate',()=>{readURL();update(false);});
})();
