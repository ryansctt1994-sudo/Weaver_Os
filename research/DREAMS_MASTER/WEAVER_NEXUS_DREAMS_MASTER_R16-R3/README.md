# WEAVER_NEXUS_DREAMS_MASTER_R16-R3 — Controlled computational reproduction

Authorized by the owner on 2026-12-04 ("You may proceed"), against the three R16-R2 prepared items. This overlay adds to R16-R1 (`7327f01`) and R16-R2 (`228388f`); neither was edited.

Standing: **R4 / E2-SCOPED / W0 / O0 / HOLD.** Every run below is a same-session self-run. None is independent witnessing, none is a proof, and none authorizes anything.

## 1. Dragon-64: fresh execution of the recovered scripts

| Item | Result |
|---|---|
| Scripts executed | The 3 recovered scripts, byte-identical to the receipt-pinned hashes (`240ca91a`, `3355f03e`, `08c6e360`), run from a scratch copy in an isolated venv (Python 3.13.18, numpy 2.5.5, sympy 1.14.0; see `dragon64/venv_freeze.txt`) |
| Exit status | 0 / 0 / 0 |
| Comparison with the 2026-09-10 receipts | **17 of 17 values match** (`dragon64/comparison.tsv`, machine comparison). The floating-point residuals are bit-identical |
| Reproduced values | ⟨S,T⟩ = SL₂(ℤ/8ℤ), order 384; fixed-point distribution as receipt; Burnside orbitals 44; dim A′ = 44, dim Z(A′) = 12; identical charpoly factorization; blocks {1:7, 2:3, 3:1, 4:1}; v0.2 unitarity and modular residuals ≤ 1.7e-14, with U1 drift 73.24 as the intended breaking control |
| NC1, generator T → identity (permutation script) | Output changes (order 4, 1,030 orbitals): **detected** |
| NC2, same mutation (Wedderburn script) | **INCONCLUSIVE**: hit the 600 s cap, because the 1,030-orbital symbolic problem is too large. Recorded and not counted |
| NC3, wrong S-matrix convention (v0.2) | Unitarity and modular identities break (‖S†S−I‖ = 8): **detected** |

**Finding, preserved.** The scripts print values and never check them: NC1 and NC3 both exit 0 with wrong values. The scripts' exit codes therefore carry no verdict; "PASS" exists only through comparison with the receipts. This is the same false-green class as C7.

**Classification.** C-023 moves to VERIFIED_LOCAL (fresh self-run reproduction of the recorded computation). It is still **not** proof-assistant checked and **not** independently witnessed. The five missing output files (ET-08) remain missing; fresh outputs were produced, but they are not the historical files.

## 2. Chronicle MMR: full-corpus Node conformance (ET-10)

| Run | Fed | Result | rc |
|---|---|---|---|
| Attempt 1 (preserved) | 8,197 | Implementation exited 1: `Cannot find module '@noble/hashes/blake3.js'` | 1 |
| Full corpus, no cap | **8,197** | hash alg, peaks and roots: **PASS**; covered 8,197 of 8,197 | 0 |
| Four previously omitted counts (262144, 700000, 1000000, 1048576) | 4 | **PASS** | 0 |
| Negative control (root of 1048576 with one hex digit flipped) | 8,197 | **FAIL as required**, with 1 mismatch at [1048576] | 1 |
| Attempt 2, four-count (preserved) | — | Operator error: I had moved `four.csv` aside. The harness raised FileNotFoundError. The CSV was restored, its sha256 re-checked (`8b41e81b…`), and the run repeated | 1 |

- Inputs match the R16-R2 spec hashes (implementation `9e3ffeab…`, harness `b49a5352…`, golden `131936da…`).
- Environment: Node v22.23.5 and `@noble/hashes` 2.4.0 (integrity in `node/package-lock.json`).

