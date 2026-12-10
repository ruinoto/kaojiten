"""Reusable composition, part boundaries and performance validation (stdlib only)."""
import re
import unicodedata

def lock(glyph): return ' '.join(f'{ord(c):04X}' for c in glyph)
def boundary(left,right):
    # Conservative grapheme boundaries for supported text: never split marks,
    # selectors, emoji modifiers, regional pairs or Hangul syllable sequences.
    if not right:return True
    cp=ord(right[0])
    if unicodedata.category(right[0]).startswith('M') or 0x1f3fb<=cp<=0x1f3ff:return False
    if not left:return True
    prev=ord(left[-1])
    if 0x1f1e6<=prev<=0x1f1ff and 0x1f1e6<=cp<=0x1f1ff:return False
    def hangul(c):
        if 0x1100<=c<=0x115f or 0xa960<=c<=0xa97c:return 'L'
        if 0x1160<=c<=0x11a7 or 0xd7b0<=c<=0xd7c6:return 'V'
        if 0x11a8<=c<=0x11ff or 0xd7cb<=c<=0xd7fb:return 'T'
        if 0xac00<=c<=0xd7a3:return 'LV' if (c-0xac00)%28==0 else 'LVT'
    a,b=hangul(prev),hangul(cp)
    return not (a=='L' and b in ('L','V','LV','LVT') or a in ('LV','V') and b in ('V','T') or a in ('LVT','T') and b=='T')
def validate_parts(parts):
    previous=''
    for part in ('prefix','face','arm','suffix'):
        value=parts[part]
        assert boundary(previous,value), f'Part {part} splits a combining sequence'
        previous+=value
    assert '\u200d' not in previous, 'ZWJ clusters are not supported by the part schema'
    return parts

def compose(family,effects,chosen):
    assert isinstance(chosen,list) and all(e in effects for e in chosen), 'Unknown effect'
    prefix=''.join(effects[e]['glyph'] for e in chosen if effects[e]['side']=='prefix')
    suffix=''.join(effects[e]['glyph'] for e in chosen if effects[e]['side']=='suffix')
    parts=validate_parts(dict(prefix=prefix,face=family['face'],arm=family['arm'],suffix=suffix))
    return ''.join(parts.values())

def prepare(families,effects,performances,paired):
    for effect in effects.values():
        assert set(effect)=={'glyph','codepoints','side','name','intensity'}
        paired(effect['name']); assert effect['side'] in ('prefix','suffix')
        assert type(effect['intensity']) is int and 0<=effect['intensity']<=3
        assert effect['glyph'] and boundary('',effect['glyph'])
        assert lock(effect['glyph'])==effect['codepoints']
    for ident,p in performances.items():
        assert set(p)=={'id','name','steps'}
        assert p['id']==ident and re.fullmatch('[a-z0-9-]+',ident)
        paired(p['name']); assert p['steps']
        previous=set()
        for step in p['steps']:
            assert set(step)<={'part','animate','values','key_times','dur','begin'}
            assert step['part'] in ('prefix','face','arm','suffix'), 'Unknown performance part'
            assert step['animate'] in ('translate','opacity')
            assert re.fullmatch(r'(?:\d*\.)?\d+s',step['dur']) and float(step['dur'][:-1])>0
            vals=step['values'].split(';'); assert len(vals)>=2
            for value in vals:
                nums=[float(n) for n in value.split()]
                assert len(nums)==(2 if step['animate']=='translate' else 1)
                if step['animate']=='opacity': assert 0<=nums[0]<=1
            if 'key_times' in step:
                times=[float(n) for n in step['key_times'].split(';')]
                assert len(times)==len(vals) and times==sorted(times) and times[0]==0 and times[-1]==1
            if 'begin' in step:
                m=re.fullmatch(r'([a-z]+)\+(\d*\.?\d+s)',step['begin'])
                assert m and m[1] in previous, 'Animation must chain to an earlier part'
            else: assert not previous, 'Later steps need an explicit begin dependency'
            assert step['part'] not in previous, 'One animation per part per recipe'
            previous.add(step['part'])
    for f in families:
        f.setdefault('face',f['base']);f.setdefault('arm','')
        assert f['face']+f['arm']==f['base'], 'Face + arm must equal base'
        for e in f['entry']:
            if 'compose' in e:
                derived=compose(f,effects,e['compose'])
                assert derived==e['glyph'] and lock(derived)==e['codepoints'], 'Composition lock mismatch'
            prefix,suffix=e['glyph'].split(f['base'])
            e['parts']=validate_parts(dict(prefix=prefix,face=f['face'],arm=f['arm'],suffix=suffix))
            if 'performance' in e:
                assert e['performance'] in performances, 'Unknown performance id'
                assert all(e['parts'][s['part']] for s in performances[e['performance']]['steps']), 'Animated part is empty'
