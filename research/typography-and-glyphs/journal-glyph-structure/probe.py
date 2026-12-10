"""Reproduce the finite journal-to-catalogue comparison at its frozen source pin."""
import json
import pathlib
import subprocess
import tomllib
import unicodedata

PIN = 'd8db0b70cff008b7b9bf779757aa372287f9c0c3'
ROOT = pathlib.Path(__file__).resolve().parents[3]

def source(path):
    return subprocess.check_output(['git', 'show', f'{PIN}:{path}'], cwd=ROOT, text=True)

paths = subprocess.check_output(
    ['git', 'ls-tree', '-r', '--name-only', PIN, 'data/families/'], cwd=ROOT, text=True
).splitlines()
families = [tomllib.loads(source(path)) for path in paths if path.endswith('.toml')]
glyphs = {entry['glyph'] for family in families for entry in family['entry']}
exchange = source('docs/journal/2026-12-10-exchange/1240-chatgpt-kaomoji-in-context.md')
base, cheeks = '(´ω｀)', '(///´ω｀)'
candidates = (base, cheeks, '(  ･᷅-･᷄ )', '⌒ ͜ ⌒')
assert all(candidate in exchange for candidate in candidates)
assert "assert g.count(f['base'])==1" in source('build.py')
assert "assert effect['side'] in ('prefix','suffix')" in source('catalog.py')
print(json.dumps({
    'source_pin': PIN,
    'families': len(families),
    'entries': sum(len(family['entry']) for family in families),
    'cheek_form_contains_unmarked_base': cheeks.count(base),
    'candidates': [{
        'glyph': glyph,
        'exact_entry_present': glyph in glyphs,
        'codepoints': ' '.join(f'{ord(c):04X}' for c in glyph),
        'combining_marks': [{'index': i, 'codepoint': f'{ord(c):04X}',
                             'name': unicodedata.name(c),
                             'canonical_combining_class': unicodedata.combining(c)}
                            for i, c in enumerate(glyph) if unicodedata.combining(c)]
    } for glyph in candidates]
}, ensure_ascii=False, indent=2))
