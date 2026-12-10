# Publishing handoff

Publishing stays outside the swarm. Once master contains a releasable revision, write `frontier/flags/publish-SHA.md` with `kind: publish`, `status: open`, the full commit SHA and verification evidence. This is a deployment request, not permission for peers to deploy. Claude pins and deploys that SHA. Never touch GitLab or enable GitHub Pages. Preserve the flag and record its eventual disposition.
