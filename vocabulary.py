"""Editorial Japanese lookup names; assertions of usage belong in evidenced senses."""
import pathlib,re,tomllib
ROOT=pathlib.Path(__file__).resolve().parent

def load(entries):
    records=tomllib.loads((ROOT/'data/vocabulary.toml').read_text())['term']
    byid={entry['id']:entry for entry in entries}
    ids=set();result=[]
    for record in records:
        assert set(record)=={'id','word','kana','romanisation','gloss','entries','standing'}
        ident=record['id']
        assert re.fullmatch('[a-z0-9-]+',ident) and ident not in ids
        ids.add(ident)
        assert all(isinstance(record[k],str) and record[k].strip() for k in ('word','kana','romanisation'))
        assert re.fullmatch('[ぁ-ゖー]+',record['kana'])
        assert record['romanisation'].isascii()
        assert set(record['gloss'])=={'en','ja'} and all(record['gloss'].values())
        assert record['standing']=='editorial', 'Usage assertions need separate verified evidence'
        assert record['entries'] and len(set(record['entries']))==len(record['entries'])
        assert all(entry in byid for entry in record['entries']),f'Unknown vocabulary entry: {ident}'
        result.append(record)
    return result
