"""Reference-copy lint. Policy is kept with the localisation skill."""
import json,re,tomllib
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def policy():
 text=(ROOT/'.agents/skills/kaojiten-localise/SKILL.md').read_text()
 return json.loads(re.search(r'```json\n(.*?)\n```',text,re.S)[1])

def check(text,lang,ui=False):
 rules=policy()
 for phrase in rules['banned'][lang]:
  assert phrase.casefold() not in text.casefold(),f'Banned phrase: {phrase}: {text}'
 if ui:assert len(text)<=rules['ui_limits'][lang],f'UI too long ({lang}): {text}'
 sentences=[s.strip() for s in re.split(r'[.!?。！？]+(?:\s+|$)',text) if s.strip()]
 if lang=='ja':sentences=[s.strip() for s in re.split('[。！？]',text) if s.strip()]
 if len(sentences)>=2:
  if lang=='en':
   finite=r'\b(is|are|was|were|be|has|have|had|can|may|must|will|does|do|did|means|depends|ranked|noted|reports|reported|shows|show|reads|read|uses|used|includes|include|requires|require|works)\b'
  else:finite=r'(である|です|する|した|なる|れる|できる|示す|述べ|報じ|説明して|扱う|異なる|記録|回答した)'
  assert sum(not re.search(finite,s,re.I) for s in sentences)<2,f'Tagline fragments: {text}'

def lint_data():
 def walk(value,ui):
  if isinstance(value,dict):
   if set(value)&{'en','ja'}:
    assert set(value)=={'en','ja'},f'Expected bilingual pair: {value}'
    assert all(isinstance(text,str) and text.strip() for text in value.values()),f'Empty or invalid translation: {value}'
    for lang,text in value.items():check(text,lang,ui)
   else:
    for v in value.values():walk(v,ui)
  elif isinstance(value,list):
   for v in value:walk(v,ui)
 for path in (ROOT/'data').rglob('*.toml'):walk(tomllib.loads(path.read_text()),path.name=='ui.toml')
