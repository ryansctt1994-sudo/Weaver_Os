# R16-R2 — DCT / PO / CCS statement-level reconciliation

## Sources

| Set | Source | Identity | Status |
|---|---|---|---|
| DREAMS PO-01…12 | `research/DREAMS_MASTER/DREAMS_CANONICAL_BASELINE.md`, owner-supplied | In repo | Canonical set for this program |
| CCS PO-001…012 | `audit-package/formal/ccs/CCS_PROOF_OBLIGATIONS_v1.0.md` | sha256 `4628063f724c2bbb0e0cdd2dc87c0b412496511b4240c2af9c84a3ba14f2030e`, re-checked in R2 and unchanged since pass 2 | Candidate constitutional predecessor. Every item reads `Evidence: pending`. The TLA+ schema has not been run through TLC |
| DCT-001…012 | **Not located** (ET-13) | — | No statement text is available |

## Reconciliation result

1. **PO ↔ CCS:** the pass-2 comparison (`OBLIGATIONS_COMPARISON.md`, sha256 `4dd9dfad…`, commit `fd54b2c`) matched each pair on the meaning of its statement. R2 reconfirms its basis: the CCS headings PO-001 to PO-012 are present at lines 23–155 of the hashed source. The mapping is unchanged.
   - FULL: 0.
   - STRONG or STRONG-PARTIAL: 2 (PO-02, PO-06).
   - PARTIAL: 5.
   - WEAK: 3.
   - GAP: 2 (PO-05, PO-11).
2. **Ambiguity found in the pass-2 comparison (recorded here, not edited there):**
   - CCS PO-011 ("Liveness Under Admissible Progress": AcceptedEventuallyExecuted, RejectedEventuallyCleared, AmbiguityEventuallyHandled) is cited as a weak cover for DREAMS PO-09 in the mapping table. The same CCS item is also listed under "CCS obligations with no DREAMS counterpart". Both readings can't be primary.
   - Proposed resolution, for the owner to decide: PO-011 has **no DREAMS counterpart as a liveness property**. Its use under PO-09 is an incidental overlap: "eventual resolution" is not "effect completeness". PO-09 coverage stays WEAK either way.
   - CCS PO-012 and PO-002 appear in both tables too, but the comparison states the split explicitly ("non-contradiction half"; "only indirectly"), so those are not inconsistencies.
3. **DCT ↔ PO / CCS:** reconciliation is **not possible**. No DCT statement text was located in Dropbox, Drive or the five in-scope repositories.
   - R1 rule stands: DCT-001…012 **must not** be declared equivalent to PO-01…12 or to CCS PO-001…012 on the basis of count or numbering.
   - R1 X-06 stands: "DCT-001–014" was a transcription error. The namespace is 001–012.
   - Nothing here should be read as a DCT mapping.
4. **The word "covered":** throughout, "covered by CCS" means *stated in CCS*. It does not mean verified, and every CCS item is still `Evidence: pending`.

## What would close it

- ET-13: the DCT source document with its identity (location, sha256, date). Then repeat the same statement-level method across all three sets.
- An owner decision on the CCS PO-011 reading above.
