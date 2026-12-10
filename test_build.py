#!/usr/bin/env python3
"""Offline stdlib checks for data, generator, documentation and static output."""
import copy,hashlib,json,pathlib,re,shutil,subprocess,tempfile,unittest
from unittest.mock import patch
import font_assets
import build
import codecs,ime_export
from catalog import prepare,compose,lock,boundary
ROOT=build.ROOT
class BuildTests(unittest.TestCase):
 def test_data(self):
  ui,tags,fs=build.load();self.assertEqual(len(fs[0]['entry']),8)
  base='( •̀ᴗ•́ )و'
  expected=[base,base+'彡✧',base+'≡✦',base+' \u0311\u0311✧',base+' ˎˊ˗','˗ˏˋ '+base+' ˎˊ˗',base+' \u0311\u0311 ｸﾞｯ',base+' ﾖｼｯ']
  self.assertEqual([e['glyph'] for e in fs[0]['entry']],expected)
  self.assertTrue(all(build.key(e['glyph']) in e['search'] for f in fs for e in f['entry']))
 def test_search_queries(self):
  entries=[e for f in build.load()[2] for e in f['entry']]
  for case in json.loads((ROOT/'tests/search-queries.json').read_text()):
   with self.subTest(query=case['q']):
    matches={e['id'] for e in entries if build.key(case['q'].strip()) in e['search']}
    self.assertTrue(set(case['expected'])<=matches)
    self.assertFalse(set(case.get('excluded',[]))&matches)
    if case.get('empty'):self.assertFalse(matches)
 def test_search_example_reading_and_unverified_claim(self):
  examples=build.load_examples();row=examples[0]['row'][0]
  row['reading']={'en':'unique example lookup','ja':'独自の読み'}
  with patch.object(build,'load_examples',return_value=examples):
   entries={e['id']:e for f in build.load()[2] for e in f['entry']}
   self.assertIn('unique example lookup',entries[row['entry']]['search'])
  original=build.read
  def changed(path):
   data=original(path)
   if path.name=='caret-smile.toml':
    claim=data['entry'][0]['sense'][1]['claim'][0]
    claim['status']='unverified';claim['text']['en']='unpublished lookup sentinel'
   return data
  with patch.object(build,'read',side_effect=changed):
   self.assertTrue(all('unpublished lookup sentinel' not in e['search'] for f in build.load()[2] for e in f['entry']))
 def test_lookup_validation(self):
  original=build.read
  for field,value in [('yomi','word'),('mimetic',['']),('gloss',{'en':'excited'})]:
   def changed(path):
    data=original(path)
    if path.name=='gattsu-pose.toml':data['entry'][0][field]=value
    return data
   with patch.object(build,'read',side_effect=changed):
    with self.assertRaises(AssertionError):build.load()
 def test_reject_invalid(self):
  _,_,fs=build.load();effects=build.read(ROOT/'data/effects.toml');ps=build.read(ROOT/'data/performances.toml')
  for mutation in ('lock','compose','part','performance','boundary','timing'):
   families=copy.deepcopy(fs);perfs=copy.deepcopy(ps)
   if mutation=='lock':families[0]['entry'][0]['codepoints']='0000'
   if mutation=='compose':families[0]['entry'][0]['compose']=['missing']
   if mutation=='part':perfs['pump-spark']['steps'][0]['part']='leg'
   if mutation=='performance':families[0]['entry'][0]['performance']='missing'
   if mutation=='boundary':families[0]['face']='( •';families[0]['arm']='̀ᴗ•́ )و'
   if mutation=='timing':perfs['pump-spark']['steps'][1]['begin']='face+0.1s'
   with self.assertRaises(AssertionError,msg=mutation):prepare(families,effects,perfs,build.paired)
  for pair in ({'en':'x'},{'en':'x','ja':''}):
   with self.assertRaises(AssertionError):build.paired(pair)
 def test_boundaries(self):
  for left,right in [(' ','\u0311'),('a','\u0301'),('👍','🏻'),('🇯','🇵'),('ᄀ','ᅡ')]:self.assertFalse(boundary(left,right))
  self.assertTrue(boundary('و',' \u0311\u0311✧'))
 def test_source_rejections(self):
  original=build.read
  for mutation in ('direction','codepoints','pair','base-count'):
   def changed(path):
    value=original(path)
    if path.name=='gattsu-pose.toml':
     e=value['entry'][0]
     if mutation=='direction':e['glyph']+='\u200e';e['codepoints']=lock(e['glyph'])
     if mutation=='codepoints':e['codepoints']='0000'
     if mutation=='pair':del e['name']['ja']
     if mutation=='base-count':e['glyph']+=value['base'];e['codepoints']=lock(e['glyph'])
    return value
   with patch.object(build,'read',side_effect=changed):
    with self.assertRaises(AssertionError,msg=mutation):build.load()
 def test_skills(self):
  skills=list((ROOT/'.agents/skills').glob('*/SKILL.md'));self.assertEqual(len(skills),15)
  for path in skills:
   text=path.read_text();m=re.match(r'---\nname: ([a-z-]+)\ndescription: (.+)\n---\n',text)
   self.assertIsNotNone(m,path);self.assertEqual(m[1],path.parent.name);self.assertIn('Use when',m[2]);self.assertIn('Not when',m[2])
   for file in re.findall(r'`([^`]+)`',text):
    if ' ' not in file and ('/' in file or file.endswith(('.py','.toml','.md','.js','.css','.cjs','.yml'))):self.assertTrue((ROOT/file).exists(),f'{path}: {file}')
  self.assertEqual((ROOT/'CLAUDE.md').read_text(),'@AGENTS.md\n')
  self.assertEqual((ROOT/'.claude/skills').resolve(),(ROOT/'.agents/skills').resolve())
 def test_candidates(self):
  result=subprocess.check_output(['python3','.agents/skills/kaojiten-compose-variants/scripts/compose.py','gattsu-pose','--effects','trail','sparkle'],cwd=ROOT,text=True)
  candidates=[json.loads(line) for line in result.splitlines()]
  self.assertTrue(any(c['glyph']=='( •̀ᴗ•́ )و彡✧' for c in candidates))
  self.assertEqual({c['intensity'] for c in candidates},set(range(4)))
 def test_selected_composition(self):
  with tempfile.TemporaryDirectory() as directory:
   root=pathlib.Path(directory)
   for name in ('data','.agents'):shutil.copytree(ROOT/name,root/name)
   for name in ('build.py','catalog.py','font_assets.py','reference.py','feelings.py'):shutil.copyfile(ROOT/name,root/name)
   command=['python3',str(root/'.agents/skills/kaojiten-compose-variants/scripts/compose.py'),'gattsu-pose','--choose','sparkle','--id','chosen-test','--name','Test sparkle','試作のきらめき','--usage','A test.','試作。','--note','Original arrangement.','独自の組み合わせ。','--gesture','fist-pump','--effect','sparkle','--intensity','2']
   subprocess.run(command,check=True,capture_output=True)
   data=build.read(root/'data/families/gattsu-pose.toml');entry=data['entry'][-1]
   self.assertEqual(entry['compose'],['sparkle']);self.assertEqual(entry['glyph'],data['base']+'✧');self.assertEqual(entry['codepoints'],lock(entry['glyph']))
   self.assertNotEqual(subprocess.run(command,capture_output=True).returncode,0)
 def test_output(self):
  build.build(dev=True)
  def snapshot():return {str(p.relative_to(build.OUT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in build.OUT.rglob('*') if p.is_file()}
  first=snapshot();build.build(dev=True);self.assertEqual(first,snapshot())
  self.assertFalse((build.OUT/'CNAME').exists());self.assertFalse((build.OUT/'.gitlab-ci.yml').exists())
  source=json.loads((build.OUT/'source.json').read_text());self.assertEqual(source,{'repo':'ruinoto/kaojiten','commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()})
  ui,tags,fs=build.load()
  for lang in build.LANGS:
   page=(build.OUT/lang/'index.html').read_text()
   for f in fs:
    for e in f['entry']:
     self.assertIn(build.esc(e['glyph']),page)
     self.assertIn('id="'+e['id']+'"',page)
     self.assertIn('lang="ja" dir="ltr"',page)
   self.assertIn('hreflang="ja"',page);self.assertIn('hreflang="en"',page)
   ids=re.findall(r' id="([^"]+)"',page);self.assertEqual(len(ids),len(set(ids)))
   self.assertEqual(len(list((build.OUT/lang).rglob('*.html'))),1)
   for path in (build.OUT/lang).rglob('*.html'):
    text=path.read_text()
    self.assertFalse(any(ord(c) in build.DIRECTION for c in text))
    for url in re.findall(r'(?:src|href)="(/assets/[^" ]+)"',text):
     self.assertRegex(url,r'\.[a-f0-9]{16}\.')
     asset=build.OUT/url.lstrip('/');self.assertTrue(asset.exists())
     self.assertIn(hashlib.sha256(asset.read_bytes()).hexdigest()[:16],url)
  css=next((build.OUT/'assets').glob('*.css')).read_text()
  for url in re.findall(r"url\('([^']+)'\)",css):self.assertRegex(url,r'\.[a-f0-9]{16}\.woff2$');self.assertTrue((build.OUT/url.lstrip('/')).exists())
 def test_deployment_base(self):
  for value in ('', 'kaojiten/', '/kaojiten', '//', '/a//b/', '/../', '/a/../', '/./', '/a?b/', '/a#b/', '/a%2fb/', '/a\\b/', '/a b/', 'https://example.org/', '/顔/'):
   with self.subTest(value=value),self.assertRaises(build.argparse.ArgumentTypeError):build.deployment_base(value)
  with tempfile.TemporaryDirectory() as directory,patch.object(build,'OUT',pathlib.Path(directory)/'site'):
   for base in ('/', '/kaojiten/', '/preview/v2/'):
    build.build(dev=True,base=base)
    first={str(p.relative_to(build.OUT)):p.read_bytes() for p in build.OUT.rglob('*') if p.is_file()}
    build.build(dev=True,base=base)
    self.assertEqual(first,{str(p.relative_to(build.OUT)):p.read_bytes() for p in build.OUT.rglob('*') if p.is_file()})
    for name in ('index.html','en/index.html','ja/index.html'):
     page=(build.OUT/name).read_text()
     for url in re.findall(r'(?:href|src|data-catalog)="(/[^"]+)"',page):
      self.assertTrue(url.startswith(base),url)
      target=build.OUT/url[len(base):].split('#',1)[0]
      self.assertTrue(target.exists(),url)
    for lang in build.LANGS:
     page=(build.OUT/lang/'index.html').read_text()
     self.assertIn('href="'+base+'source.json"',page)
     self.assertIn('href="#sounanda"',page)
    css=next((build.OUT/'assets').glob('*.css')).read_text()
    for url in re.findall(r"url\('([^']+)'\)",css):
     self.assertTrue(url.startswith(base+'assets/'));self.assertTrue((build.OUT/url[len(base):]).exists())
    for line in (build.OUT/'_redirects').read_text().splitlines():
     source,target,status=line.split();self.assertTrue(source.startswith(base));self.assertTrue(target.startswith(base));self.assertEqual(status,'301')
 def test_font_subsets(self):
  build.build(dev=True)
  required=font_assets.page_characters(build.OUT)|font_assets.source_characters()
  total=font_assets.verify(build.OUT/'assets',required)
  self.assertLessEqual(total,400_000)
  css=next((build.OUT/'assets').glob('*.css')).read_text()
  faces=re.findall(r'@font-face\{([^}]+)\}',css)
  manifest=json.loads((ROOT/'assets/fonts/manifest.json').read_text())
  self.assertEqual(len(faces),len(manifest))
  for face in faces:
   self.assertIn("format('woff2')",face)
   name=next(name for name in manifest if '/'+name+'.' in face)
   self.assertIn('unicode-range:'+manifest[name]['unicode_range'],face)
  with self.assertRaisesRegex(AssertionError,'Missing subset coverage'):
   font_assets.verify(build.OUT/'assets',required|{0x10FFFF})
  with patch.object(font_assets,'BUDGET',total-1):
   with self.assertRaisesRegex(AssertionError,'exceeds'):font_assets.verify(build.OUT/'assets',required)
  with tempfile.TemporaryDirectory() as directory:
   target=pathlib.Path(directory)/'new.html';target.write_text('<p>未収録𠀀</p><span aria-label="𠮷">&#x2727;</span>')
   self.assertTrue({0x20000,0x20bb7,0x2727}<=font_assets.page_characters(pathlib.Path(directory)))
 def test_dirty_refusal(self):
  probe=ROOT/'dirty-test-probe';probe.write_text('test')
  try:
   result=subprocess.run(['python3','build.py'],cwd=ROOT,capture_output=True,text=True)
   self.assertNotEqual(result.returncode,0);self.assertIn('dirty',result.stderr)
  finally:probe.unlink()
class ImeExportTests(unittest.TestCase):
    def test_exact_pairs_encodings_order_and_coverage(self):
        glyph = '( •̀ᴗ•́ )و ̑̑✧'
        entries = [
            {'id': 'z', 'glyph': glyph, 'yomi': ['ぐっ', 'gattsu pose', 'ぐっ']},
            {'id': 'a', 'glyph': '(´・ω・｀)'},
            {'id': 'duplicate', 'glyph': glyph, 'yomi': ['ぐっ']},
        ]
        files = ime_export.export(entries)
        self.assertEqual(files, ime_export.export(list(reversed(entries))))
        google = files['google.txt'].decode('utf-8')
        self.assertEqual(google, f'gattsu pose\t{glyph}\t顔文字\r\nぐっ\t{glyph}\t顔文字\r\n')
        self.assertTrue(files['ms-ime.txt'].startswith(codecs.BOM_UTF16_LE))
        self.assertEqual(files['ms-ime.txt'].decode('utf-16'),
                         '!Microsoft IME Dictionary Tool\r\n' + google)
        self.assertEqual(json.loads(files['coverage.json']), {
            'entries': 3, 'pairs': 2, 'entries_without_yomi': ['a'],
            'native_import_verified': False})

    def test_reject_record_injection_and_invisible_controls(self):
        for bad in ('', ' ', 'bad\tfield', 'bad\nrow', 'bad\rrow', 'bad\u2066', 'bad\x00'):
            for key in ('glyph', 'yomi'):
                with self.subTest(bad=bad, key=key):
                    entry = {'id': 'entry', 'glyph': '(^_^)', 'yomi': ['えがお']}
                    entry[key] = [bad] if key == 'yomi' else bad
                    with self.assertRaises(ValueError):
                        ime_export.export([entry])
        with self.assertRaises(ValueError):
            ime_export.export([{'id': 'entry', 'glyph': '(^_^)', 'yomi': 'えがお'}])
        for reading in ('#comment', '!comment'):
            with self.assertRaises(ValueError):
                ime_export.export([{'id': 'entry', 'glyph': '(^_^)', 'yomi': [reading]}])

    def test_empty_catalogue(self):
        files = ime_export.export([])
        self.assertEqual(files['google.txt'], b'')
        self.assertEqual(json.loads(files['coverage.json'])['pairs'], 0)

    def test_build_emits_all_declared_pairs(self):
        entries = [entry for family in build.load()[2] for entry in family['entry']]
        expected = {(reading, entry['glyph'], '顔文字')
                    for entry in entries for reading in entry.get('yomi', [])}
        with tempfile.TemporaryDirectory() as directory:
            output = pathlib.Path(directory) / 'site'
            with patch.object(build, 'OUT', output):
                build.build(dev=True, base='/kaojiten/')
            google = (output / 'ime/google.txt').read_bytes().decode('utf-8')
            self.assertEqual({tuple(line.split('\t')) for line in google.splitlines()}, expected)
            self.assertEqual((output / 'ime/ms-ime.txt').read_bytes().decode('utf-16').split('\r\n', 1)[1], google)
            report = json.loads((output / 'ime/coverage.json').read_bytes())
            self.assertEqual(report['entries_without_yomi'],
                             sorted(entry['id'] for entry in entries if not entry.get('yomi')))
            self.assertEqual(report['pairs'], len(expected))

if __name__=='__main__':
 suite=unittest.defaultTestLoader.loadTestsFromTestCase(BuildTests)
 suite.addTests(unittest.defaultTestLoader.loadTestsFromTestCase(ImeExportTests))
 suite.addTests(unittest.defaultTestLoader.discover('tests',pattern='test_*.py'))
 raise SystemExit(not unittest.TextTestRunner().run(suite).wasSuccessful())
