# Test ledger — 2026-12-04

Environment: Linux container, Python 3.13.18, cargo 1.97.0, Node 22, Icarus Verilog 12.0,
blake3 (Python) 1.0.11. Evidence scope for every row: **E2-scoped** (replayed by one
agent, in one environment, on the author's own artifacts). None of this is independent
third-party reproduction.

## A. Existing repository suites (GitHub, `main` @ clone time)

| Repo | Command | Result |
|---|---|---|
| Weaver_Os | `pytest -q` | **811 passed** |
| Weaver_Os | `python -m tools.verify_all` | **PASS**, 7/7 verifiers: unit_and_integration, bound_witness, mutation_suite, adversarial_corpus (6/6 rejected as expected), static_analysis_strict, installed_wheel, formal_tlc. `dirty: false`. Report: `test_results/weaver_os_verify_all_report.json` |
| Weaver_Os | `make check-frame` | PASS |
| Weaver_Os | `tools.check_verifier_mutations` | PASS |
| Weaver_Os | `tools/hw_negative_controls.py` | PASS |
| Weaver_Os | `make test-hw` | Testbench 8/8; differential RTL vs Python twin: 1,526 segments, 13,239,637 cycles, **0 mismatches**. Last step fails: see note 1 |
| Weaver_Os | `PYTHONPATH=packages/runtime python -m tools.gen_latch_vectors --check` | PASS (vectors match generator) |
| Weaver_Os | consolidation ledger v0.1 / v0.2 `--self-test` | PASS |
| Weaver_Os | `run_verified_witness … --expected-key-sha256 5ac8e9d2…` | PASS |
| Weaver_Os | `emit_spine_receipt` | PASS |
| Weaver_Os | `mypy` (CI target list), `ruff check .` | PASS, PASS |
| Weaver--Cathedral- | `pytest -q` | **390 passed** |
| cathedral-verified | `chronicle/test_chronicle.py` | PASS ("TAMPER-EVIDENCE VERIFIED") |
| cathedral-verified | `make test-hw` | 8/8 PASS |
| zorel-kernel | `pytest -q tests` | **27 passed** |
| zorel-kernel | claim audit (auditor pinned at `cd34963b`) | passed; 0 errors, 7 warnings, waiver debt 7 |
| Delta-717 | `npm ci && tsc --noEmit && npm run build` | PASS |
| Delta-717 | `pytest -q tests/guide` | **13 passed** |
| Delta-717 | claim audit (auditor pinned at `cd34963b`) | passed; 0 errors, 24 warnings, waiver debt 6 |

First-pass failures that were **environment, not code** (fixed by installing what CI
installs, then re-run; raw rows in `test_results/repo_suites_raw.tsv`): `iverilog` missing,
`rfc8785` missing, `build` missing, claim auditor not checked out (CI clones
Weaver--Cathedral- at `cd34963b` into `.claim-auditor`).

**Note 1 (minor, real):** `Weaver_Os` `make test-hw` runs `python -m tools.gen_latch_vectors --check`,
which imports `weaver_runtime` without installing it or setting `PYTHONPATH`. It only works
if the package was installed first. CI's `hardware-sim.yml` never runs this step, so the
gap is invisible there. A fix is one line (`PYTHONPATH=packages/runtime` in the Makefile
target); not applied, so the original remains as found.

## B. Recovered: CHRONICLE MMR Phase-2 (Dropbox `/PROJECTS/CHRONICLE_MMR_RECOVERY/`)

| Check | Result |
|---|---|
| `CHRONICLE_MMR.sha256` inside phase-2 zip | 5/5 OK |
| `MANIFEST.sha256` inside conformance zip | 7/7 OK |
| `chronicle_mmr_reference.py selftest` | **9/9 PASS** (BLAKE3) |
| `chronicle_mmr_reference.py verify` | **PASS**: 8,197 golden roots + peak positions; 16 inclusion proofs; tamper case rejected |
| Mutation: one hex digit of the root at CSV row 5000 changed | verify exits **1** (rejected) ✔ |
| Mutation: fixture sibling / sibling direction / other peak / payload / claimed root (5 separate runs, `mutation_fixture_*.log`) | each exits **1** ✔ |
| *Void run, kept for the record:* `mutation_sibling.log` | My first mutation script failed to find the field (it guessed the JSON shape), so verify ran on the **unmodified** fixture and passed. It is **not** a result; the 5 runs above replace it. |
| Conformance harness, Python adapter, full corpus | **PASS**, 8,197/8,197 |
| Conformance harness, Node impl (`impl_chronicle_mmr.cjs` + `@noble/hashes`), ≤2¹⁷ | **PASS**, 8,193/8,193 |
| **New:** Rust impl written here from `CONFORMANCE_SPEC.md` only | **PASS**, 8,197/8,197 incl. checkpoints to 2²⁰ |
| Negative control: same Rust impl with the `0x00` leaf domain removed | harness **FAIL**, exit 1 ✔ |

About the Rust implementation (`independent_impl/chronicle_mmr_rs`): it builds the MMR by
appending leaves and merging nodes, and takes peak positions from the actual node counter.
It then asserts at every step that those match the spec's closed forms (`leaf_position`,
`peaks`). The assertions held for every leaf up to 2²⁰, so the corrected navigation formulas
(PR-002) were checked against an operational construction, not only against the golden
CSV. **Boundary:** the author is an AI assistant working for the project owner, not an
outside party. This shows the spec is portable and unambiguous. It is **not** the
third-party (E4) reproduction the conformance README asks for.

