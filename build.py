#!/usr/bin/env python3
"""Deterministic, offline, standard-library static publisher. Python 3.11+."""
import argparse, hashlib, html, json, pathlib, re, shutil, subprocess, tomllib, unicodedata
from catalog import prepare
from font_assets import verify as verify_fonts, page_characters, source_characters
ROOT=pathlib.Path(__file__).resolve().parent
OUT=ROOT/'_site'
LANGS=('en','ja')
DIRECTION={0x200e,0x200f,*range(0x202a,0x202f),*range(0x2066,0x206a)}
def esc(value): return html.escape(str(value),quote=True).replace('&#x27;',"'")
def read(path): return tomllib.loads(path.read_text())
def paired(value):
 assert isinstance(value,dict) and set(value)==set(LANGS), f'Expected bilingual pair: {value}'
 assert all(isinstance(s,str) and s.strip() for s in value.values()), f'Empty translation: {value}'
def key(s):return unicodedata.normalize('NFKC',s).casefold()
def load():
 ui=read(ROOT/'data/ui.toml'); tags=read(ROOT/'data/tags.toml')
 for v in ui.values(): paired(v)
 for group in tags.values():
  for v in group.values(): paired(v)
 families=[]; ids=set()
 for path in sorted((ROOT/'data/families').glob('*.toml')):
  f=read(path); assert f['id']==path.stem
  assert set(f)=={'id','name','note','short','base','face','arm','entry'}
  assert f['entry']
  for field in ('name','note','short'): paired(f[field])
  assert f['base']
  for e in f['entry']:
   assert set(e)<= {'id','glyph','codepoints','gesture','effect','intensity','name','usage','provenance','compose','performance'}
   assert re.fullmatch('[a-z0-9-]+',e['id']) and e['id'] not in ids
   ids.add(e['id'])
   for field in ('name','usage'): paired(e[field])
   paired(e['provenance']['note'])
   p=e['provenance']; assert set(p)<= {'kind','source','note'}
   assert p['kind'] in ('original','adaptation','sourced')
   assert p['kind']=='original' or p.get('source','').strip()
   g=e['glyph']; assert g.count(f['base'])==1
   assert not any(ord(c) in DIRECTION or unicodedata.category(c) in ('Cc','Cf') for c in g)
   assert ' '.join(f'{ord(c):04X}' for c in g)==e['codepoints'], e['id']
   assert e['gesture'] in tags['gesture'] and e['effect'] in tags['effect']
   assert 'intensity' not in e or type(e['intensity']) is int and 0<=e['intensity']<=3
   e['prefix'],e['suffix']=g.split(f['base']);e['base']=f['base'];e['family']=f['id']
   terms=[g,*e['name'].values(),*e['usage'].values(),e['gesture'],e['effect']]
   for group in ('gesture','effect'): terms.extend(tags[group][e[group]].values())
   if 'intensity' in e:terms.extend(tags['intensity'][str(e['intensity'])].values())
   e['search']=key(' '.join(terms))
  families.append(f)
 assert families
 effects=read(ROOT/'data/effects.toml'); performances=read(ROOT/'data/performances.toml')
 prepare(families,effects,performances,paired)
 for effect in effects.values():
  assert not any(ord(c) in DIRECTION or unicodedata.category(c) in ('Cc','Cf') for c in effect['glyph'])
 return ui,tags,families

