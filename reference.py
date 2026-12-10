"""Language-neutral senses, attributed evidence and fixed-sentence examples."""
import copy,datetime,re,unicodedata
from urllib.parse import urlparse,unquote

def ident(value):assert isinstance(value,str) and re.fullmatch('[a-z0-9-]+',value),f'Invalid id: {value}'
def evidence(record,paired,examples):
 assert set(record)<={'source_title','url','date','paraphrase','survey','example'}
 for field in ('source_title','paraphrase'):paired(record[field])
 datetime.date.fromisoformat(record['date'])
 parsed=urlparse(record['url']);assert parsed.scheme in ('https','http') and parsed.netloc
 referenced=record.get('example')
 if referenced:
  assert referenced in examples and examples[referenced]['kind']=='attested','Constructed examples cannot be evidence'
 for example in examples.values():
  if example['kind']=='constructed':
   assert unquote(parsed.fragment)!=example['id'] and not re.search(r'/examples?/'+re.escape(example['id'])+r'(?:/|$|[?#])',unquote(record['url'])), 'Constructed examples cannot be evidence'
 if 'survey' in record:
  survey=record['survey'];assert set(survey)=={'method','population','start_date','end_date','responses'}
  paired(survey['method']);paired(survey['population'])
  assert datetime.date.fromisoformat(survey['start_date'])<=datetime.date.fromisoformat(survey['end_date'])
  assert type(survey['responses']) is int and survey['responses']>0

def validate(entries,examples,paired):
 index={e['id']:e for e in entries};exindex={e['id']:e for e in examples};assert len(exindex)==len(examples)
 assert set(index).isdisjoint(exindex),'Entry and example anchors must be distinct'
 for e in entries:
  seen=set()
  for sense in e.get('sense',[]):
   assert set(sense)<={'id','gloss','note','claim','age','era','community','persona','construction','expected_reply','standing','provenance','turn'}
   ident(sense['id']);assert sense['id'] not in seen;seen.add(sense['id'])
   for field in ('gloss','note'):paired(sense[field])
   for field in ('age','era','community'):
    if field in sense:paired(sense[field])
   for field in ('persona','expected_reply'):
    if field in sense:paired(sense[field])
   if 'construction' in sense:
    assert set(sense['construction'])=={'position','words'}
    for value in sense['construction'].values():paired(value)
   if set(sense)&{'persona','construction','expected_reply','standing','provenance','turn'}:
    assert sense['standing'] in ('primary-verified','relayed-unverified')
    provenance=sense['provenance'];assert set(provenance)=={'source','locator'}
    paired(provenance['source'])
    parsed=urlparse(provenance['locator']);assert parsed.scheme=='https' and parsed.netloc
   for turn in sense.get('turn',[]):
    assert set(turn)<={'speaker','text','codepoints','translation','entry'}
    assert isinstance(turn['speaker'],str) and turn['speaker'].strip()
    assert isinstance(turn['text'],str) and turn['text'].strip()
    assert not any(unicodedata.category(c) in ('Cc','Cf') for c in turn['text'])
    assert turn['codepoints']==' '.join(f'{ord(c):04X}' for c in turn['text'])
    paired(turn['translation'])
    if 'entry' in turn:
     assert turn['entry'] in index and index[turn['entry']]['glyph'] in turn['text']
   claimids=set()
   for claim in sense.get('claim',[]):
    assert set(claim)=={'id','text','status','attribution','evidence'}
    ident(claim['id']);assert claim['id'] not in claimids;claimids.add(claim['id'])
    paired(claim['text']);paired(claim['attribution']);assert claim['status'] in ('verified','unverified')
    assert claim['status']!='verified' or claim['evidence'],'Verified claims require evidence'
    for item in claim['evidence']:evidence(item,paired,exindex)
 for ex in examples:
  # A closed schema excludes who-uses-it/when metadata from constructed examples.
  assert set(ex)<={'id','name','sentence','sentence_lang','translation','kind','separator','row','evidence'}
  ident(ex['id']);assert ex['kind'] in ('constructed','attested')
  for field in ('name','sentence','translation'):paired(ex[field])
  assert ex['sentence_lang'] in ('en','ja')
  assert ex['sentence']['en']==ex['sentence']['ja'],'The source sentence must stay fixed across locales'
  assert ex['separator'] in ('',' ')
  assert ex['row']
  if ex['kind']=='attested':assert ex.get('evidence'),'Attested examples require evidence'
  else:assert not ex.get('evidence'),'Constructed examples have no attestation'
  for item in ex.get('evidence',[]):evidence(item,paired,exindex)
  seen=set()
  for row in ex['row']:
   assert set(row)=={'entry','sense','reading','text','codepoints'}
   assert row['entry'] in index;entry=index[row['entry']]
   assert row['sense'] in {s['id'] for s in entry.get('sense',[])},'Unknown example sense'
   assert row['entry'] not in seen;seen.add(row['entry']);paired(row['reading'])
   expected=ex['sentence']['ja']+ex['separator']+entry['glyph']
   assert row['text']==expected,'Example spacing or face mismatch'
   assert row['codepoints']==' '.join(f'{ord(c):04X}' for c in expected)

def published(entries):
 result=copy.deepcopy(entries)
 for entry in result:
  for sense in entry.get('sense',[]):sense['claim']=[c for c in sense.get('claim',[]) if c['status']=='verified']
 return result

def sense_url(lang,entry,sense):return f'/{lang}/#{entry}--{sense}'


def sense_terms(sense):
 """Index both languages and exact dialogue without indexing unpublished claims."""
 def strings(value):
  if isinstance(value,str):yield value
  elif isinstance(value,dict):
   for item in value.values():yield from strings(item)
  elif isinstance(value,list):
   for item in value:yield from strings(item)
 for field in ('gloss','note','persona','construction','expected_reply','turn','community'):
  yield from strings(sense.get(field,{}))