Reproduce: `cargo build --release` in `independent_impl/chronicle_mmr_rs`, then
`python3 chronicle_conformance.py run --impl ./target/release/chronicle_mmr_rs` from the
extracted `chronicle-mmr-conformance.zip`.

## C. Recovered: Chronicle hash-chain ledgers (Dropbox `/PROJECTS/CHRONICLE_HASH_CHAIN_RECOVERY/`)

Every recovered implementation was run against both test files (full table:
`test_results/chronicle/compat_matrix.tsv`).

| Implementation | recovered `test_chronicle.py` | cathedral-verified `test_chronicle.py` |
|---|---|---|
| cathedral-verified `chronicle/chronicle.py` (GitHub) | PASS | PASS |
| recovered `chronicle-3.py` | PASS | FAIL: no `make_anchor` |
| recovered `chronicle_v2.py` | API differs (own self-test: **PASS**, 4 groups) | API differs |
| recovered `chronicle.py`, `chronicle-2.py` | API differs (older) | API differs |

Reading: `chronicle-3.py` is the direct ancestor of the GitHub version. The GitHub version
is a superset (it adds head anchoring) and is the **latest** of this lineage. `chronicle_v2.py`
(typed entries, PHOENIX anchor entries) and `chronicle_sqlite.py` (WAL drop-in) are
separate branches. `chronicle_sqlite.py` has no tests of its own; not exercised.

Adversarial probe results: see `COUNTEREXAMPLES.md` §1.

## D. Recovered: CGIR (second pass)

Sources (Dropbox, hashes in `hashes/dropbox_recovered_files.sha256.tsv`):

| File | Size | Dropbox content_hash | Note |
|---|---|---|---|
| `/PROJECTS/CGIR_RECOVERY/cgir.py` | — | see hashes | self-described *salvage reconstruction* |
| `/Cathedral/from_cathedral_2/canonical.py` | 2,879 B | `bde817c3…` | the `.canonical` that `cgir.py` imports (`cathedral-cjson-2`) |
| `/WEAVER_NEXUS/02_ENGINEERING/Cathedral/cgir_gate.py` | 14,094 B | `c0bff156…` | identical (content_hash) to `cgir_gate (1).py` and `/Labyrinth/from_cathedral_2/cgir_gate.py` |
| `/motherload/03_GOVERNANCE_KERNEL/cgir_gate.py` | 14,462 B | `1e164ae6…` | same code; differs only in SOTERION header and banner strings |

