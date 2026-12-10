"""Check the non-normalizing distinctions that motivate this record."""
import unittest
from extract import inventory


class GlyphBoundaries(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {row['glyph']: row for row in inventory()['specimens']}

    def test_grave_accent_is_not_fullwidth_grave(self):
        self.assertEqual(self.rows['(´・ω・｀)']['exact_entry_ids'], ['downcast'])
        self.assertEqual(self.rows['(´・ω・`)']['exact_entry_ids'], [])
        self.assertIn('0060', self.rows['(´・ω・`)']['codepoints'].split())
        self.assertIn('FF40', self.rows['(´・ω・｀)']['codepoints'].split())

    def test_containment_does_not_establish_an_entry(self):
        self.assertEqual(self.rows['(^_^)']['exact_entry_ids'], [])
        self.assertEqual(self.rows['(^_^)']['contained_entry_ids'], ['caret-smile'])
        self.assertEqual(self.rows['そうなんだ(^^)']['exact_entry_ids'], [])
        self.assertEqual(self.rows['そうなんだ(^^)']['contained_entry_ids'], ['smile-eyes'])

    def test_invisible_and_combining_characters_survive(self):
        self.assertEqual(self.rows['(c"\u00a0ತ,_ತ)']['codepoints'].split()[3], '00A0')
        self.assertEqual(self.rows['⌒ ͜ ⌒']['codepoints'], '2312 0020 035C 0020 2312')
        self.assertIn('1DC5', self.rows['(  ･᷅-･᷄ )']['codepoints'].split())
        self.assertIn('1DC4', self.rows['(  ･᷅-･᷄ )']['codepoints'].split())

    def test_successive_frames_remain_one_construction(self):
        row = self.rows['(ﾟдﾟ)(｡_｡)(ﾟдﾟ)(｡_｡) ｳﾝｳﾝ']
        self.assertEqual(row['occurrences'][0]['kind'], 'construction')
        self.assertEqual(row['occurrences'][0]['line'], 239)


if __name__ == '__main__':
    unittest.main()
