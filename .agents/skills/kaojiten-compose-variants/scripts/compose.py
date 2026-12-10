#!/usr/bin/env python3
"""Print candidates; write only explicitly chosen compositions with bilingual metadata."""
import argparse,itertools,json,pathlib,sys
ROOT=pathlib.Path(__file__).resolve().parents[4];sys.path.insert(0,str(ROOT))
from build import read,load
from catalog import compose,lock
p=argparse.ArgumentParser();p.add_argument('family');p.add_argument('--effects',nargs='*');p.add_argument('--choose',nargs='*');p.add_argument('--id');p.add_argument('--name',nargs=2,metavar=('EN','JA'));p.add_argument('--usage',nargs=2,metavar=('EN','JA'));p.add_argument('--gesture');p.add_argument('--effect');p.add_argument('--intensity',type=int,choices=range(4));p.add_argument('--kind',choices=['original','adaptation','sourced'],default='adaptation');p.add_argument('--source',default='unknown');p.add_argument('--note',nargs=2,metavar=('EN','JA'));a=p.parse_args()
_,tags,families=load();f=next(f for f in families if f['id']==a.family);effects=read(ROOT/'data/effects.toml')
if a.choose is None:
 names=a.effects if a.effects is not None else list(effects)
 for n in range(3):
  for choice in itertools.combinations(names,n):
   for level in range(4):
    print(json.dumps({'compose':choice,'intensity':level,'glyph':compose(f,effects,list(choice))},ensure_ascii=False))
else:
 assert a.id and a.name and a.usage and a.note and a.intensity is not None, 'Chosen entries require id, paired name/usage/note and intensity'
 assert all(v.strip() for pair in (a.name,a.usage,a.note) for v in pair)
 assert a.gesture in tags['gesture'] and a.effect in tags['effect']
 assert not any(e['id']==a.id for family in families for e in family['entry'])
 import re
 assert re.fullmatch('[a-z0-9-]+',a.id)
 glyph=compose(f,effects,a.choose);q=lambda x:json.dumps(x,ensure_ascii=False)
 pair=lambda x:'{ en = '+q(x[0])+', ja = '+q(x[1])+' }'
 text=f'\n[[entry]]\nid = {q(a.id)}\ncompose = {q(a.choose)}\nglyph = {q(glyph)}\ncodepoints = {q(lock(glyph))}\ngesture = {q(a.gesture)}\neffect = {q(a.effect)}\nintensity = {a.intensity}\nname = {pair(a.name)}\nusage = {pair(a.usage)}\nprovenance = {{ kind = {q(a.kind)}, source = {q(a.source)}, note = {pair(a.note)} }}\n'
 path=ROOT/'data/families'/f'{a.family}.toml';old=path.read_text();path.write_text(old+text)
 try:load()
 except BaseException:path.write_text(old);raise
 print(a.id)
