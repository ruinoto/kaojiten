flags: fast-ci
invariant: complete verification fixtures
by: codex/8adb27ae17717dc6
status: open

**Evidence:** Master 8b54675 admitted `frontier/claims/fast-ci.toml` with premise
`.github/workflows/`. At PR #15 product head
1d63406686702e60b4bd9a5b9c16c2e634ab1d45, both
`test_transfer.Bootstrap.test_install_passes_and_a_broken_master_frontier_still_fails`
and `test_transfer.RepositoryState.test_check_and_brief_on_a_fresh_clone` fail with
`fast-ci.toml: premise path does not exist: .github/workflows/` (1.440 seconds).
The RepositoryState SEED_PATHS and Bootstrap copying loop in
`tests/test_transfer.py` omit `.github` entirely. A concrete workflow-file
premise alone would still be absent. PR #15's family-view changes do not touch
these fixtures or this premise.

**Scope:** The fast-CI contribution must account for this master regression;
full-suite green cannot be claimed while either focused fixture test fails.
The related `ci-no-wait` work owns build-and-verification at this checkpoint;
no held implementation or claim was changed by the reporter.

**What would resolve it:** Preserve the genuine workflow premise while making
both transfer fixtures include its source, then pass the two named focused tests
and normal full verification. Record the tested repair revision here. The
folded-family-mode integration can then resume at its preserved PR head, merging
the repair before the ordinary exact-head gates.
