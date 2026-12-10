#!/usr/bin/env python3
"""Offline reproducible WOFF2 generation; --check verifies actual subset cmaps."""
import argparse,hashlib,json,pathlib,sys,tempfile,tomllib,unicodedata
ROOT=pathlib.Path(__file__).resolve().parents[4];sys.path.insert(0,str(ROOT))
from font_assets import source_characters,page_characters,unicode_range,verify
from fontTools import subset
from fontTools.ttLib import TTFont

def generate(destination):
    required=source_characters();manifest={}
    config=tomllib.loads((ROOT/'data/fonts.toml').read_text())
    for name in sorted(config):
        font=TTFont(ROOT/'vendor/fonts'/f'{name}.ttf',recalcTimestamp=False)
        available=set(font.getBestCmap());wanted=required&available
        if config[name].get('scope')=='ascii':wanted={c for c in wanted if 32<=c<127}
        if config[name].get('scope')=='specimen':
            specimen=set()
            for path in (ROOT/'data/families').glob('*.toml'):
                for entry in tomllib.loads(path.read_text())['entry']:specimen.update(map(ord,entry['glyph']))
            for path in (ROOT/'data/examples').glob('*.toml'):
                specimen.update(map(ord,tomllib.loads(path.read_text())['sentence']['ja']))
            wanted&=specimen
        for excluded in config[name].get('exclude',[]):
            wanted-=set(TTFont(ROOT/'vendor/fonts'/f'{excluded}.ttf').getBestCmap())
        # Keep marks with fallback-only bases so browsers can shape whole clusters.
        if config[name].get('retain_marks'):
            wanted|={c for c in required&available if unicodedata.category(chr(c)).startswith('M')}
        options=subset.Options();options.flavor='woff2';options.recalc_timestamp=False
        options.layout_features=['*'];options.name_IDs=['*'];options.name_legacy=True;options.name_languages=['*']
        sub=subset.Subsetter(options=options);sub.populate(unicodes=wanted);sub.subset(font)
        font.flavor='woff2';target=destination/f'{name}.woff2';font.save(target,reorderTables=True)
        # Derive the manifest from the saved output, not the requested inputs.
        # Layout closure may retain mapped companions (BIZ U+300C retains U+300D).
        output=TTFont(target);actual=sorted(output.getBestCmap());assert wanted<=set(actual), f'Missing requested cmap entries: {name}'
        manifest[name]={'codepoints':actual,'unicode_range':unicode_range(actual),'sha256':hashlib.sha256(target.read_bytes()).hexdigest()}
    verify(destination,required,manifest)
    (destination/'manifest.json').write_text(json.dumps(manifest,sort_keys=True,indent=2)+'\n')
    return manifest

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');args=parser.parse_args()
    destination=ROOT/'assets/fonts'
    if args.check:
        manifest=json.loads((destination/'manifest.json').read_text())
        for name,record in manifest.items():
            assert sorted(TTFont(destination/f'{name}.woff2').getBestCmap())==record['codepoints'],f'Incorrect cmap manifest: {name}'
        required=source_characters()
        if (ROOT/'_site').exists():required|=page_characters(ROOT/'_site')
        total=verify(destination,required)
        with tempfile.TemporaryDirectory() as temp:
            generated=generate(pathlib.Path(temp))
            assert generated==manifest,'Subsets are stale or not reproducible; regenerate'
        print(f'Actual WOFF2 cmaps, reproducibility and coverage passed: {total:,} / 400,000 bytes')
    else:
        generate(destination)
        print(f'Generated {sum(p.stat().st_size for p in destination.glob("*.woff2")):,} bytes of WOFF2 fonts')
if __name__=='__main__':main()
