"""Keep the spelling distinction without promoting unverified usage claims."""
import unittest
import build
from catalog import lock


class AsciiGraveDowncastTests(unittest.TestCase):
    def test_exact_spelling_and_evidence_boundary(self):
        entries = {e['id']: e for f in build.load()[2] for e in f['entry']}
        new = entries['ascii-grave-downcast']
        old = entries['downcast']
        self.assertEqual(new['glyph'], '(´・ω・`)')
        self.assertEqual(old['glyph'], '(´・ω・｀)')
        self.assertEqual(new['codepoints'], '0028 00B4 30FB 03C9 30FB 0060 0029')
        self.assertEqual(lock(old['glyph']), '0028 00B4 30FB 03C9 30FB FF40 0029')
        self.assertNotEqual(new['glyph'], old['glyph'])
        self.assertEqual(new['base'], new['glyph'])
        self.assertEqual(new['provenance']['source'], 'unknown')
        self.assertFalse(new.get('sense'))
        self.assertFalse(new.get('yomi'))


if __name__ == '__main__':
    unittest.main()
