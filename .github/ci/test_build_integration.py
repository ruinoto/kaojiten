"""Build variants and determinism run off the merge path."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from test_build import *
class BuildIntegrationTests(unittest.TestCase):
 def test_deployment_base(self):
  for value in ('', 'kaojiten/', '/kaojiten', '//', '/a//b/', '/../', '/a/../', '/./', '/a?b/', '/a#b/', '/a%2fb/', '/a\\b/', '/a b/', 'https://example.org/', '/顔/'):
   with self.subTest(value=value),self.assertRaises(build.argparse.ArgumentTypeError):build.deployment_base(value)
  with tempfile.TemporaryDirectory() as directory,patch.object(build,'OUT',pathlib.Path(directory)/'site'):
   for base in ('/', '/kaojiten/', '/preview/v2/'):
    build.build(dev=True,base=base)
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
 def test_determinism(self):
  build.build(dev=True)
  def snapshot():return {str(p.relative_to(build.OUT)):p.read_bytes() for p in build.OUT.rglob('*') if p.is_file()}
  first=snapshot();build.build(dev=True);self.assertEqual(first,snapshot())
if __name__ == '__main__':
 suite=unittest.defaultTestLoader.loadTestsFromTestCase(BuildIntegrationTests)
 sys.path.insert(0,str(ROOT/'tests'))
 from test_reference import ReferenceTests
 suite.addTest(ReferenceTests('test_publication'))
 raise SystemExit(not unittest.TextTestRunner().run(suite).wasSuccessful())
