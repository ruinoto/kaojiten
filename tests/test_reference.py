import copy,unittest
import build,reference,copy_lint
from unittest.mock import patch
class ReferenceTests(unittest.TestCase):
 def test_copy(self):
  copy_lint.lint_data()
  for text,lang in [('One face. A change of emphasis.','en'),('Quiet faces. Small differences.','en'),('静かな顔。小さな違い。','ja'),('Enjoy a little win.','en')]:
   with self.assertRaises(AssertionError):copy_lint.check(text,lang)
  with self.assertRaises(AssertionError):copy_lint.check('A'*65,'en',True)
 def test_copy_rejects_malformed_nested_pairs(self):
  for pair in ({'en':'A label'}, {'ja':'見出し'}, {'en':'A label','ja':'見出し','fr':'Texte'}, {'en':'A label','ja':' '}, {'en':42,'ja':'見出し'}):
   with self.subTest(pair=pair),patch.object(copy_lint.tomllib,'loads',return_value={'nested':[{'label':pair}]}):
    with self.assertRaisesRegex(AssertionError,'translation|bilingual pair'):copy_lint.lint_data()
  with patch.object(copy_lint.tomllib,'loads',return_value={'id':'machine-only','nested':[{'label':{'en':'A label','ja':'見出し'}}]}):
   copy_lint.lint_data()
 def test_model(self):
  _,_,families=build.load();entries=[e for f in families for e in f['entry']];examples=build.load_examples()
  reference.validate(entries,examples,build.paired)
  for mutation in ('sense','spacing','demographic','when','evidence','evidence-url','attested'):
   es=copy.deepcopy(entries);xs=copy.deepcopy(examples)
   if mutation=='sense':xs[0]['row'][0]['sense']='missing'
   if mutation=='spacing':xs[0]['separator']=' '
   if mutation=='demographic':xs[0]['community']={'en':'Test','ja':'試験'}
   if mutation=='when':xs[0]['era']={'en':'Test','ja':'試験'}
   if mutation=='attested':xs[0]['kind']='attested'
   if mutation=='evidence-url':
    e=next(e for e in es if e['id']=='caret-smile');e['sense'][1]['claim'][0]['evidence'][0]['url']='https://noto.spin.systems/en/#sounanda'
   if mutation=='evidence':
    e=next(e for e in es if e['id']=='caret-smile');e['sense'][1]['claim'][0]['evidence'][0]['example']='sounanda'
   with self.assertRaises(AssertionError,msg=mutation):reference.validate(es,xs,build.paired)
  es=copy.deepcopy(entries);e=next(e for e in es if e['id']=='caret-smile');e['sense'][1]['claim'][0]['status']='unverified'
  self.assertFalse(next(e for e in reference.published(es) if e['id']=='caret-smile')['sense'][1]['claim'])
 def test_publication(self):
  ui,tags,families=build.load()
  entry=next(e for f in families for e in f['entry'] if e['id']=='caret-smile')
  claim=copy.deepcopy(entry['sense'][1]['claim'][0]);claim['id']='unverified-test';claim['status']='unverified';claim['text']={'en':'UNPUBLISHED_SENTINEL','ja':'UNPUBLISHED_SENTINEL'}
  entry['sense'][1]['claim'].append(claim)
  with patch.object(build,'load',return_value=(ui,tags,families)):build.build(dev=True)
  for path in build.OUT.rglob('*'):
   if path.suffix in ('.html','.json'):self.assertNotIn('UNPUBLISHED_SENTINEL',path.read_text())
  self.assertIn('simeji-2025',(build.OUT/'en/index.html').read_text())
  redirects=(build.OUT/'_redirects').read_text()
  self.assertIn('/en/entry/gattsu-pose-sparkle/ /en/#gattsu-pose-sparkle 301',redirects)
  self.assertIn('/ja/family/gattsu-pose/ /ja/#gattsu-pose 301',redirects)
  for lang in ('en','ja'):
   page=(build.OUT/lang/'index.html').read_text()
   self.assertIn(f'href="/{lang}/#caret-smile--pointed"',page)
   self.assertIn('href="#sounanda"',page)
  disagree=copy.deepcopy(claim);disagree['id']='different-attribution';disagree['status']='verified';disagree['attribution']={'en':'Another source','ja':'別の資料'}
  entry['sense'][1]['claim'].append(disagree)
  public=next(e for e in reference.published([entry]) if e['id']=='caret-smile')
  self.assertEqual(len(public['sense'][1]['claim']),2)
 def test_exact_faces(self):
  _,_,families=build.load();entries={e['id']:e for f in families for e in f['entry']}
  for key,glyph in [('smile-eyes','(^^)'),('sweat-smile','(^_^;)'),('downcast','(´・ω・｀)'),('caret-smile','^_^'),('closed-eyes','( ˘ω˘ )')]:self.assertEqual(entries[key]['glyph'],glyph)
  ex=build.load_examples()[0]
  self.assertEqual(ex['sentence'],{'en':'そうなんだ','ja':'そうなんだ'});self.assertEqual(ex['separator'],'')
  self.assertEqual(ex['translation']['en'],'Oh, I see.')
if __name__=='__main__':unittest.main()
