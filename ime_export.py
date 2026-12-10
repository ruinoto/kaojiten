"""Deterministic IME text dictionaries from declared catalogue readings.

Format reference: google/mozc at 2b9916deb8204f121a91e6ddad7bf88f0567d706,
src/client/user_dictionary/user_dictionary_importer.cc (Next and GuessIMEType).
Native Google Japanese Input and MS-IME imports still need application checks.
"""
import codecs
import json
import unicodedata


def field(value):
    """Reject record separators and invisible controls; never rewrite glyphs."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError('IME fields must be nonempty strings')
    if any(unicodedata.category(char) in ('Cc', 'Cf') for char in value):
        raise ValueError('IME fields cannot contain control characters')
    return value


def export(entries):
    """Return byte payloads, with missing readings visible in a coverage report."""
    pairs = set()
    missing = []
    for entry in sorted(entries, key=lambda entry: entry['id']):
        glyph = field(entry['glyph'])
        readings = entry.get('yomi', [])
        if not isinstance(readings, list):
            raise ValueError('IME readings must be a list')
        if not readings:
            missing.append(entry['id'])
        for reading in readings:
            reading = field(reading)
            if reading.startswith(('#', '!')):
                raise ValueError('IME readings cannot start with a comment marker')
            pairs.add((reading, glyph))
    # Tab-separated reading, exact glyph, part of speech. The same rows are
    # encoded separately; UTF-16LE with BOM preserves characters outside CP932.
    rows = ''.join(f'{reading}\t{glyph}\t顔文字\r\n'
                   for reading, glyph in sorted(pairs))
    report = {'entries': len(entries), 'pairs': len(pairs),
              'entries_without_yomi': missing,
              'native_import_verified': False}
    return {
        'google.txt': rows.encode('utf-8'),
        'ms-ime.txt': codecs.BOM_UTF16_LE +
                      ('!Microsoft IME Dictionary Tool\r\n' + rows).encode('utf-16le'),
        'coverage.json': (json.dumps(report, ensure_ascii=False, sort_keys=True,
                                    indent=2) + '\n').encode('utf-8'),
    }
