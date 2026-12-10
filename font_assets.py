"""Stdlib font corpus and integrity checks; never decodes or builds fonts."""
import hashlib,json,pathlib,re,tomllib,unicodedata
from html.parser import HTMLParser
ROOT=pathlib.Path(__file__).resolve().parent
BUDGET=400_000

def printable(text):
    return {ord(c) for c in text if unicodedata.category(c) not in ('Cc','Cf')}

def source_characters(root=ROOT):
    chars=set()
    def visit(value):
        if isinstance(value,str):chars.update(printable(value))
        elif isinstance(value,dict):
            for key,v in value.items():
                visit(v)
                if key=='glyph':
                    for c in v:chars.update(printable(unicodedata.name(c,'UNNAMED')+unicodedata.category(c)))
        elif isinstance(value,list):
            for v in value:visit(v)
    for path in sorted((root/'data').rglob('*.toml')):visit(tomllib.loads(path.read_text()))
    # Includes generated punctuation, dynamic copy confirmation, and markup's ASCII
    # repertoire (also needed for revision hashes and Unicode anatomy labels).
    for path in [root/'build.py',root/'views.py',*sorted((root/'assets').glob('*.js')),*sorted((root/'assets').glob('*.css'))]:
        chars.update(printable(path.read_text()))
    return chars

class PageText(HTMLParser):
    def __init__(self):super().__init__(convert_charrefs=True);self.chars=set();self.skip=0
    def handle_starttag(self,tag,attrs):
        if tag in ('script','style'):self.skip+=1
        for name,value in attrs:
            if name in ('title','aria-label','aria-valuetext','alt','placeholder') and value:self.chars.update(printable(value))
    def handle_endtag(self,tag):
        if tag in ('script','style'):self.skip-=1
    def handle_data(self,data):
        if not self.skip:self.chars.update(printable(data))

def page_characters(site):
    chars=set()
    for path in sorted(site.rglob('*.html')):
        parser=PageText();parser.feed(path.read_text());chars.update(parser.chars)
    return chars

def unicode_range(points):
    ranges=[]
    for point in sorted(points):
        if ranges and point==ranges[-1][1]+1:ranges[-1][1]=point
        else:ranges.append([point,point])
    return ','.join(f'U+{a:X}'+(f'-{b:X}' if a!=b else '') for a,b in ranges)

def verify(fontdir,required,manifest=None):
    manifest=manifest or json.loads((ROOT/'assets/fonts/manifest.json').read_text())
    coverage=set();total=0
    for name,record in manifest.items():
        matches=list(fontdir.glob(name+'.*.woff2')) or list(fontdir.glob(name+'.woff2'))
        assert len(matches)==1,f'Missing or duplicate subset: {name}'
        raw=matches[0].read_bytes();total+=len(raw)
        assert raw[:4]==b'wOF2',f'Not WOFF2: {name}'
        assert hashlib.sha256(raw).hexdigest()==record['sha256'],f'Subset hash mismatch: {name}'
        coverage.update(record['codepoints'])
        assert record['unicode_range']==unicode_range(record['codepoints'])
    allfonts=[p for p in fontdir.iterdir() if p.suffix.lower() in ('.ttf','.otf','.woff','.woff2')]
    assert len(allfonts)==len(manifest),'Unexpected font file in output'
    assert total<=BUDGET,f'Fonts total {total:,} bytes exceeds {BUDGET:,}'
    missing=required-coverage
    assert not missing,'Missing subset coverage: '+', '.join(f'U+{c:04X}' for c in sorted(missing))+'; regenerate font subsets'
    return total
