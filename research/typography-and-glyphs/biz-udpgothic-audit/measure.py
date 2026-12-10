"""Reproduce the frozen font-table audit; downloads only the pinned OFL inputs."""
import hashlib
import io
import json
from pathlib import Path
import subprocess
from urllib.request import urlopen

from fontTools.ttLib import TTFont
import fontTools

ROOT = Path(__file__).resolve().parents[3]
SOURCE = "4d80f25decc032b6810bf6886ecccf7a4775d5c2"
UPSTREAM = "1179807583d55291a13604e30b6affd988d08bb4"
BASE = f"https://raw.githubusercontent.com/google/fonts/{UPSTREAM}/ofl/bizudpgothic/"
FIXTURE = "(^_;)｀"


def git_bytes(path):
    return subprocess.check_output(["git", "show", f"{SOURCE}:{path}"], cwd=ROOT)


def blob_sha(raw):
    return hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()


def describe(raw, required):
    font = TTFont(io.BytesIO(raw))
    cmap = font.getBestCmap()
    upem = font["head"].unitsPerEm
    widths = [font["hmtx"].metrics[cmap[ord(c)]][0] if ord(c) in cmap else None for c in FIXTURE]
    return {
        "sha256": hashlib.sha256(raw).hexdigest(),
        "bytes": len(raw),
        "family": sorted({r.toUnicode() for r in font["name"].names if r.nameID == 1}),
        "postscript": sorted({r.toUnicode() for r in font["name"].names if r.nameID == 6}),
        "units_per_em": upem,
        "fixture_advances_units": widths,
        "fixture_advances_at_16px_unshaped": [w * 16 / upem if w is not None else None for w in widths],
        "required_codepoint_count": len(required),
        "missing_required_codepoints": [f"U+{c:04X}" for c in sorted(required - set(cmap))],
    }


def main():
    with urlopen(BASE + "BIZUDPGothic-Regular.ttf", timeout=30) as response:
        candidate = response.read()
    with urlopen(BASE + "OFL.txt", timeout=30) as response:
        license_bytes = response.read()
    assert blob_sha(candidate) == "0753da0963c2fa25c5b5990d13f51842cb34e50d"
    assert blob_sha(license_bytes) == "4df8604ddf1c71f3976116927dab08aada51cfd1"
    assert b"SIL OPEN FONT LICENSE Version 1.1" in license_bytes
    required = set(json.loads(git_bytes("assets/fonts/manifest.json"))["bizudgothic"]["codepoints"])
    result = {
        "source_commit": SOURCE,
        "upstream_commit": UPSTREAM,
        "fonttools_version": fontTools.__version__,
        "fixture": FIXTURE,
        "license_sha256": hashlib.sha256(license_bytes).hexdigest(),
        "fonts": {
            "vendored_udgothic": describe(git_bytes("vendor/fonts/bizudgothic.ttf"), required),
            "shipped_udgothic": describe(git_bytes("assets/fonts/bizudgothic.woff2"), required),
            "candidate_udpgothic": describe(candidate, required),
        },
    }
    assert "BIZ UDGothic" in result["fonts"]["shipped_udgothic"]["family"]
    assert "BIZ UDPGothic" in result["fonts"]["candidate_udpgothic"]["family"]
    print(json.dumps(result, ensure_ascii=False, indent=2) + "\n", end="")


if __name__ == "__main__":
    main()
