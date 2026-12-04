# DREAMS — Prioritized To-Do List (master overview)

Received 2026-12-04, ordered easiest → most technically demanding. Status key:
✅ done (scope stated) · 🟡 partial · ⛔ blocked (see BLOCKERS.md) · ⬜ not started.

## 1. Organize and recover
- ✅ Save the DREAMS master overview: this file + owner baseline `DREAMS_CANONICAL_BASELINE.md` (full overview still to be exported: B1)
- ✅ Create a central DREAMS_MASTER research folder: `Weaver_Os/research/DREAMS_MASTER/`
- ✅ Save the twelve constitutional proof obligations: DREAMS PO-01…12 saved; CCS compared as candidate predecessor (`OBLIGATIONS_COMPARISON.md`)
- ⛔ Recover the DREAMS registry and Campaigns 001/002: **custody gap** (B3). Historical registries/campaigns are separate lineages, not substitutes
- 🟡 Finish scanning Dropbox, Drive and GitHub: GitHub complete; Dropbox top level + key folders; Drive by search
- 🟡 Identify valuable research not already registered: 10 Chronicle/CGIR recovery files have no copy in GitHub
- 🟡 Hash files and identify exact duplicates: 20 files hashed; 12 duplicate groups confirmed by content_hash; B4
- 🟡 Identify the latest version of each project: Chronicle hash chain, MMR reference, golden vectors settled
- ⬜ Create a master research index (SOURCE_INVENTORY.md is the seed)

## 2. Inspect existing research
- 🟡 Examine the 91 loose Dropbox root files: all 91 classified by name (`DROPBOX_ROOT_CLASSIFICATION.md`); 7 high-priority opened and run
- ⬜ Extract the October Weaver Nexus archives
- ⬜ Recover Omega Provenance Phase 5
- ⬜ Inspect A717 Verification and disk-replay research (Drive zip located)
- 🟡 Compare both Sentinel-Substrate implementations: structural comparison from listings; ⛔ B5
- ⬜ Examine Chronicle closure candidates
- 🟡 Recover witness infrastructure: witness_kit copies deduplicated; MMR witness package built for outside reproduction (`witness_packages/chronicle_mmr_w1/`)
- ⬜ Compare historical formalization obligations

## 3. Run existing tests
- ✅ Reproduce Chronicle tests: 5 implementations × 2 test files + rollback probe
- ✅ Reproduce MMR golden vectors and inclusion proofs: all pass; 6/6 corruptions rejected; 3 implementations conform
- ⛔ Test Axis Guard: source found and digest-matched; `registry-6.json` missing (B8)
- 🟡 Test CGIR implementations: both gate variants run separately (fail as found; 1/21 on reconstruction; BLOCK path raises). Originals' types still missing: B6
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
Plans written, awaiting approval: `PLANS_AWAITING_APPROVAL.md`. Protected-commit and external-effect demos inspected and run (TEST_LEDGER §G). Section 5's "Resolve Chronicle rollback and replay vulnerabilities" now has
concrete inputs: COUNTEREXAMPLES.md C1, C3, C4.

**Pass 3 (2026-12-04):**
- **S2 CGIR originals:** recovered and run (TEST_LEDGER §J, COUNTEREXAMPLES §9). NaN fails open
  through the full bridge.
- **S4 protected_commit campaign:** run (TEST_LEDGER §K, COUNTEREXAMPLES §10). Gaps found: T1, R1/R2,
  W1, D1–D3, A1, N1.
- **S5 Chronicle hardening candidate:** built in cathedral-verified draft PR #19, **not for merge**
  (TEST_LEDGER §L, COUNTEREXAMPLES §11). New finding C7: the canonical Chronicle suite exits 0 on
  failure.

Not done this pass, needing data that isn't available in this session: the 120-entry master
index, Passes 1–5, RES-001 and the 18 registered research gaps.

## Operating rules (as given)

Start with the easiest available task. Execute rather than repeatedly plan. If blocked,
document the blocker and continue. Preserve originals, failed experiments and
counterexamples. Do not delete, overwrite, merge or relocate original research without
approval. Save progress, source hashes, test results and deliverables after each
completed task. Do not confuse discovery with verification or verification with
authorization. Maintain R4 / E2-scoped / W0 / O0 / HOLD. Start with Sections 1–3.
