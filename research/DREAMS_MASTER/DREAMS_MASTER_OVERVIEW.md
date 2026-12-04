# DREAMS — Prioritized To-Do List (master overview)

Received 2026-12-04, ordered easiest → most technically demanding. Status key:
✅ done (scope stated) · 🟡 partial · ⛔ blocked (see BLOCKERS.md) · ⬜ not started.

## 1. Organize and recover
- ✅ Save the DREAMS master overview: this file (⛔ B1 if a longer narrative exists)
- ✅ Create a central DREAMS_MASTER research folder: `Weaver_Os/research/DREAMS_MASTER/`
- 🟡 Save the twelve constitutional proof obligations: candidate located (CCS PO-001…012, already in git); ⛔ B2 confirmation
- 🟡 Recover the Master Research Registry and Campaigns 001/002: candidates located; ⛔ B3
- 🟡 Finish scanning Dropbox, Drive and GitHub: GitHub complete; Dropbox top level + key folders; Drive by search
- 🟡 Identify valuable research not already registered: 10 Chronicle/CGIR recovery files have no copy in GitHub
- 🟡 Hash files and identify exact duplicates: 16 files hashed and verified; size-equal candidates listed; ⛔ B4
- 🟡 Identify the latest version of each project: Chronicle hash chain, MMR reference, golden vectors settled
- ⬜ Create a master research index (SOURCE_INVENTORY.md is the seed)

## 2. Inspect existing research
- ⬜ Examine the 91 loose Dropbox root files (listed; not yet opened)
- ⬜ Extract the October Weaver Nexus archives
- ⬜ Recover Omega Provenance Phase 5
- ⬜ Inspect A717 Verification and disk-replay research (Drive zip located)
- 🟡 Compare both Sentinel-Substrate implementations: structural comparison from listings; ⛔ B5
- ⬜ Examine Chronicle closure candidates
- ⬜ Recover witness infrastructure (witness_kit v0.5 / v0.5.1 and CATHEDRAL_WITNESS_KIT_v2.1 located)
- ⬜ Compare historical formalization obligations

## 3. Run existing tests
- ✅ Reproduce Chronicle tests: 5 implementations × 2 test files + rollback probe
- ✅ Reproduce MMR golden vectors and inclusion proofs: all pass; 6/6 corruptions rejected; 3 implementations conform
- ⬜ Test Axis Guard
- 🟡 Test CGIR implementations: ⛔ B6
- 🟡 Run available Rust test suites: new Rust MMR impl passes; Sentinel-Substrate ⛔ B5
- ⬜ Reproduce historical cognitive experiments
- ✅ Record every failure and counterexample: COUNTEREXAMPLES.md

## 4. Verify mathematics
- ⬜ Recover original Lean sources and dependencies (Drive: weaver-formal-core-v0.3-lean-verified.zip)
- ⬜ Recheck the Alpha-Omega theorem corpus
- ⬜ Audit theorem axioms and assumptions
- 🟡 Verify Dragon-64 and MMR mathematics: MMR navigation and bagging checked operationally to 2²⁰; Dragon-64 ⬜
- ⬜ Reproduce the synthesizeWitness counterexample
- 🟡 Run available TLA+ models: `WitnessBoundary.tla` passes TLC inside `verify_all`; CCS schema ⬜

## 5–7
Not started. Section 5's "Resolve Chronicle rollback and replay vulnerabilities" now has
concrete inputs: COUNTEREXAMPLES.md C1, C3, C4.

## Operating rules (as given)

Start with the easiest available task. Execute rather than repeatedly plan. If blocked,
document the blocker and continue. Preserve originals, failed experiments and
counterexamples. Do not delete, overwrite, merge or relocate original research without
approval. Save progress, source hashes, test results and deliverables after each
completed task. Do not confuse discovery with verification or verification with
authorization. Maintain R4 / E2-scoped / W0 / O0 / HOLD. Start with Sections 1–3.
