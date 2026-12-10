import copy,pathlib,sys,unittest
from unittest.mock import patch
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]))
import build,vocabulary,views

class VocabularyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ui,cls.tags,cls.families=build.load()
        cls.entries=[e for f in cls.families for e in f['entry']]
        cls.terms=vocabulary.load(cls.entries)

    def test_every_face_and_japanese_reading_is_reachable(self):
        # Every listed association names a real entry; an entry may still await its headword.
        self.assertLessEqual({e for t in self.terms for e in t['entries']},{e['id'] for e in self.entries})
        for entry in self.entries:
            for word in entry.get('yomi',[])+entry.get('mimetic',[]):
                if word.isascii():continue
                self.assertTrue(any(build.key(word) in (build.key(t['word']),build.key(t['kana'])) and entry['id'] in t['entries'] for t in self.terms),(entry['id'],word))

    def test_both_locales_render_every_word_and_association(self):
        for lang in build.LANGS:
            rendered=views.render(lang,self.ui,self.tags,self.families,build.load_examples(),build.read(build.ROOT/'data/performances.toml'))
            for term in self.terms:
                self.assertIn(f'data-term="{term["id"]}" data-entries="{" ".join(term["entries"])}"',rendered)
                for value in [term['word'],term['kana'],term['romanisation'],*term['gloss'].values()]:self.assertIn(views.E(value),rendered)
            self.assertIn('class="vocabulary" id="japanese-words"',rendered)
            self.assertNotIn('class="vocabulary" id="japanese-words" open',rendered)

    def test_unknown_entry_and_usage_assertions_are_rejected(self):
        for field,value in [('entries',['missing-entry']),('standing','verified')]:
            terms=copy.deepcopy(self.terms);terms[0][field]=value
            with patch.object(vocabulary.tomllib,'loads',return_value={'term':terms}):
                with self.assertRaises(AssertionError):vocabulary.load(self.entries)

if __name__=='__main__':unittest.main()