Each gate variant was run **separately**, as found and then on the reconstruction. Originals
were not edited; the reconstruction run used a derived harness (`harness/cgir_shims/`, every
file labelled `DERIVED SHIM`).

| Run | Result | Log |
|---|---|---|
| WEAVER_NEXUS gate, as found next to the recovered stub `cgir_types.py` | **ImportError** `GateDecision` (the stub defines only `Severity`, `SignalNode`) | `test_results/cgir/gate_asfound_WEAVER_NEXUS.log` |
| motherload gate, as found | **ImportError** (same) | `test_results/cgir/gate_asfound_motherload.log` |
| gate self-tests on `cgir.py` reconstruction + shims | **1 passed, 20 failed** of 21. All 20 failures: `cannot import name 'NodeType'` | `test_results/cgir/gate_on_reconstruction.log` |
| direct `gate.evaluate()` on reconstruction graphs (`harness/cgir_gate_on_reconstruction_probe.py`) | none/INFO/WARNING → ALLOW; **ERROR/CRITICAL → `AttributeError: 'Signal' object has no attribute 'id'`** | `test_results/cgir/gate_evaluate_probe.tsv` |

Reading: the reconstruction is **not** the API the gate was written against. The gate's tests
expect `NodeType`, `SignalNode(id, node_type, …)`, `Edge(id, from_id, to_id, event_type)` and
`add_signal()`; the reconstruction has `raise_signal()`, `Edge(src, dst, relation)` and
`Signal(signal_id, …)`. The original `cgir_types` / `cgir_core` / `cgir_validator` modules
remain **unrecovered** (blocker B6 narrowed, not closed). Defects found: COUNTEREXAMPLES §5.

## E. Recovered: loose `chronicle_mmr_reference.py` (Phase 1)

`/PROJECTS/CHRONICLE_MMR_RECOVERY/chronicle_mmr_reference.py` (3,969 B, sha256 `21bb7ce9…`) is a
**Phase-1 navigation-only module** (no hashing). Its own self-test: `leaf_position` 0
divergences over 200,000 leaves; the *original spec formula* is wrong on 199,845 / 200,000;
`height(7) == 2`. **PASS**. Log: `test_results/mmr/phase1_navigation_selftest.log`.

Corrected engine map: Phase-1 navigation (`chronicle_mmr_reference.py`) → Phase-2 v1.0.1 BLAKE3
engine (`chronicle_mmr_reference-1.py` = zipped reference) → separate lineage: SHA-256 linear
hash-chain Chronicle (`cathedral-verified/chronicle/chronicle.py`). The MMR and the hash chain
are different engines; neither replaces the other.

## F. MMR witness package dry runs (`witness_packages/chronicle_mmr_w1/`)

| Run | Result | Log |
|---|---|---|
| Dry run 1 | **Void: false green.** My script read `${PIPESTATUS[0]}` after a `( … \| tail -1 )` subshell, so it recorded `tail`'s exit code and the negative control "passed" with 0. Kept as evidence of a harness bug. | `test_results/mmr/witness_package_dryrun1_FALSE_GREEN_harness_bug.log` |
| Dry run 2 (fixed: `set -u -o pipefail`, `$?` per step), fresh copy | all expected outcomes observed: digests OK, selftest 0, verify 0, Rust conformance 0, negative control **1** | `test_results/mmr/witness_package_dryrun2.log` |
| Dry run 3, one CSV root corrupted | script exits **1**; BAD at manifest, package digests, verify, Rust conformance | `test_results/mmr/witness_package_corrupted_csv.log` |

| Review found a 2nd hazard: if the negative control fails to **build**, the missing binary also exits 1 and would read as the expected rejection. Added step 5a (control must build) | — | — |
| Dry run 4, fresh copy, after the 5a guard | all 7 checks as expected; `ALL EXPECTED OUTCOMES OBSERVED`, exit 0 | `test_results/mmr/witness_package_dryrun4.log` |
| Dry run 5, control patch made uncompilable | `negative-control-build` **BAD** (cargo exit 101); run exits **1**. (`package-digests` also BAD, since the patch changed.) | `test_results/mmr/witness_package_broken_control_build.log` |

