#!/usr/bin/env python3
"""Offline reproducible WOFF2 generation; --check verifies actual subset cmaps."""
import argparse,hashlib,json,pathlib,sys,tempfile,tomllib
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
        options=subset.Options();options.flavor='woff2';options.recalc_timestamp=False
        options.layout_features=['*'];options.name_IDs=['*'];options.name_legacy=True;options.name_languages=['*']
        sub=subset.Subsetter(options=options);sub.populate(unicodes=wanted);sub.subset(font)
        font.flavor='woff2';target=destination/f'{name}.woff2';font.save(target,reorderTables=True)
        # Derive the manifest from the saved output, not the requested inputs.
        output=TTFont(target);actual=sorted(output.getBestCmap());assert set(actual)==wanted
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
