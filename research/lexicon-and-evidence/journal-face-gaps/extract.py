#!/usr/bin/env python3
"""Reproduce a finite, manually delimited journal specimen inventory offline."""
import hashlib
import json
from pathlib import Path
import subprocess
import tomllib
import unicodedata

PIN = 'd8db0b70cff008b7b9bf779757aa372287f9c0c3'
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SOURCES = {
    'vernacular': 'docs/journal/2026-12-10-exchange/1216-chatgpt-kaomoji-as-vernacular.md',
    'context': 'docs/journal/2026-12-10-exchange/1240-chatgpt-kaomoji-in-context.md',
}


def read_pin(path):
    return subprocess.check_output(['git', 'show', f'{PIN}:{path}'], cwd=ROOT)


def inventory():
    selections = json.loads((HERE / 'selections.json').read_text())
    blobs = {name: read_pin(path) for name, path in SOURCES.items()}
    lines = {name: blob.decode().splitlines() for name, blob in blobs.items()}
    paths = subprocess.check_output(
        ['git', 'ls-tree', '-r', '--name-only', PIN, 'data/families/'], cwd=ROOT,
        text=True).splitlines()
    entries = []
    for path in paths:
        entries.extend(tomllib.loads(read_pin(path).decode()).get('entry', []))
    specimens = {}
    for selection in selections:
        line = lines[selection['source']][selection['line'] - 1]
        start, end = selection['slice']
        glyph = line[start:end]
        assert glyph == selection['expected'], selection
        assert glyph and not any(unicodedata.bidirectional(c) in
            {'LRE', 'RLE', 'LRO', 'RLO', 'PDF', 'LRI', 'RLI', 'FSI', 'PDI'} for c in glyph)
        row = specimens.setdefault(glyph, {
            'glyph': glyph,
            'codepoints': ' '.join(f'{ord(c):04X}' for c in glyph),
            'exact_entry_ids': sorted(e['id'] for e in entries if e['glyph'] == glyph),
            'contained_entry_ids': sorted(e['id'] for e in entries if e['glyph'] in glyph),
            'occurrences': [],
        })
        row['occurrences'].append({
            'path': SOURCES[selection['source']], 'line': selection['line'],
            'start': start, 'end': end, 'kind': selection['kind'],
        })
    return {
        'pin': PIN,
        'standing': 'Reproducible local observations; selection completeness awaits independent reading. All external usage claims remain relayed and unverified.',
        'sources': {SOURCES[name]: hashlib.sha256(blob).hexdigest() for name, blob in blobs.items()},
        'catalog_sha256': {path: hashlib.sha256(read_pin(path)).hexdigest() for path in paths},
        'entry_count': len(entries), 'occurrence_count': len(selections),
        'specimen_count': len(specimens),
        'exact_entry_match_count': sum(bool(row['exact_entry_ids']) for row in specimens.values()),
        'specimens': list(specimens.values()),
    }


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    result = json.dumps(inventory(), ensure_ascii=False, indent=2) + '\n'
    output = HERE / 'inventory.json'
    if args.check:
        assert output.read_text() == result, 'inventory differs; regenerate and inspect'
        print('PASS: pinned source slices, glyph locks, catalog matches and inventory reproduce')
    else:
        output.write_text(result)
        print(output.relative_to(ROOT))