All of these are E2-scoped self-runs. The package exists so that an **outside** party can
run it; until that happens it is W0.

## G. Weaver--Cathedral- protected commit and `external_effect_001` (read-only inspection + existing tests)

Revision: `Weaver--Cathedral-` @ `c78b90b098085b97baeecdb2cf5058b67d5836b5`. Nothing in the
repo was changed; bundles were written to scratch.

| Check | Result | Log |
|---|---|---|
| `pytest core/authority/tests/test_protected_commit.py test_external_effects.py test_protected_schemas.py` | **35 passed** | `test_results/authority/pytest_protected.log` |
| `forge/demos/external_effect_001/run.py` → `verify.py` | run 0, verify 0 (`external_effect_001 verified`) | `test_results/authority/external_effect_001_*.log` |
| `forge/demos/protected_effect_001/run.py` → `verify.py` | run 0, verify 0 | `test_results/authority/pe001_verify.log` |
| Tampered bundles, `python3 verify.py` | both rejected (exit 1, `AssertionError`) ✔ | `ee001_verify_tampered.log`, `pe001_verify_tampered.log` |
| Tampered bundles, **`python3 -O verify.py`** | both **accepted**: exit 0, "verified" ✘ | `ee001_verify_tampered_O.log`, `pe001_verify_tampered_O.log`, `assert_false_green.tsv` |

Reading of `core/authority/protected_commit.py` (design, not proof): one `BEGIN IMMEDIATE`
SQLite transaction (`isolation_level=None`) covers protected state, the `grants_consumed`
insert (primary key on `grant_id`), journal, outbox and the stored idempotent result.
Grants are Ed25519, issuer-separated, expiring, single-use and bound to the JCS digest of the
proposal. This is the closest runtime evidence found so far for DREAMS **PO-08** (atomic
protected-state effects with authorization consumption). Its tests include crash injection
(`_crash_at`, `process_crash_worker.py`). Observation, not a defect: an exact retry of an
already-committed `operation_id` returns the stored result **before** grant expiry or
revocation is re-checked. That is consistent with idempotency (no second effect), but means
"ALREADY_COMMITTED" can be returned for a grant that is now revoked.

## H. Dropbox root files opened (see DROPBOX_ROOT_CLASSIFICATION.md)

Every file was downloaded, verified against its Dropbox `content_hash`
(`hashes/dropbox_recovered_files.sha256.tsv`) and extracted into its own scratch directory.

| Check | Result | Log |
|---|---|---|
| `conformance-run-1.zip`, crosswalk v0.2.0 `sha256sum -c SHA256SUMS` | OK | `test_results/root_files/cr1_sha256sums.log` |
| `conformance-run-3.zip`, crosswalk v0.3.1 `sha256sum -c SHA256SUMS` | OK | `cr3_sha256sums.log` |
| crosswalk v0.2.0 `pytest tests` | **81 passed** | `pytest_crosswalk.log` |
| crosswalk v0.3.1 `pytest tests` | **107 passed**, 5 subtests | `pytest_crosswalk-0.3.1.log` |
| conformance harness vs lattice-core v0.3 | **not run**: lattice-core v0.3 not present | — |
| `worm_ledger.py` self-test (`python3 -I`, from a copy) | **13/13** | `worm_ledger_selftest.log` |
| `worm_ledger.py` truncation probe | intact chain verifies; **10→6 truncation also verifies** | `counterexamples/worm_ledger_truncation_probe.tsv` |
| axis_guard v0.1.0 (`/motherload/09_CODE_AND_TESTS/`) | sources match the recorded digests; **not run**: `registry.json` (registry-6) missing (B8) | — |

## I. CI regression on PR #156 caused by this folder (fixed)

