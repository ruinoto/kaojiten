#!/usr/bin/env python3
"""Deterministic, offline, standard-library static publisher. Python 3.11+."""
import argparse, hashlib, html, json, pathlib, re, shutil, subprocess, tomllib, unicodedata
from catalog import prepare
import reference
import feelings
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
def key(s):
 return ''.join(chr(ord(c)-0x60) if 'ァ'<=c<='ヶ' else c for c in unicodedata.normalize('NFKC',s).casefold())
def expand_depictions(families,vocabulary):
 """Add editorial depiction terms to search only; assignments are optional."""
 entries={e['id']:e for f in families for e in f['entry']};ids=set()
 for depiction in vocabulary['depiction']:
  ident=depiction['id']
  assert re.fullmatch('[a-z0-9-]+',ident) and ident not in ids, f'Duplicate or invalid depiction: {ident}'
  ids.add(ident)
  assert depiction['standing']=='editorial', 'Depictions are editorial retrieval aids'
  pairs=[depiction['terms'],*depiction.get('aliases',[])]
  for pair in pairs:paired(pair)
  targets=depiction['entries']
  assert isinstance(targets,list) and targets and len(set(targets))==len(targets), f'Invalid depiction assignments: {ident}'
  assert set(targets)<=entries.keys(), f'Unknown depiction entries: {ident}'
  terms=key(' '.join(term for pair in pairs for term in pair.values()))
  for target in targets:entries[target]['search']+=' '+terms

def load():
 ui=read(ROOT/'data/ui.toml'); tags=read(ROOT/'data/tags.toml')
 for v in ui.values(): paired(v)
 for group in tags.values():
  for v in group.values(): paired(v)
 families=[]; ids=set()
 for path in sorted((ROOT/'data/families').glob('*.toml'),key=lambda p:({'gattsu-pose':0,'small-pause':1}.get(p.stem,2),p.stem)):
  f=read(path); assert f['id']==path.stem
  assert set(f)<={'id','name','note','short','base','face','arm','entry'}
  assert f['entry']
  for field in ('name','note','short'): paired(f[field])
  assert f['base']
  for e in f['entry']:
   assert set(e)<= {'id','glyph','codepoints','gesture','effect','intensity','name','usage','provenance','compose','performance','sense','yomi','mimetic','gloss'}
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
   for field in ('yomi','mimetic'):
    if field in e:
     values=e[field]
     assert isinstance(values,list) and values and all(isinstance(v,str) and v.strip() for v in values)
     terms.extend(values)
   if 'gloss' in e:paired(e['gloss']);terms.extend(e['gloss'].values())
   for sense in e.get('sense',[]):terms.extend(reference.sense_terms(sense))
   e['search']=key(' '.join(terms))
  families.append(f)
 assert families
 effects=read(ROOT/'data/effects.toml'); performances=read(ROOT/'data/performances.toml')
 prepare(families,effects,performances,paired)
 entries={e['id']:e for f in families for e in f['entry']};examples=load_examples()
 reference.validate(list(entries.values()),examples,paired)
 for example in examples:
  for row in example['row']:entries[row['entry']]['search']+=' '+key(' '.join(row['reading'].values()))
 for effect in effects.values():
  assert not any(ord(c) in DIRECTION or unicodedata.category(c) in ('Cc','Cf') for c in effect['glyph'])
 feelings.expand(families,feelings.load(),paired,key)
 expand_depictions(families,read(ROOT/'data/depicts.toml'))
 return ui,tags,families

def load_examples():
 return [read(p) for p in sorted((ROOT/'data/examples').glob('*.toml'))]

def deployment_base(value):
 if not re.fullmatch(r'/(?:[A-Za-z0-9_-]+/)*',value):
  raise argparse.ArgumentTypeError('Base must be / or an absolute directory path such as /kaojiten/ (letters, digits, _ and - only).')
 return value

