'use strict';
(async()=>{
 const lang=document.documentElement.lang;
 const data=await(await fetch(document.body.dataset.catalog)).json();
 const t=k=>data.ui[k][lang];const entries=new Map(data.entries.map(e=>[e.id,e]));
 const rows=[...document.querySelectorAll('.dictionary .entry')];
 const form=document.querySelector('.filters');const fields=['q','gesture','effect','intensity','provenance'];
 const families=[...document.querySelectorAll('.family-section')];
 const familyChoice=new Map();const foldButton=document.querySelector('[data-fold]');
 const terms=[...document.querySelectorAll('[data-term]')];let activeTerm='';
 const termEntries=new Map(terms.map(b=>[b.dataset.term,new Set(b.dataset.entries.split(' '))]));
 const fold=v=>Array.from(v.normalize('NFKC'),c=>c>='ァ'&&c<='ヶ'?String.fromCodePoint(c.codePointAt(0)-0x60):data.fold[c]||c.toLowerCase()).join('');
 const grams=v=>{const a=Array.from(fold(v));return new Set(a.flatMap((_,i)=>[2,3].filter(n=>i+n<=a.length).map(n=>a.slice(i,i+n).join(''))));};
 const score=(a,b)=>{const x=grams(a),y=grams(b);return [...x].filter(g=>y.has(g)).length/Math.max(1,new Set([...x,...y]).size);};
 function switches(){document.querySelectorAll('[data-language]').forEach(a=>{a.search=location.search;a.hash=location.hash;});}
 document.querySelectorAll('[data-language]').forEach(a=>a.addEventListener('click',()=>{try{localStorage.setItem('kaojiten-language',a.dataset.language);}catch(_){}}));
 document.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',async event=>{event.stopPropagation();event.preventDefault();try{await navigator.clipboard.writeText(entries.get(b.dataset.copy).glyph);b.querySelector('.status').textContent=t('copied');}catch(_){b.querySelector('.status').textContent=t('failed');}}));
 const motion=matchMedia('(prefers-reduced-motion: reduce)');const players=[...document.querySelectorAll('[data-play]')];
 function stop(row){row.classList.remove('playing');const svg=row.querySelector('svg');if(svg){svg.pauseAnimations();svg.setCurrentTime(0);}}
 function motionChanged(){players.forEach(b=>{b.hidden=motion.matches;if(motion.matches)stop(b.closest('.entry'));});}
 motion.addEventListener('change',motionChanged);motionChanged();
 players.forEach(button=>button.addEventListener('click',async()=>{
  if(motion.matches)return;await document.fonts.ready;if(motion.matches)return;
  const row=button.closest('.entry');row.open=true;const svg=row.querySelector('svg'),specimen=row.querySelector('.specimen');stop(row);
  const origin=svg.getBoundingClientRect(),font=getComputedStyle(specimen);svg.style.fontSize=font.fontSize;svg.style.fontWeight=font.fontWeight;
  for(const node of specimen.querySelectorAll('[data-part]')){const range=document.createRange();range.selectNodeContents(node);const rect=range.getBoundingClientRect();const text=svg.querySelector('[data-part="'+node.dataset.part+'"]');text.setAttribute('x',rect.left-origin.left);text.setAttribute('y',rect.top-origin.top);}
  const animations=[...svg.querySelectorAll('animate,animateTransform')];svg.setCurrentTime(0);svg.unpauseAnimations();row.classList.add('playing');animations[0].beginElement();animations.at(-1).addEventListener('endEvent',()=>row.classList.remove('playing'),{once:true});
 }));
 rows.forEach(r=>r.addEventListener('toggle',()=>{if(!r.open)stop(r);}));window.addEventListener('resize',()=>players.forEach(b=>stop(b.closest('.entry'))));
 let selected=null;
 function select(row){if(selected)selected.classList.remove('selected');selected=row;if(row){row.classList.add('selected');row.querySelector('summary').focus({preventScroll:true});}}
 rows.forEach(row=>row.querySelector('summary').addEventListener('click',()=>select(row)));
 function values(){return Object.fromEntries(fields.map(k=>[k,form.elements[k].value]));}
 function matches(e,v,omit=''){
  if(activeTerm&&!termEntries.get(activeTerm).has(e.id))return false;
  const q=fold(v.q.trim());if(omit!=='q'&&q&&!e.search.includes(q)&&!(/[^\p{L}\p{N}\s]/u.test(q)&&score(q,e.glyph)>.12))return false;
  return fields.filter(k=>k!=='q'&&k!==omit).every(k=>!v[k]||(k==='provenance'?e.provenance.kind:String(e[k]??''))===v[k]);
 }
 function familyRows(){
  const folded=document.body.classList.contains('folded');
  for(const family of families){
   const group=[...family.querySelectorAll('.entry')],matching=group.filter(r=>!r.hidden);
   const chosen=matching.find(r=>r.dataset.id===familyChoice.get(family.id))||matching[0];
   if(chosen)familyChoice.set(family.id,chosen.dataset.id);
   for(const row of group){const suppressed=folded&&row!==chosen;row.classList.toggle('variant-hidden',suppressed);if(suppressed){stop(row);row.open=false;}}
   for(const chip of family.querySelectorAll('[data-variant]')){const row=document.getElementById(chip.dataset.variant);chip.hidden=row.hidden;chip.setAttribute('aria-pressed',String(row===chosen));}
  }
  foldButton.setAttribute('aria-pressed',String(folded));foldButton.textContent=t(folded?'unfold_families':'fold_families');
 }
 document.querySelectorAll('[data-variant]').forEach(chip=>chip.addEventListener('click',()=>{
  const family=chip.closest('.family-section');familyChoice.set(family.id,chip.dataset.variant);familyRows();
  if(selected?.classList.contains('variant-hidden'))select(null);
 }));
 foldButton.addEventListener('click',()=>{
  document.body.classList.toggle('folded');document.body.classList.remove('matrix');
  const b=document.querySelector('[data-view]');b.setAttribute('aria-pressed','false');b.textContent=t('matrix');update();
 });
 function update(write=true){
  const v=values();const matrix=document.body.classList.contains('matrix');
  if(write){const p=new URLSearchParams();for(const[k,val]of Object.entries(v))if(val)p.set(k,val);if(matrix)p.set('view','matrix');else if(document.body.classList.contains('folded'))p.set('view','family');if(activeTerm)p.set('term',activeTerm);history.replaceState(null,'',location.pathname+(p.size?'?'+p:'')+location.hash);}
  terms.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.term===activeTerm)));
  for(const row of rows){const e=entries.get(row.dataset.id);row.hidden=!matches(e,v);row.style.order=/[^\p{L}\p{N}\s]/u.test(v.q)?String(-Math.round(score(v.q,e.glyph)*1000)):'0';if(row.hidden)stop(row);}
  for(const key of fields.filter(k=>k!=='q')){
   for(const option of form.elements[key].options){const count=data.entries.filter(e=>matches(e,{...v,[key]:option.value})).length;const label=option.dataset.label||t('all');option.textContent=label+' ('+count+')';}
  }
  document.querySelector('.result-count').textContent=rows.filter(r=>!r.hidden).length+'/'+rows.length;
  document.querySelector('.empty').hidden=rows.some(r=>!r.hidden);
  document.querySelectorAll('.family-section').forEach(s=>s.hidden=![...s.querySelectorAll('.entry')].some(r=>!r.hidden));
  familyRows();if(selected&&(selected.hidden||selected.classList.contains('variant-hidden')))select(null);switches();
 }
 function readURL(){const p=new URLSearchParams(location.search);activeTerm=termEntries.has(p.get('term'))?p.get('term'):'';if(activeTerm)document.querySelector('.vocabulary').open=true;for(const k of fields)form.elements[k].value=p.get(k)||'';document.body.classList.toggle('folded',p.get('view')==='family');document.body.classList.toggle('matrix',p.get('view')==='matrix');const b=document.querySelector('[data-view]');b.setAttribute('aria-pressed',String(document.body.classList.contains('matrix')));b.textContent=t(document.body.classList.contains('matrix')?'list':'matrix');}
 document.querySelector('[data-view]').addEventListener('click',()=>{document.body.classList.remove('folded');document.body.classList.toggle('matrix');const b=document.querySelector('[data-view]');b.setAttribute('aria-pressed',String(document.body.classList.contains('matrix')));b.textContent=t(document.body.classList.contains('matrix')?'list':'matrix');update();});
 document.querySelectorAll('[data-facet]').forEach(b=>b.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();form.elements[b.dataset.facet].value=b.dataset.value;update();}));
 terms.forEach(b=>b.addEventListener('click',()=>{const next=activeTerm===b.dataset.term?'':b.dataset.term;form.reset();activeTerm=next;update();document.querySelector('.dictionary').scrollIntoView({block:'start'});}));
 form.addEventListener('submit',e=>e.preventDefault());form.addEventListener('input',()=>update());form.addEventListener('reset',()=>{activeTerm='';setTimeout(()=>update(),0);});
 function anchor(){let id;try{id=decodeURIComponent(location.hash.slice(1));}catch(_){return;}if(!id)return;const target=document.getElementById(id);if(!target)return;const row=target.closest('.entry');if(row){if(row.hidden){form.reset();update();}familyChoice.set(row.closest('.family-section').id,row.dataset.id);familyRows();row.open=true;select(row);}target.scrollIntoView();switches();}
 window.addEventListener('hashchange',anchor);window.addEventListener('popstate',()=>{readURL();update(false);anchor();});
 document.addEventListener('keydown',event=>{
  if(event.ctrlKey||event.metaKey||event.altKey||event.target.matches('input,select,textarea,[contenteditable]'))return;
  if(event.key==='/'){event.preventDefault();form.elements.q.focus();return;}
  const visible=rows.filter(r=>!r.hidden&&!r.classList.contains('variant-hidden'));if(!visible.length)return;
  if(event.key==='j'||event.key==='k'){event.preventDefault();const i=visible.indexOf(selected);select(visible[Math.max(0,Math.min(visible.length-1,i+(event.key==='j'?1:-1)))]);selected.scrollIntoView({block:'nearest'});}
  else if(['c','p','Enter'].includes(event.key)&&!event.target.matches('button,a')){const row=selected||visible[0];select(row);event.preventDefault();if(event.key==='c')row.querySelector('[data-copy]').click();if(event.key==='Enter')row.open=!row.open;if(event.key==='p'&&!motion.matches){const play=row.querySelector('[data-play]');if(play){row.open=true;play.click();}}}
 });
 readURL();update(false);anchor();document.body.dataset.ready='true';
})();
