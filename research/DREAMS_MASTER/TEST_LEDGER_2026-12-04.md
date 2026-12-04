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

## D. Recovered: CGIR (Dropbox `/PROJECTS/CGIR_RECOVERY/`)

Not run. `cgir.py` is a self-described *salvage reconstruction* that imports `.canonical`
(present at Dropbox `/Cathedral/from_cathedral_2/canonical.py`, not yet fetched) and
supports a `cgir_gate.py` not in the recovery folder. See `BLOCKERS.md`.