On commit `fd54b2c`, CI `verify` and "Detached source operator rehearsal" **failed**.
`verify_all`'s `static_analysis_strict` runs `mypy .` over the whole repo and reported 5 errors
in the recovered `canonical/chronicle_mmr_reference.py`. That is an original kept byte-identical
for the witness package, so it was not edited. My pass-2 change had excluded it from ruff but
not from mypy, and my local check ran the CI mypy target list rather than `make verify`.
Fix: a `[[tool.mypy.overrides]]` `ignore_errors` entry for the three recovered module names, with
no byte change to the originals. Local `make verify` on the clean committed tree: **exit 0, 7/7 PASS, dirty=false**.
Lesson recorded: run `make verify` (the full gate), not a subset, before pushing.

## J. Original CGIR package recovered from Drive (Section 2), run module by module

Source: Google Drive folder `1r0yQrIHmVouDASWE-dV9cJ8PxuZVmQpT`, unsuffixed copies. Each file's
size equals its Drive `fileSize`. IDs and SHA-256: `hashes/drive_cgir_originals.sha256.tsv`.
The Drive `cgir_gate.py` is **byte-identical** to the Dropbox copy (`7f88abeb…`) that failed in §D.
Each module ran in its own fresh copy of the folder, using the owner's 2026-12-04 permission to
execute recovered code. Logs: `test_results/cgir_original/`.

| Module | Self-test |
|---|---|
| cgir_types | 21/21 |
| cgir_core | 24/24 |
| cgir_validator | 25/25 |
| cgir_determinism | 18/18 |
| cgir_ledger | 24/24 |
| **cgir_gate** | **21/21** (was 1/21 on the salvage reconstruction, §D) |
| cgir_signal_algebra | 29/29 |
| guardian_slot | 28/28 |
| hashchain | 29/29 |
| receipt | 25/25 |
| watcher_a / watcher_b | 12/12, 9/9 |
| council_resolver | 21/21 |
| aegis_cesk | 20/20 |
| tau_baseline_generator | 26/26 |
| test_watcher_council | 30/30 |
| **test_full_pipeline** (INT-01…22) | as found: **cannot run** (needs the full `cgir_guardian_bridge`, not in the Drive folder). With the full bridge from Dropbox `/motherload/03_GOVERNANCE_KERNEL/cgir_guardian_bridge.py` (22,494 B, content_hash `5b3cb066…`, SOTERION header): **21/22**. INT-20 fails: `No module named 'acbf_vm'` (not located; custody gap, not a code defect) |
| cgir_guardian_bridge (full, motherload) | 12/12 |

Total without the pipeline: 375 checks, 0 failures, in 17 modules; plus bridge 12/12 and pipeline 21/22. Each module was run separately; none ran with another's state.

**Located:** INT-16 and INT-17 are in `test_full_pipeline.py`. The β₁ cap is `BETA_1_CAP = 0.045`
in `cgir_signal_algebra.py` and `BETTI_1_CAP = 0.045` in `guardian_slot.py`. The drift detector:
`drift_detector.py` has 4 identical 5,840 B copies (Dropbox content_hash `59eae779…`) plus a
SOTERION-header variant (`/motherload/04_SAFETY_DETECTORS_EVALS`, 8,842 B). Neither contains a
β₁ cap; drift thresholds live in the signal algebra (`DRIFT_TH = 0.12`).
`SALVAGE_RECEIPT.md` (`/Cathedral/from_cathedral_2`, 6,486 B) describes `cathedral-dual-2`. It
explicitly withholds "automatic injection or drift detection" and does not mention INT-16/17.

Adversarial probe on the originals: `counterexamples/cgir_original_probe.py` → `.tsv`. See
COUNTEREXAMPLES §9.

## K. Section 4 campaign: protected commit (Weaver--Cathedral- `core/authority`, @ `c78b90b`)

Probe: `counterexamples/protected_commit_probe.py`, output in `protected_commit_probe.tsv`. The
same probe under `python3 -O` gives `protected_commit_probe_O.tsv`, identical except the flag
row. Every case uses a fresh SQLite file in scratch, and the checkout is not written.

