"""Keep the journal's exact spelling distinct from its unbracketed neighbour."""
import unittest
import build


class BracketedCaretTests(unittest.TestCase):
    def test_exact_search_does_not_alias_other_caret_faces(self):
        entries = [e for f in build.load()[2] for e in f['entry']]
        matches = [e for e in entries if build.key('(^_^)') in e['search']]
        self.assertEqual([e['id'] for e in matches], ['bracketed-caret-smile'])
        self.assertEqual(matches[0]['glyph'], '(^_^)')
        self.assertEqual(matches[0]['codepoints'], '0028 005E 005F 005E 0029')
        self.assertEqual(matches[0]['provenance']['source'], 'unknown')
        self.assertFalse(matches[0].get('sense'))
