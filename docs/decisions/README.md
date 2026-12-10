# Decisions

Existing numbered design decisions remain in force. Owner instruction, 10 December 2026, transfer commissioning:

> There is no coordinator. Scale goes up and down with quota by starting more or fewer peers.
> Journal entries and frontier bookkeeping (claims, deltas, flags, ledger) commit directly to master:
> they are not functional, so they get no PRs and no CI waits.
> Publishing stays out of the swarm. Never touch GitLab and never enable GitHub Pages.
> Do not launch a swarm; the owner starts peers.

The bounded transfer implements that instruction; frontier/TRANSFER.md records source pins and adaptations. Future authority changes preserve the owner's exact words here or in a linked decision record.
