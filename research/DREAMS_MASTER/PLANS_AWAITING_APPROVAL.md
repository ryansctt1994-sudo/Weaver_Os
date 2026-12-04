# Plans awaiting owner approval (plan 2 executed; plans 1 and 3 not started)

Each plan below needs an explicit "approved" from the owner before anything is executed.
Until then: no builds of reconstructed code, no repairs, no new branches with fixes.

Common sandbox rules, applying to every plan:
- Work only in the session scratch area or a fresh, dedicated directory. Inputs are
  downloaded originals, verified by SHA-256 against the Dropbox `content_hash`.
- Originals are never edited, moved or renamed. Derived files carry a `DERIVED` header and a
  mapping record (original path, original hash, derived path, derived hash, reason).
- Network use is limited to the package registries needed for pinned dependencies. There
  are no deploys, no pushes to any default branch, and no merges.
- Every run is logged, including failures, with the toolchain version and exact command.
- Results are E2-scoped. Nothing is promoted.

## 1. Sentinel-Substrate reconstruction (B5)

**Goal.** Find out whether a buildable workspace can be assembled from the surviving
pieces, and record exactly which original file each part came from.

**Steps:**
1. Download both trees (A: 67 KB; B: 250 KB) and every flattened `Cargo (N).toml` from
   `/Labyrinth/from_cathedral_2/` and `/Labyrinth/Labyrinths_Laboratory_fragment_2026-06/`.
   Hash all of them.
2. Parse each `Cargo (N).toml`. Match it to a crate by `[package] name` **and** by its
   dependency set, checked against the crate's `use` statements. A manifest that matches
   two crates, or none, is recorded as ambiguous, not guessed.
3. Build two derived workspaces, `recon_A` and `recon_B`. Competing versions of a file are
   kept side by side; none is chosen silently. Write `RECONSTRUCTION_MAP.tsv`, one row per
   placed file.
4. `cargo generate-lockfile` in offline-first mode, pin the result, then
   `cargo build` and `cargo test` per crate. Log each crate separately.
5. Compare behaviour against A717 and Weaver--Cathedral- PRs #19–21: read-only diff of the
   APIs and test expectations.

**Stop conditions.** A `build.rs`, proc-macro or test that touches the network or files
outside the sandbox is listed and **not run** until approved separately.

**Output.** Map, logs and a findings table in `DREAMS_MASTER/sentinel_reconstruction/`.

## 2. Chronicle hardening candidate (separate branch, never merged to canonical)

**Status (2026-12-04): executed** under the owner's "You may choose … full permission". It lives
in `cathedral-verified/chronicle_candidate/` on branch `ccr-b6e6f462-qgsw9r` (the session's only
pushable branch, used instead of `dreams/chronicle-hardening-candidate`). Draft PR #19 is
titled "CANDIDATE, NOT FOR MERGE". Results: COUNTEREXAMPLES §11, TEST_LEDGER §L. Not done:
atomic authorization consumption, distributed recovery, and the choice of a single canonical
encoding (the owner's decision).

**Target.** A copy of `cathedral-verified/chronicle/chronicle.py`, kept on a new branch
`dreams/chronicle-hardening-candidate`. The canonical file stays as is.

**Planned changes.** Each one comes with a failing test written first, and every
COUNTEREXAMPLES probe is re-run before and after.

| Item | Planned change |
|---|---|
| "Detects ANY tampering" | Rewrite the docstring to state exactly what `verify()` detects (C1) |
| Tail truncation | `verify(expected_count=…)` or anchored check (C1, C2) |
| Unanchored suffix rollback | Monotonic counter / per-append anchor held by a witness (C3) |
| Rejection of honest growth | Prefix-consistent anchor check (C4) |
| False-green exit codes | Explicit failure exits, no `assert`-only checks, a must-fail control in every harness, and a `-O` run (COUNTEREXAMPLES §6, §7) |
| Witness signature verification | Ed25519 on anchors, verified against a pinned key |
| Canonical encoding | Pick **one** profile (owner decision: RFC 8785 is already used by `protected_commit`) |
| Atomic authorization consumption | Reuse the `protected_commit` single-transaction pattern |
| Distributed commitment and recovery | Design note only in this pass; no implementation |

**Output.** A diff, tests and a before/after probe table. A draft PR is opened **only if
the owner asks**, marked "candidate, not for merge".

## 3. Lean v0.8 environment

**Inputs.** Drive `weaver-formal-core-v0.3-lean-verified.zip` and the v0.8 sources
(location to be confirmed; the Lean files found so far are v0.2–v0.3). The roadmap notes
that Lean 4.19.0 checked 74 declarations in v0.2.0-rc2.

**Steps:**
1. Install `elan` and the exact toolchain from `lean-toolchain`. Pin Mathlib to the
   manifest commit.
2. Build the **original** as found, and record the failure.
3. Build the repaired version in a **separate** copy.
4. Run `#print axioms` for every theorem. List any `sorry`, `axiom`, `native_decide` or
   `Classical` dependency.
5. Reproduce the synthesizeWitness counterexample.
6. Classify each theorem as a structural restatement (true by definition or unfolding) or a
   substantive result.

**Needs.** Network access for elan and Mathlib caches (`github.com`, `releases.lean-lang.org`).
The disk use may be large (Mathlib cache ~5 GB), which may exceed this session's
allowance. If it does, this plan is blocked, not trimmed.

## 4. CGIR original types search (B6). Read-only, no approval needed; listed for completeness

Search Dropbox and Drive for `NodeType`, `SignalNode`, `cgir_core.py`, `cgir_validator.py` and
`SALVAGE_RECEIPT`. Download and hash any hits, then re-run both gate variants **as found**.
