# Federated acceptance baseline (proposal)

This is a pinned research baseline, not an integrated system or release. Run `python -m pytest tests/portfolio/test_integration_baseline.py -q` from the Weaver_Os checkout with its declared dev dependencies. The test checks the manifest, exact Git blob identity of the existing canonical vector file, and all 33 vectors against the canonical reference. It does not test other repository implementations.

Next gates: pin the reviewed repair and Quillan v2 commits; establish dependency locks; verify cross-repository receipts with explicit schema/profile dispatch; preserve legacy digests and deny unknown profiles; prove replay and invalid authorization fail closed; record exact environment and full logs. No evidence-to-authority promotion or automatic merge. The baseline test itself is staged but not executed in this connector session.