def build(dev=False,base='/'):
 base=deployment_base(base)
 status=subprocess.check_output(['git','status','--porcelain','--untracked-files=all'],cwd=ROOT,text=True)
 if status and not dev: raise SystemExit('Refusing dirty working tree. Commit changes or use --dev.')
 commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
 ui,tags,families=load(); entries=[e for f in families for e in f['entry']]
 if OUT.exists():shutil.rmtree(OUT)
 (OUT/'assets').mkdir(parents=True)
 def asset(name,data):
  p=pathlib.Path(name); filename=p.stem+'.'+hashlib.sha256(data).hexdigest()[:16]+p.suffix
  (OUT/'assets'/filename).write_bytes(data);return base+'assets/'+filename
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
 # Casefold data and public entries are generated once for both locales.
 fold={chr(i):chr(i).casefold() for i in range(0x110000) if chr(i).casefold()!=chr(i).lower()}
 entries=reference.published(entries)
 import ime_export
 (OUT/'ime').mkdir()
 for name,data in ime_export.export(entries).items():(OUT/'ime'/name).write_bytes(data)
 byid={e['id']:e for e in entries}
 for f in families:f['entry']=[byid[e['id']] for e in f['entry']]
 examples=load_examples()
 payload={'entries':entries,'ui':ui,'fold':fold,'intensity':tags['intensity'],'feelings':feelings.load()}
 dataurl=asset('catalog.json',(json.dumps(payload,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode())
 def write(path,body):
  target=OUT/path;target.parent.mkdir(parents=True,exist_ok=True);target.write_text(body,encoding='utf-8')
 import views
 redirects=[]
 for lang in LANGS:
  other='ja' if lang=='en' else 'en'
  body=views.render(lang,ui,tags,families,examples,read(ROOT/'data/performances.toml'))
  body=re.sub(r'href="/(?!/)',lambda _: 'href="'+base,body)
  alternates=''.join(f'<link rel="alternate" hreflang="{l}" href="{base}{l}/">' for l in LANGS)
  page=f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(ui['title'][lang])}</title>{alternates}<link rel="stylesheet" href="{cssurl}"><script src="{jsurl}" defer></script></head><body data-catalog="{dataurl}"><header><h1>{esc(ui['brand'][lang])} <span>{esc(ui['wordmark'][lang])}</span></h1><a href="#{examples[0]['id']}">{esc(ui['examples'][lang])}</a><a data-language="{other}" href="{base}{other}/" lang="{other}">{esc(ui['switch_'+other][lang])}</a></header><main>{body}</main><footer><a href="{base}source.json">ruinoto/kaojiten · {commit[:7]}</a></footer></body></html>'''
  write(f'{lang}/index.html',page)
  for f in families:
   anchor=f['id'] if f['id'] not in byid else 'family-'+f['id']
   for ending in ('','/','/index.html'):redirects.append(f'{base}{lang}/family/{f["id"]}{ending} {base}{lang}/#{anchor} 301')
  for e in entries:
   for ending in ('','/','/index.html'):redirects.append(f'{base}{lang}/entry/{e["id"]}{ending} {base}{lang}/#{e["id"]} 301')
   for sense in e.get('sense',[]):redirects.append(f'{base}{lang}/entry/{e["id"]}/sense/{sense["id"]}/ {base}{lang}/#{e["id"]}--{sense["id"]} 301')
 write('_redirects','\n'.join(sorted(redirects))+'\n')
 write('index.html',f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(ui['title']['en'])} / {esc(ui['title']['ja'])}</title><script src="{rootjs}" defer></script></head><body><a lang="en" href="{base}en/">{esc(ui['switch_en']['en'])}</a> / <a lang="ja" href="{base}ja/">{esc(ui['switch_ja']['ja'])}</a><noscript><a lang="en" href="{base}en/">{esc(ui['switch_en']['en'])}</a> / <a lang="ja" href="{base}ja/">{esc(ui['switch_ja']['ja'])}</a></noscript></body></html>''')
 write('source.json',json.dumps({'repo':'ruinoto/kaojiten','commit':commit},sort_keys=True)+'\n')
 assert {str(p.relative_to(OUT/'en')) for p in (OUT/'en').rglob('*.html')}=={str(p.relative_to(OUT/'ja')) for p in (OUT/'ja').rglob('*.html')}
 verify_fonts(OUT/'assets',page_characters(OUT)|source_characters())
 print(f'Built {len(entries)} entries in two languages at {commit}')
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--dev',action='store_true');parser.add_argument('--base',type=deployment_base,default='/',help='Deployment directory, for example /kaojiten/ (default: /)');args=parser.parse_args();build(args.dev,args.base)
