#!/usr/bin/env python3
"""Reproduce literal observations from the frozen repository pin; no network."""
import json
import subprocess
import tomllib

PIN = 'd8db0b70cff008b7b9bf779757aa372287f9c0c3'
EXCHANGE = 'docs/journal/2026-12-10-exchange/1240-chatgpt-kaomoji-in-context.md'

def read(path):
    return subprocess.check_output(['git', 'show', f'{PIN}:{path}'], text=True)

paths = subprocess.check_output(
    ['git', 'ls-tree', '-r', '--name-only', PIN, '--', 'data/'], text=True
).splitlines()
texts = {p: read(p) for p in paths if p.endswith('.toml')}
records = {p: tomllib.loads(t) for p, t in texts.items()}
lines = read(EXCHANGE).splitlines()
face = records['data/families/downcast.toml']['base']
assert face == '(´・ω・｀)'
assert lines[22].split('\t')[0] == face + '……'
turns = []
for number in (40, 41, 42):
    speaker, text, _ = lines[number - 1].split('\t')
    turns.append({'line': number, 'speaker': speaker, 'text': text,
                  'has_face': face in text,
                  'catalog_literal_hits': [p for p, t in texts.items() if text in t]})
assert [t['speaker'] for t in turns] == ['A', 'B', 'A']
assert [t['has_face'] for t in turns] == [True, False, True]
entries = [e for p, r in records.items() if p.startswith('data/families/')
           for e in r['entry']]
terms = ['らんらん', 'マスター', 'ショボーン', '出荷', 'そんなー', 'やぁ、']
print(json.dumps({
    'source_pin': PIN,
    'standing': 'reproducible literal observations; community usage unverified',
    'toml_files': len(texts),
    'face': face,
    'face_codepoints': ' '.join(f'{ord(c):04X}' for c in face),
    'exact_face_entries': [e['id'] for e in entries if e['glyph'] == face],
    'turns': turns,
    'term_hits': {term: [p for p, t in texts.items() if term in t] for term in terms},
    'example_ids': [r['id'] for p, r in records.items() if p.startswith('data/examples/')],
}, ensure_ascii=False, indent=2))