def build(dev=False):
 status=subprocess.check_output(['git','status','--porcelain','--untracked-files=all'],cwd=ROOT,text=True)
 if status and not dev: raise SystemExit('Refusing dirty working tree. Commit changes or use --dev.')
 commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
 ui,tags,families=load(); entries=[e for f in families for e in f['entry']]
 if OUT.exists():shutil.rmtree(OUT)
 (OUT/'assets').mkdir(parents=True)
 def asset(name,data):
  p=pathlib.Path(name); filename=p.stem+'.'+hashlib.sha256(data).hexdigest()[:16]+p.suffix
  (OUT/'assets'/filename).write_bytes(data);return '/assets/'+filename
 fonts={p.stem:asset(p.name,p.read_bytes()) for p in sorted((ROOT/'assets/fonts').glob('*.woff2'))}
 for p in sorted((ROOT/'assets/fonts').glob('*.txt')): shutil.copyfile(p,OUT/'assets'/p.name)
 css=(ROOT/'assets/style.css').read_text()
 manifest=json.loads((ROOT/'assets/fonts/manifest.json').read_text())
 font_config=read(ROOT/'data/fonts.toml')
 assert set(fonts)==set(manifest)==set(font_config)
 faces=[]
 for name,url in sorted(fonts.items()):
  config=font_config[name]
  faces.append(f"@font-face{{font-family:{config['family']};src:url('{url}') format('woff2');font-weight:{config['weight']};font-display:swap;unicode-range:{manifest[name]['unicode_range']}}}")
 css='\n'.join(faces)+'\n'+css
 cssurl=asset('style.css',css.encode()); jsurl=asset('app.js',(ROOT/'assets/app.js').read_bytes()); rootjs=asset('root.js',(ROOT/'assets/root.js').read_bytes())
 # Include full Unicode case folding differences so browser search matches Python's key.
 fold={chr(i):chr(i).casefold() for i in range(0x110000) if chr(i).casefold()!=chr(i).lower()}
 payload={'entries':entries,'ui':ui,'fold':fold,'intensity':tags['intensity']}
 dataurl=asset('catalog.json',(json.dumps(payload,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode())
 def write(path,body):
  target=OUT/path;target.parent.mkdir(parents=True,exist_ok=True);target.write_text(body,encoding='utf-8')
 def page(lang,path,title,body):
  other='ja' if lang=='en' else 'en';t=lambda k:esc(ui[k][lang])
  links=''.join(f'<link rel="alternate" hreflang="{l}" href="/{l}/{path}">' for l in LANGS)
  return f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)} · {t('title')}</title>{links}<link rel="stylesheet" href="{cssurl}"><script src="{jsurl}" defer></script></head><body data-catalog="{dataurl}"><header><a class="brand" href="/{lang}/"><span lang="ja">{t("brand")}</span><span>{t("wordmark")}</span></a><a class="language" data-language="{other}" href="/{other}/{path}" lang="{other}">{t('switch_'+other)}</a></header><main>{body}</main><footer><span>{t('footer')}</span><a href="/source.json">ruinoto/kaojiten · {commit[:7]}</a></footer></body></html>'''
 performances=read(ROOT/'data/performances.toml')
 def overlay(e,lang):
  if 'performance' not in e:return ''
  recipe=performances[e['performance']]; animations={}
  for step in recipe['steps']:
   ident=e['id']+'-'+step['part']; begin='indefinite'
   if 'begin' in step:
    part,offset=step['begin'].split('+');begin=e['id']+'-'+part+'.begin+'+offset
   attrs=f'id="{ident}" begin="{begin}" dur="{step["dur"]}" values="{step["values"]}" fill="remove"'
   if 'key_times' in step:attrs+=f' keyTimes="{step["key_times"]}"'
   animations[step['part']]=f'<animateTransform attributeName="transform" type="translate" {attrs}/>' if step['animate']=='translate' else f'<animate attributeName="opacity" {attrs}/>'
  text=''.join(f'<text data-part="{part}" xml:space="preserve" dominant-baseline="text-before-edge">{esc(value)}{animations.get(part, "")}</text>' for part,value in e['parts'].items())
  return f'<svg class="performance" aria-hidden="true" lang="ja">{text}</svg><button class="play" data-play="{e["id"]}" aria-label="{esc(recipe["name"][lang])}" hidden>{esc(ui["play"][lang])} ▷</button>'
 def row(e,lang):
  t=lambda k:esc(ui[k][lang]);g=esc(e['glyph'])
  return f'''<article class="entry" data-id="{e['id']}"><button class="copy-row" data-copy="{e['id']}" aria-label="{esc(e['name'][lang])}" title="{t('copy')}"><span class="specimen" lang="ja" dir="ltr" aria-hidden="true"><span class="prefix" data-part="prefix">{esc(e['prefix'])}</span><bdi class="base" dir="ltr"><span data-part="face">{esc(e['parts']['face'])}</span><span data-part="arm">{esc(e['parts']['arm'])}</span></bdi><span class="suffix" data-part="suffix">{esc(e['suffix'])}</span></span><span class="annotation"><span>{esc(e['name'][lang])}</span><span class="status" aria-live="polite">{t('copy')} ↗</span></span></button>{overlay(e,lang)}<a class="detail-link" href="/{lang}/entry/{e['id']}/">{t('details')} <span aria-hidden="true">→</span></a><template class="exact">{g}</template></article>'''
 def filters(lang):
  t=lambda k:esc(ui[k][lang])
  result=f'<form class="filters" role="search"><label class="search">{t("search")}<input name="q" type="search" autocomplete="off"></label>'
  for group in ('gesture','effect'):
   options=''.join(f'<option value="{k}">{esc(v[lang])}</option>' for k,v in tags[group].items())
   result+=f'<label>{t(group)}<select name="{group}"><option value="">{t("all")}</option>{options}</select></label>'
  result+=f'<label class="intensity">{t("intensity")} <output id="intensity-label">{t("all")}</output><input type="range" name="intensity" min="-1" max="3" value="-1" step="1" aria-valuetext="{t("all")}"></label><button type="reset">{t("reset")}</button></form><p class="empty" hidden>{t("empty")}</p><noscript><p>{t("noscript")}</p></noscript>'
  return result
 for lang in LANGS:
  t=lambda k:esc(ui[k][lang])
  nav='<nav class="family-nav" aria-label="'+t('families')+'">'+''.join(f'<a href="/{lang}/family/{f["id"]}/">{esc(f["short"][lang])} <span>0{i+1}</span></a>' for i,f in enumerate(families))+'</nav>'
  sections=''.join(f'<section class="family-section"><div class="section-heading"><h2><a href="/{lang}/family/{f["id"]}/">{esc(f["short"][lang])}</a></h2><span>0{i+1} / {len(f["entry"]):02}</span></div>'+''.join(row(e,lang) for e in f['entry'])+'</section>' for i,f in enumerate(families))
  write(f'{lang}/index.html',page(lang,'',ui['subtitle'][lang],f'<div class="intro"><p class="eyebrow">{t("subtitle")}</p><h1>{t("intro")}</h1><p>{t("instruction")}</p></div>'+nav+filters(lang)+sections))
  for f in families:
   path=f'family/{f["id"]}/'
   body=f'<div class="intro"><p class="eyebrow">{t("families")} / {esc(f["id"])}</p><h1>{esc(f["name"][lang])}</h1><p>{esc(f["note"][lang])}</p><p>{t("instruction")}</p></div>'+filters(lang)+'<section class="family-section">'+''.join(row(e,lang) for e in f['entry'])+'</section>'
   write(f'{lang}/{path}index.html',page(lang,path,f['name'][lang],body))
  for e in entries:
   path=f'entry/{e["id"]}/';p=e['provenance'];other='ja' if lang=='en' else 'en'
   anatomy=''
   for c in e['glyph']:
    flag='combining' if unicodedata.category(c).startswith('M') else 'waw' if c=='و' else None
    anatomy+=f'<tr><td>U+{ord(c):04X}</td><td>{esc(unicodedata.name(c,"UNNAMED"))}</td><td>{unicodedata.category(c)}</td><td>{t(flag) if flag else "—"}</td></tr>'
   source=t('unknown_source') if p.get('source')=='in widespread use; origin unknown' else esc(p.get('source',''))
   body=f'<a class="back" href="/{lang}/family/{e["family"]}/">← {t("back")}</a><h1>{esc(e["name"][lang])}</h1><p lang="{other}">{esc(e["name"][other])}</p>'+row(e,lang)+f'<div class="usage"><p>{esc(e["usage"][lang])}</p><p lang="{other}">{esc(e["usage"][other])}</p></div><h2>{t("provenance")} / {t(p["kind"])}</h2><p>{esc(p["note"][lang])}</p><p lang="{other}">{esc(p["note"][other])}</p><p>{source}</p><h2>{t("details")}</h2><table><thead><tr>'+''.join(f'<th scope="col">{t(k)}</th>' for k in ('codepoint','unicode','category','flag'))+f'</tr></thead><tbody>{anatomy}</tbody></table>'
   write(f'{lang}/{path}index.html',page(lang,path,e['name'][lang],body))
 write('index.html',f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(ui["title"]["en"])} / {esc(ui["title"]["ja"])}</title><script src="{rootjs}" defer></script></head><body><a href="/en/" lang="en">{esc(ui["switch_en"]["en"])}</a> / <a href="/ja/" lang="ja">{esc(ui["switch_ja"]["ja"])}</a><noscript><p><a href="/en/">{esc(ui["switch_en"]["en"])}</a> / <a href="/ja/">{esc(ui["switch_ja"]["ja"])}</a></p></noscript></body></html>')
 write('source.json',json.dumps({'repo':'ruinoto/kaojiten','commit':commit},sort_keys=True)+'\n')
 assert {str(p.relative_to(OUT/'en')) for p in (OUT/'en').rglob('*.html')}=={str(p.relative_to(OUT/'ja')) for p in (OUT/'ja').rglob('*.html')}
 verify_fonts(OUT/'assets',page_characters(OUT)|source_characters())
 print(f'Built {len(entries)} entries in two languages at {commit}')
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--dev',action='store_true');build(parser.parse_args().dev)
