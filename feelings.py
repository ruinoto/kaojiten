"""Shared editorial feeling concepts for catalogue search, never usage evidence."""
import pathlib
import re
import tomllib

ROOT = pathlib.Path(__file__).resolve().parent


def load():
    return tomllib.loads((ROOT / 'data/feelings.toml').read_text())


def terms(concept):
    return [*concept['label'].values(),
            *(term for pair in concept.get('aliases', []) for term in pair.values())]


def expand(families, vocabulary, paired, key):
    """Validate explicit assignments and add concept terms to existing search keys."""
    entries = {entry['id']: entry for family in families for entry in family['entry']}
    family_ids = {family['id'] for family in families}
    assigned = {entry_id: [] for entry_id in entries}
    ids = set()
    for concept in [*vocabulary['concept'], *vocabulary.get('gap', [])]:
        cid = concept['id']
        assert re.fullmatch(r'[a-z0-9-]+', cid) and cid not in ids, f'Duplicate or invalid feeling: {cid}'
        ids.add(cid)
        paired(concept['label'])
    for gap in vocabulary.get('gap', []):
        paired(gap['reason'])
        assert not gap.get('families') and not gap.get('entries'), f'Coverage gap has assignments: {gap["id"]}'
    for concept in vocabulary['concept']:
        for pair in concept.get('aliases', []):
            paired(pair)
        targets = set(concept.get('families', []))
        direct = set(concept.get('entries', []))
        assert targets <= family_ids, f'Unknown feeling families: {targets - family_ids}'
        assert direct <= entries.keys(), f'Unknown feeling entries: {direct - entries.keys()}'
        matching = [entry for entry in entries.values() if entry['family'] in targets or entry['id'] in direct]
        assert matching, f'Uncovered feeling: {concept["id"]}; record a gap instead'
        for entry in matching:
            assigned[entry['id']].append(concept['id'])
            entry['search'] += ' ' + key(' '.join(terms(concept)))
    # An entry without a feeling concept stays searchable by glyph, name and
    # reading; feelings are retrieval aids and never gate catalogue growth.
    for eid, concepts in assigned.items():
        entries[eid]['feelings'] = concepts