| ID | Campaign item | Observed | Verdict |
|---|---|---|---|
| A1 | Unauthorized principal admission | COMMITTED for `principal:mallory-unregistered` | **gap**: the owner keeps no principal registry; any principal an issuer names is admitted |
| R1 | Revocation authority | COMMITTED when the caller passes the stale epoch 0 | **gap**: the revocation epoch is a caller argument, not owner state |
| R2 | Unauthenticated revocation | REJECTED when any caller passes epoch 1 | the check works, but whoever calls decides the epoch (anyone can revoke or un-revoke) |
| T1 | Caller-controlled time | expired grant COMMITTED when the caller passes an old `now` | **gap**: no trusted clock at the owner (T1b, true `now`: rejected ✔) |
| N1 | Duplicate nonces | two grants with the same nonce both COMMITTED | nonce is not tracked; single use rests on `grant_id` (PRIMARY KEY), which holds |
| G1 | Authorization replay on another operation | REJECTED `proposal_digest_mismatch` | ✔ |
| D1–D3 | Stored-result disclosure through retries | ALREADY_COMMITTED with the stored result for an **all-zero signature**, a **different principal**, and a revoked epoch | **gap**: exact retries return pre/post values, journal_seq, issuer and external status **before** any authentication |
| W1 | Whole-database rollback | after restoring the pre-commit DB file, the same grant COMMITS again | **gap**: single use is only as durable as the local file; needs an external consumption witness (PO-07) |
| C1 | Concurrent admission (8 threads, same grant) | 1 COMMITTED, 7 ALREADY_COMMITTED, counter = 1 | ✔ |
| E1 | External-effect duplication | second `dispatch_id` for the same outbox REJECTED `dispatch_id_conflict` | ✔ |
| O1 | Verification under `python -O` | owner behaviour identical; `core/authority/tests` 237 passed under both | ✔ for the owner. pytest still enforces asserts in test modules under `-O`: a must-fail control fails both ways. The demo `verify.py` scripts remain affected (§7) |

Not yet covered here: crash recovery beyond the repo's own `_crash_at` tests (which pass), RES-001
(no source for it found in this session), and the historical negative controls.

## L. Section 5: Chronicle hardening candidate (cathedral-verified `483cc6a`, draft PR #19, NOT FOR MERGE)

A derived copy lives in `cathedral-verified/chronicle_candidate/`. Canonical `chronicle/` is unchanged,
which `run_checks.sh` step 4 checks against `origin/main`.

Environment: Python 3.13.18, cryptography 50.0.2, rfc8785 (site-packages).

Commands:
- `./run_checks.sh`: PASS.
- `python3 test_chronicle_hardened.py`: 37/0, exit 0.
- `python3 -O test_chronicle_hardened.py`: 37/0, exit 0.

Must-fail controls:
- A content-hash-disabled mutant of the candidate exits 1, also under `-O`.
- A corrupted expectation table makes `run_checks.sh` exit 1.

Before/after table: `test_results/chronicle_candidate_before_after.tsv`. Log:
`test_results/chronicle_candidate_run.log`. Interpretation: COUNTEREXAMPLES §11.

## M. C7 remediation evidence (sandbox; canonical not modified)

Command: `python3 -I remediation/c7_chronicle_exit/c7_evidence.py /home/user/cathedral-verified/chronicle remediation/c7_chronicle_exit`
Environment: Python 3.13.18.
- The original and patched harnesses were each run on 6 mutants, with and without `-O`. Output: `c7_evidence.tsv`.
- `git apply --check` on cathedral-verified @ `483cc6a`: clean. Not applied.
- The M3 non-equivalence probe is in `m3_nonequivalence.tsv`.

## N. C7 and C8 applied: combined campaign

Branch `claude/chronicle-c7-c8-tests-*`, commits `c6bbfa7` (C7) and `b2ac429` (C8). Draft PR #20.
The campaign compares the original, C7 and C7+C8 harnesses against M0–M5 and Z0, with and
without `-O`. All 14 rows meet the requirement. Output: `remediation/c7_c8_applied/campaign.tsv`.
`chronicle.py` is unchanged from `main`.
