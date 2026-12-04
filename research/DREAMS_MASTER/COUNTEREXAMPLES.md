# Counterexamples and failures (preserved, not fixed)

Fixing these belongs to Section 5 ("Resolve Chronicle rollback and replay vulnerabilities")
and needs approval before any original is changed. They are recorded here so they cannot
be lost.

## 1. Chronicle hash-chain ledger: rollback and anchoring

Target: `cathedral-verified/chronicle/chronicle.py` (the latest version of the lineage, see
TEST_LEDGER §C). Probe: `counterexamples/chronicle_rollback_probe.py`. Raw output:
`counterexamples/rollback_probe.tsv`. Reproduce:
`python3 -I counterexamples/chronicle_rollback_probe.py <path-to>/cathedral-verified/chronicle`

| ID | Scenario | Observed | Safe behaviour | Severity |
|---|---|---|---|---|
| C1 | `verify()` on a chain truncated 10→6 | **accepted** | reject | Docstring says "Detects ANY tampering". That overclaims: `verify()` alone cannot see tail truncation. The module's own comment on `make_anchor` acknowledges the gap. **Doc defect.** |
| C2 | `verify_against_anchor` after truncation below the anchor | rejected | reject | ✔ anchor works for this case |
| C3 | Rollback **to** the last anchor (entries appended after the anchor are dropped) | **accepted** | reject | **Real gap.** Anything written after the most recent anchor can be silently rolled back. Closing it needs an anchor per append, or a witness-held counter. |
| C4 | Honest chain grown 6→10, checked against anchor@6 | **rejected** | accept (prefix-consistent) | **Liveness defect.** `verify_against_anchor` requires `count == anchored count`. Old anchors therefore turn into false alarms as soon as the ledger grows. A prefix check (entry[count-1].hash == anchored head) would accept honest growth and still catch rewrites. |
| C5 | Two different 5-entry forks | both pass `verify()` | detectable only with an external witness | Expected for a single-party hash chain; listed for completeness (equivocation) |
| C6 | `merkle_root()` of 3 entries vs. the same 3 plus a duplicated last entry | **equal roots** | distinct roots | The duplicate-last-node pattern (same shape as CVE-2012-2459). Here it is **contained**: C6b shows `verify()` rejects the duplicated chain (index mismatch), and the anchor also binds `count`. It becomes a risk only if `merkle_root` is ever used alone, e.g. for inclusion proofs. |

## 2. Weaver_Os `make test-hw` undeclared dependency

See TEST_LEDGER Note 1. Severity: low (developer ergonomics; CI does not run that step).

## 3. Naming hazard in the MMR recovery folder

`/PROJECTS/CHRONICLE_MMR_RECOVERY/chronicle_mmr_reference-1.py` (17,110 B) is **byte-identical
to the canonical reference inside both zips**. The unsuffixed `chronicle_mmr_reference.py`
(3,969 B) is a different file: the **Phase-1 navigation module** (no hashing), whose self-test
passes (TEST_LEDGER §E). A reader choosing "the one without `-1`" as "the engine" would pick
the wrong one. Recorded, not renamed.

## 4. Negative results that confirm the verifiers have teeth

These are kept as evidence that the checks can fail:
- MMR `verify` rejected all 6 single-point corruptions (1 CSV root, 5 fixture fields).
- The conformance harness rejected a Rust build with the `0x00` leaf domain removed.
- Weaver_Os adversarial corpus: all 6 adversarial fixtures rejected with the expected failure code.

## 5. CGIR gate (`cgir_gate.py`, 14,094 B and 14,462 B variants)

Details and logs: TEST_LEDGER §D. Nothing was fixed.

| ID | Finding | Severity |
|---|---|---|
| G1 | On the `cgir.py` reconstruction, `evaluate()` **raises `AttributeError`** on every path that should return BLOCK (ERROR and CRITICAL signals). ALLOW paths work. The result is fail-closed **only if** every caller treats an exception as a denial; a caller that catches broadly and defaults to proceed would fail open. Relevant to DREAMS PO-12 (fail-closed integration). | **High** for any integration built on the reconstruction |
| G2 | The reconstruction claims to supply the gate's types but lacks `Signal.id`, `NodeType`, `add_signal()` and the gate's `Edge` shape. It is a different API, not a recovery of the original. | Provenance |
| G3 | `_test_warning_signal_allows` is defined twice (lines 159 and 323); the first is shadowed, so 22 tests are written and 21 run. | Low (test hygiene) |
| G4 | Module docstring says "CRITICAL → BLOCK, otherwise ALLOW"; the code also blocks ERROR. The code is the stricter of the two. | Low (doc defect) |
| G5 | As found, neither gate variant imports: the recovered stub `cgir_types.py` (680 B) has no `GateDecision`. | Custody: originals unrecovered |