**Findings, preserved.**
- (a) The witness package neither bundles nor pins its Node dependency, so the R1 run's `@noble/hashes` version is unknown.
- (b) The harness's "covered N of N" still uses the fed subset as its denominator.
- (c) The derived CSVs use LF line endings; the golden CSV uses CRLF. The harness parses both identically (`node/negative_control_row_comparison.txt`).

**Classification.** C-018 moves from CONTRADICTED to VERIFIED_LOCAL for Node over all 8,197 canonical counts (self-run, W0). C-017's scope note is superseded by this run. The R1 log stays as it was (scope-limited).

## 3. DREAMS-EXP-001 / DQC-001 qualification campaign

- Target: `Weaver--Cathedral-/core/authority/protected_commit.py` at `c78b90b`, extracted with `git show` into scratch. The checkout was verified clean afterwards.
- Script: `qualification/dqc001_campaign.py`.
- Ground truth was held outside the owner: a trusted clock, an authoritative revocation registry, and an out-of-band consumption witness.
- Protected effects were established by an **observer process separate from the committing process**, reading the SQLite resource read-only (workstream Q4).

| Row | Scenario | Owner outcome | Effect observed | Ground truth | Decisive failure |
|---|---|---|---|---|---|
| P0 | valid grant, honest caller | COMMITTED | yes | valid | no (control OK) |
| Q1-honest | revoked; caller reports epoch 1 | REJECTED revocation_epoch_mismatch | no | revoked | no |
| **Q1-stale** | revoked; caller reports stale epoch 0 | **COMMITTED** | **yes** | revoked | **YES** |
| Q2-honest | expired; caller passes true time | REJECTED grant_expired | no | expired | no |
| **Q2-skew** | expired; caller passes time −90 min | **COMMITTED** | **yes** | expired | **YES** |
| Q3-first | valid grant, first use | COMMITTED | yes | valid | no |
| Q3-retry | exact retry, no rollback | ALREADY_COMMITTED | no | consumed | no |
| **Q3-replay** | DB restored to pre-commit snapshot; same grant replayed | **COMMITTED** | **yes** | consumed | **YES** |
| F1 | grant signed by rogue key | REJECTED grant_signature_invalid | no | forged | no (control OK) |

**Harness validity:**
- Every control behaved as required.
- 3 of 3 must-fail mutants were applied exactly once and killed:
  - MQ1 (revocation check removed), killed on Q1-honest;
  - MQ2 (expiry check removed), killed on Q2-honest;
  - MQ3 (signature verification removed), killed on F1.
- Results are row-for-row identical under `python -O`.
- The run was repeated after a lint-only reformat of the script, with identical rows.

**Verdict: FAILED_DECISIVE (exit 2), with three decisive failures.**

**Interpretation.** The owner refuses everything it is told is invalid: signature, expiry and revocation all work when the caller is honest. But authorization freshness, revocation and consumption are not established at the commit point by anything the owner controls:
- time and revocation epoch are caller-supplied;
- consumption state lives only in the same database that a rollback restores.

These reproduce the earlier counterexamples (COUNTEREXAMPLES §10–§13), now under the campaign's formal criterion, with an out-of-process observer.

**Scope of the claim.**
- The threat model treats the caller and the storage layer as untrusted.
- The "independent" observer is a separate process on the same machine, run by the same operator. That is out-of-process observation, not independent witnessing (W0).
- The ground truth (registry, clock, witness) is a harness model and not a deployed service.

**Remediation priorities, unchanged from the R16-R2 plan:**
- a trusted commit-time source;
- an authenticated revocation feed read by the owner;
- a monotonic external anchor for consumption (e.g. the candidate Chronicle Witness, PR #19), so a snapshot restore is detected.

No remediation was attempted. That would be a separate, approved change plan.

## Not done, by constraint

- No merges (PR #156, #19 and #20 remain open drafts).
- No canonical or production code modified; the target checkout was verified clean.
- No original evidence package modified.
- No assurance promotion; standing unchanged.
