"""Coverage comes from vocabulary data, not a hand-picked search query list."""
import copy
import unittest

import build
import feelings


class FeelingTests(unittest.TestCase):
    def setUp(self):
        self.families = build.load()[2]
        self.entries = [entry for family in self.families for entry in family['entry']]
        self.vocabulary = feelings.load()

    def test_every_alias_reaches_every_assigned_entry(self):
        for concept in self.vocabulary['concept']:
            expected = {entry['id'] for entry in self.entries if concept['id'] in entry['feelings']}
            self.assertTrue(expected, concept['id'])
            for term in feelings.terms(concept):
                with self.subTest(concept=concept['id'], term=term):
                    matches = {entry['id'] for entry in self.entries if build.key(term) in entry['search']}
                    self.assertLessEqual(expected, matches)

    def test_every_entry_is_tagged_and_glyphs_are_untouched(self):
        for entry in self.entries:
            self.assertTrue(entry['feelings'], entry['id'])
            self.assertEqual(entry['codepoints'], ' '.join(f'{ord(c):04X}' for c in entry['glyph']))

    def test_unassigned_entries_fail(self):
        vocabulary = copy.deepcopy(self.vocabulary)
        vocabulary['concept'] = [c for c in vocabulary['concept'] if c['id'] != 'sad']
        with self.assertRaisesRegex(AssertionError, 'Entry needs a feeling concept: downcast'):
            feelings.expand(self.families, vocabulary, build.paired, build.key)

    def test_dangling_assignments_fail(self):
        vocabulary = copy.deepcopy(self.vocabulary)
        vocabulary['concept'][0]['families'].append('missing-family')
        with self.assertRaisesRegex(AssertionError, 'Unknown feeling families'):
            feelings.expand(self.families, vocabulary, build.paired, build.key)

    def test_uncovered_concepts_fail_instead_of_becoming_padding(self):
        vocabulary = copy.deepcopy(self.vocabulary)
        vocabulary['concept'][0]['families'] = []
        with self.assertRaisesRegex(AssertionError, 'Uncovered feeling'):
            feelings.expand(self.families, vocabulary, build.paired, build.key)

    def test_gaps_are_explicit_and_unassigned(self):
        tags = {tag for entry in self.entries for tag in entry['feelings']}
        for gap in self.vocabulary.get('gap', []):
            self.assertNotIn(gap['id'], tags)
            build.paired(gap['label'])
            build.paired(gap['reason'])

    def test_aliases_require_paired_copy(self):
        vocabulary = copy.deepcopy(self.vocabulary)
        vocabulary['concept'][0]['aliases'][0] = {'en': 'orphan'}
        with self.assertRaisesRegex(AssertionError, 'Expected bilingual pair'):
            feelings.expand(self.families, vocabulary, build.paired, build.key)
