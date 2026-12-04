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
(3,969 B) is a different, smaller file. A reader choosing "the one without `-1`" would pick
the wrong one. Recorded, not renamed.

## 4. Negative results that confirm the verifiers have teeth

These are kept as evidence that the checks can fail:
- MMR `verify` rejected all 6 single-point corruptions (1 CSV root, 5 fixture fields).
- The conformance harness rejected a Rust build with the `0x00` leaf domain removed.
- Weaver_Os adversarial corpus: all 6 adversarial fixtures rejected with the expected failure code.
