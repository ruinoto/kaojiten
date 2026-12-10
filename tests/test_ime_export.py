"""IME format and catalogue coverage regressions; no native import claim."""
import codecs
import json
import pathlib
import tempfile
import unittest
from unittest.mock import patch

import build
import ime_export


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
