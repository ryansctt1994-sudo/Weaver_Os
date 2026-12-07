# WEAVER_NEXUS_DREAMS_MASTER_R16-R2 — Evidence Recovery and Cross-Session Reconciliation

This overlay adds to R16-R1 (commit `7327f01`, preserved unchanged as the historical candidate baseline). Nothing in R1 was edited.

Standing: **PROCEED_WITH_ANALYSIS / CANDIDATE_UNRATIFIED / R4 / E2-SCOPED / W0 / O0 / HOLD.** No silent bridge. No silent promotion.

## Exactly what happened

**Discovered (located through search):**
- Dragon-64 receipts and scripts: Drive folder `1r0yQrIH…` and Dropbox `/motherload/02_FORMAL_PROOFS/`.
- K22 Lean Proof-Status Ledger, two versions (Dropbox).
- Must-Keep Evidence Register (Dropbox).
- Alpha-Omega Evidence Matrix PDF (Drive).
- Assurance-Lab validation package pointer (Dropbox `/WEAVER_NEXUS/Passing/GROK_BOT_EVIDENCE_2026-11-22/`).
- Phase-2 MMR corpus README (Drive).
- Leads not opened: the Lean campaign and audit zips, the K22 Drive folders, `Dragon64Core` tarballs, the MMR phase-2 and conformance zips, and `MASTER_SYNTHESIS_R3`.

**Inspected (read):**
- both K22 ledgers in full;
- the Evidence Register;
- the Alpha-Omega matrix (text);
- the Assurance-Lab README, plus the package's START_HERE and SHA256 manifest;
- all 5 Dragon-64 receipts;
- the MMR README;
- the R1 Node conformance log, the harness `cmd_run`, and the CCS source headings.

**Recovered (bytes obtained and hashed):** 15 artifacts are registered in `RECOVERED_ARTIFACT_REGISTER.csv`. Nine of them have byte copies in `recovered/`:
- the 5 Dragon-64 receipts;
- the 3 Dragon-64 scripts, stored as `.txt` and **not executed**;
- the MMR README.

**Integrity confirmed:**
- every script hash pinned by a Dragon-64 receipt matches the recovered script;
- the Drive and Dropbox copies are identical;
- the Dropbox content_hash checks out for every file downloaded from Dropbox;
- the CCS source still hashes to `4628063f…`.

**Reproduced:** **nothing.** No recovered code, Lean build or conformance run was executed in R2.

**Left unresolved:**
- Pass 6 packages (ET-01, ET-02);
- Cathedral R13 and R14, and Weaver R15 (ET-03..05);
- the 13.2M-cycle hardware log (ET-09);
- R16 acquisition lists, EAL-AAP, the DCT source, and the Oct 11 verifier (ET-11..14);
- the K22 Lean sources, 18/18 and 43/43;
- 5 Dragon-64 output files;
- the Assurance-Lab zip (not uploaded to Dropbox);
- formula authorship and prior art.

See `EVIDENCE_TRANSFER_REQUESTS_R2.md` (ET-17..21 are new).

## Key findings

1. **Node 8,193 vs 8,197.** The R1 Node run used `--max 131072`. The canonical counts 262144, 700000, 1000000 and 1048576 were never fed. A spec for the full corpus is prepared: `NODE_FULL_CORPUS_REPRODUCTION_SPEC.md`.
2. **C-021 was misclassified in R1.** The selftest log supports 200,000 exact and 199,845 wrong under the old rule, which leaves the 155. The label is corrected, and the error is recorded.
3. **Formula provenance.** The earliest located record is 2026-08-18, in the Phase-2 README. Authorship is not stated, and prior art is unchecked. **No originality claim is made.**
4. **Dragon-64.** The claim moves from UNRESOLVED to VERIFIED_ARTIFACT + HISTORICAL. It has not been reproduced, and it has not been proof-assistant checked.
5. **K22.** The record corroborates "3 closures", "5/5 controls" and existence-only 759. It does not support 18/18 or 43/43. The record also preserves 5 false sorry lemmas.
6. **Alpha-Omega.** 124/124 is a historical self-run record. LatticeCore was never merged (CONTRADICTED as integration). The E-1 witness-reader boundary is preserved as a counterexample.
7. **Assurance-Lab.** The package is MIXED, with 2 INCONCLUSIVE runs. The C-027 headline figures are not in the material read.
8. **DCT.** No source was found. The CCS PO-011 double-listing is recorded as an ambiguity.

## Files

| File | Purpose |
|---|---|
| `CLAIM_REGISTER_DELTA.csv` | Changed and new claims, with four separate axes: integrity, historical, fresh, independent |
| `RECOVERED_ARTIFACT_REGISTER.csv` | Location, source ID, sha256, content_hash, verification method and claim IDs |
| `EVIDENCE_TRANSFER_REQUESTS_R2.md` | ET-01..16 status, plus new ET-17..21 |
| `PROVENANCE_FINDINGS.md` | Formula, Dragon-64, K22, Alpha-Omega, Assurance-Lab |
| `NODE_FULL_CORPUS_REPRODUCTION_SPEC.md` | Prepared and not executed |
| `DCT_PO_CCS_RECONCILIATION.md` | Statement-level reconciliation |
| `CLASSIFICATION_AMBIGUITY_REVIEW.md` | Label ambiguities and the four-axis split |
| `QUALIFICATION_CAMPAIGN_PLAN_DREAMS-EXP-001_DQC-001.md` | Prepared and not executed |
| `recovered/` | Byte-exact copies (scripts renamed `.txt` so tooling won't reformat or execute them) |
| `VERIFICATION_RECEIPT.md`, `SHA256SUMS` | Integrity of this overlay |

## Not done, by constraint

- PR #156 and PR #20 were not merged.
- No production semantics, original evidence packages, repository permissions or constitutional standing were modified.
- No Dropbox or Drive file was changed. All access was read and download only.
- No missing original was reconstructed.