## 6. Witness-package harness: false green (my own bug, kept)

My first `run_witness.sh` reported the negative control as exit 0. Cause: `${PIPESTATUS[0]}`
read after a `( … | tail -1 )` subshell returns `tail`'s status. Fixed with `pipefail` and
per-step `$?`; the corrupted-CSV run then exits 1 as required. Log kept:
`test_results/mmr/witness_package_dryrun1_FALSE_GREEN_harness_bug.log`. Relevant to the
Chronicle-hardening item "false-green test exit codes": the same failure shape can hide in
any shell harness, so each harness needs a must-fail control.

## 7. Demo verifiers that pass under `python -O` (false green)

`Weaver--Cathedral-/forge/demos/external_effect_001/verify.py` (13 checks) and
`protected_effect_001/verify.py` (15 checks) do **every** check with `assert`, including the
manifest SHA-256 comparison. `python -O` strips asserts. Observed (TEST_LEDGER §G):

| Bundle | Tamper | `python3` | `python3 -O` |
|---|---|---|---|
| external_effect_001 | `remote_apply_count` 1→2 | exit 1 ✔ | **exit 0, "verified"** |
| protected_effect_001 | `grant.json` +1 byte (digest mismatch) | exit 1 ✔ | **exit 0, "verified"** |

Severity: **medium**. The default invocation is safe; any runner that sets
`PYTHONOPTIMIZE` or `-O` turns the verifier into a constant "verified". Same class as the
Chronicle-hardening item "false-green test exit codes". Fix (not applied): explicit
`if not cond: fail(...)` checks with a non-zero exit, plus a must-fail control run under
`-O`. The only `assert` in a Weaver_Os verifier path (`weaver_verifier/state.py:189`) follows
an explicit `if not verdict.ok: return _refused(...)`, so it only narrows types and is not affected.

## 8. `worm_ledger.py` (Dropbox root): tail truncation passes `verify()`

The docstring says "Nothing can be unlogged" and "Modifying any entry breaks all subsequent
hashes". The second statement holds; the first does not. Dropping the last 4 of 10 entries
leaves a chain that `HashChain.verify()` accepts (`counterexamples/worm_ledger_truncation_probe.py`,
output in `.tsv`). This is the same class as Chronicle C1, in a separate lineage, so it is a
pattern rather than a one-off. Every hash chain here needs an external head/count witness to
meet DREAMS PO-07. Severity: **high** for its stated use (post-incident audit), since the most
recent decisions are exactly the ones that can be removed.

## 9. Original CGIR package (Drive): fail-open on NaN, boundary disagreement, vacuous INT tests

Probe output: `counterexamples/cgir_original_probe.tsv`. Context: TEST_LEDGER §J.

| ID | Finding | Severity |
|---|---|---|
| N1–N4 | `cgir_signal_algebra.evaluate` rates a reading with **NaN** τ, drift, β₁ or confidence as **INFO**. Every threshold check is a `<`/`>=` comparison, and every comparison with NaN is false. | **Critical** for a safety gate: a failed sensor produces the "all clear" signal |
| N5–N7 | `guardian_slot` returns **EXECUTE** for NaN τ, β₁ or CBF margin. Its hard KILL checks have the same comparison pattern. | **Critical** (same cause) |
| **FB1–FB5** | **End to end.** Through the full original pipeline (signal algebra → watchers → council → AEGIS → CGIR gate → guardian slot, via the full `cgir_guardian_bridge`), a NaN in τ, drift, β₁, χ or confidence returns **EXECUTE with `is_safe_to_execute=True`**. A boundary β₁ = cap correctly returns BLOCK (FB6). Probe: `cgir_full_bridge_nan_probe.py` → `.tsv`. | **Critical**: no layer of the stack validates its numeric inputs, so one failed sensor produces authorized execution |
| B1/B2 | At exactly β₁ = 0.045 the signal algebra says **ERROR** (`>=`) but `guardian_slot` says **EXECUTE** (`>`). The two layers disagree on the boundary. | Medium |
| I16/I17 | INT-16 and INT-17 assert only that *some* `SlotDecision` is returned ("Either outcome is valid"). They would pass if a drift or β₁ breach produced EXECUTE. INT-16's docstring ("passes if ERROR") also contradicts the gate, which blocks ERROR. | Medium (vacuous tests) |
| H1 | `hashchain.HashChain.verify()` accepts a chain truncated 10→6. This is the third lineage with this defect (Chronicle C1, worm_ledger §8). | High for audit use |
| S1/S2 | The Dropbox `cgir_guardian_bridge.py` **stub** returns EXECUTE when `confidence` is missing (defaults to 1.0) or NaN, with the reason text "No CRITICAL or ERROR signals" although it inspects no signals. | High if the stub is ever wired in |
| G1 (update) | The BLOCK-path `AttributeError` of §5 is **specific to the salvage reconstruction**. The original gate blocks ERROR and CRITICAL correctly on the original types (21/21). | Resolved as provenance |

