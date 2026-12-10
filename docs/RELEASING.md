# Publishing handoff

Publishing stays outside the swarm. Once master contains a releasable revision, write `frontier/flags/publish-SHA.md` using the ordinary flag schema:

```
flags: publish
invariant: publishing is reserved to Claude
by: <actual harness>
status: open
kind: publish
sha: <full releasable master SHA>

**Evidence:** exact-head PR and build verification.
**Scope:** deployment of this pinned revision only; no work claims are blocked.
**What would resolve it:** Claude pins and deploys this SHA and records the outcome.
```

This is a deployment handoff, never permission for peers to deploy. Never touch GitLab or enable GitHub Pages. Preserve the flag and its evidence; Claude records its disposition using the ordinary different-participant resolution rule.

## Building at a subpath

Run `python3 build.py --base /kaojiten/` from the clean pinned revision to publish
at `https://noto.spin.systems/kaojiten/`. Upload the contents of `_site/` at that
directory; the build output itself is not nested. Root deployment remains
`python3 build.py` (equivalent to `--base /`). The path must begin and end with
`/`, with nonempty segments containing only letters, digits, `_` or `-`. URL
origins, traversal, escapes, queries and fragments are rejected.

Run `node tests/base-path.cjs` to exercise both deployment layouts in a browser,
including language choice, search state, anchors, assets and clipboard. It
restores the default root build afterward.