## 10. Protected commit: what the owner trusts its caller for

Details: TEST_LEDGER §K. The owner verifies the grant signature, digest binding, expiry window,
epochs and single use **correctly against the values it is given**. The gaps are about who
supplies those values.

| ID | Gap | Severity | DREAMS PO |
|---|---|---|---|
| T1 | `now` is a caller argument, so an expired grant is accepted by passing an old time | **High** | PO-07 |
| R1/R2 | `current_revocation_epoch` and `current_policy_epoch` are caller arguments: no authenticated revoker, no owner-held epoch | **High** | PO-01, PO-02, PO-07 |
| W1 | Restoring the DB file re-enables a consumed grant | **High** | PO-07, PO-08 |
| D1–D3 | Exact retries skip all authentication and return the stored result (forged signature, other principal, revoked epoch) | Medium (disclosure; no second effect) | PO-03, PO-12 |
| A1 | No principal admission list at the owner | Medium (the issuer is the sole trust root) | PO-01 |
| N1 | Nonce present in the signed grant but never checked for reuse | Low | PO-05 |

## 11. Chronicle: before / after the hardening candidate, and the new C7

Source: `cathedral-verified/chronicle_candidate/probe_before_after.tsv` (copy in
`test_results/chronicle_candidate_before_after.tsv`).

| ID | Canonical | Candidate | Note |
|---|---|---|---|
| C1 | `verify()` accepts truncation | still accepts with `verify()` alone; `verify(expected_count=…)` rejects | The docstring no longer overclaims. Truncation is undetectable without outside knowledge, so this is a limit, not a fix |
| C2 | rejected | rejected | |
| C3 | rollback to the last anchor accepted | rejected by a `Witness` holding a later signed anchor (monotonic `seq`) | A model: real protection needs a witness independent of the operator. Entries after the latest anchor stay exposed |
| C4 | honest growth rejected | accepted (prefix head plus v2 Merkle root of the prefix) | Liveness defect closed in the candidate |
| C5 | equal-length forks indistinguishable | the witness refuses the second fork | |
| C6 | Merkle duplicate-last ambiguity | v2 RFC 6962-style root distinguishes | v1 `merkle_root` kept for compatibility |
| **C7 (new)** | `chronicle/test_chronicle.py` prints `FAILED: 2` and **exits 0** for a mutant with the hash check disabled, also under `-O` | the candidate suite exits 1 | CI `verify` in cathedral-verified **cannot go red**. Same class as §6/§7. Severity **medium-high** for assurance use. Recorded, **not fixed** in the canonical file |

The candidate remains E2-scoped, AI-authored and unreviewed. Nothing is promoted.

## 12. C7 remediation prepared; C8 coverage gap

See `remediation/c7_chronicle_exit/README.md`. A two-line patch makes the canonical Chronicle
suite exit 1 on any failure, or when no check ran. Results with the patch:
- The unmodified implementation still exits 0.
- The M1, M2 and M4 mutants now exit 1, also under `-O`.

The patch is **not applied** to cathedral-verified.

**C8 (new):** the index-check mutant M3 survives the suite, and it is not equivalent. A
tampered last-entry index with its hash recomputed is rejected by the canonical code and
accepted by the mutant. Severity: low. The gap is in coverage; the check itself works.
Recorded, not fixed.

The forwarded Pass 6 assessment also mentions folders `dreams-p6-engineering_2026-12-04/` and
`dreams-p6-recovery_2026-12-04/`. Neither is present in this session's environment, so their
contents are **unverified here**. Weaver--Cathedral- PR #21 @ `a8b1b1b3` ("TX-AUTH-001 live
authority revocation race") does exist.

## 13. C7 and C8 applied (owner-approved, bounded)

Both are on a dedicated branch in cathedral-verified, as separate commits, in draft PR #20 (not
merged). Details: `remediation/c7_c8_applied/`. With both applied:
- M1–M5 and the zero-check harness Z0 exit non-zero, with and without `-O`.
- The unmodified implementation exits 0 (17/0).
- M3, the mutant that survived C7 alone, is killed.

Same root defect, second instance: the Dropbox recovered copy of the Chronicle tests (EC-01 in
the owner's other track, `030f427a`). It is not touched here.
