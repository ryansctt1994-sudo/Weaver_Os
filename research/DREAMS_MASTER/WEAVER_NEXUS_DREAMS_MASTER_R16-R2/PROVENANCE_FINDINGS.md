# R16-R2 — Provenance findings

Each finding keeps four questions apart: who **derived** it, what **implements** it, what **verified** it, and who **independently witnessed** it. If an item has no source, it says so. Nothing here was reconstructed.

## 1. MMR leaf-position formula P(j) = 2j − 1 − popcount(j − 1)

| Aspect | Finding | Evidence | Classification |
|---|---|---|---|
| Superseded rule | v1.0 handoff used P = 2j − bit_length(j); replay-falsified | README_CHRONICLE_MMR (R2-A09): "v1.0 formulas were replay-falsified" | HISTORICAL |
| Derivation (earliest located record) | Phase-2 corpus README states the corrected primitive | R2-A09, Drive createdTime 2026-08-18, sha256 `138274e1…` | HISTORICAL. Date of record only, not authorship |
| Who derived it | Not stated in any located artifact | — | UNRESOLVED |
| Originality vs prior art | Not established. Position arithmetic for MMR post-order is a known problem, and I believe, from unverified memory, that public MMR libraries contain an equivalent identity. Not checked | ET-17 | UNRESOLVED. **No originality claim may be made** |
| Implementation | `chronicle_mmr_reference.py` (`f7e400d1…`), `impl_chronicle_mmr.cjs` (`9e3ffeab…`), the Rust impl in the witness package | Repo, first committed in `fd54b2c` | VERIFIED_ARTIFACT (files exist and hash) |
| Verification (historical) | README: closed forms match the oracle over 50,000 leaves. Repo selftest log: exact over 200,000 leaves with 0 divergences; the old rule is wrong on 199,845 of 200,000 | R2-A09; `test_results/mmr/phase1_navigation_selftest.log` | VERIFIED_ARTIFACT (logs). Not re-run in R2 |
| Independent witness | None | — | W0 |

**Correcting R1:** C-021 was classified UNRESOLVED, but the selftest log in the repo supports the 200,000 / 199,845 figures, and 200,000 − 199,845 = 155. This was an R1 classification error. It is now recorded in `CLAIM_REGISTER_DELTA.csv`.

Neither 50,000 (README) nor 200,000 (selftest) is a proof for all j. The identity is a mathematical claim that still needs a written proof or a citation to one.

## 2. Dragon-64 / D(Z_8)

- **Derivation and verification records:** five receipts dated 2026-09-10 (R2-A01, A03, A05, A06, A07). Each states its own epistemic status:
  - the exact permutation receipt: "exact finite exhaustive computation; not proof-assistant checked";
  - the exact Wedderburn receipt: "exact reproducible computer algebra; proof-assistant verification not performed";
  - the numerical decomposition receipt: "should be confirmed symbolically";
  - the v0.2 receipt: "reproducible numerical verification ... analytic proofs remain separate".
- **Integrity:** the script hashes that the receipts pin (`240ca91a`, `3355f03e`, `08c6e360`) equal the sha256 of the recovered scripts, and the Drive and Dropbox copies agree. The v0.2 results hash equals the recovered verification JSON (`af893a86`).
- **Internal consistency:** dimensions 7·1 + 3·4 + 9 + 16 = 44 and centre 7 + 3 + 1 + 1 = 12 agree with the reported commutant dimension and centre. The order-384 enumeration is consistent with |SL2(Z/8)| = 384.
  - Caveat: I computed that group-order check myself. It is a known group-order formula, not something the receipt states.
- **Preserved non-pass values:** the v0.2 verification JSON records `U1_modular_drift = 73.24…`. The receipt labels it a "breaking_U1_positive_drift" check, i.e. an intended positive control. This must not be read as a failure, and it must not be dropped either.
- **Not done:** no script was executed in R2. Matching hashes show custody, not correctness. Fresh execution is R16-R3 and needs approval.
- **Missing:** see ET-08.

## 3. K22 / MOG

The two ledger versions, both dated 2026-10-03, show how the record evolved within that day:

- **v1:** the 3 MiracleOctadGenerator sorry lemmas are "Covered (mask level)".
- **v2:** the 3 are "Proved" verbatim in the Lean 4.8.0 + Mathlib project through the K22/Bridge modules.

Both versions are kept. Neither replaces the other.

The ledger's own claim boundary says these are self-run AI machine checks that "do not count toward E4 or N_independent".

Failures preserved from the ledger:
- 5 sorry lemmas are false as stated (3 formally refuted, 2 at decoder level);
- 2 lemmas hold only vacuously, because of a stub;
- 4 of 9 files fail to build, and 2 more can't be reached;
- the HexacodeGolay build ran out of memory at 6 GB;
- the THOR candidate fails to compile on 4.19.0 (one-token fix noted), and its GovernedStep premise is vacuous.

## 4. Alpha-Omega boundary (Evidence Matrix, 2026-10-27)

- **Historical record:** 124 root theorems from a fresh clone at `01e3291`, kernel-audited, with lean4checker replay. The 10 Mathlib and self-model theorems were checked at source level only.
- **Provenance:** IntrospectionTwin files are byte-identical to `fcc63c0`. LatticeCore is byte-identical to Weaver_Os PR #66 head `b162a7c` and was **never merged** to main.
- **E-1 boundary:** the proof governs the refusal only if the witness reader is honest. Corrupting `synthesizeWitness` (step F) flips the refusal while the proofs stay clean, and only tests catch it. The matrix states "Nothing here is independent yet: E2, W0."
- **Not done in R2:** no Lean build, and no byte hash of the PDF (ET-19).

## 5. Assurance-Lab

The package is located but not transferred (ET-18).

Its README classifies it as MIXED: 13 invocations, 2 INCONCLUSIVE because they hit resource caps, plus counterexample reproducers. None of C-027's headline figures (126 / 32 / 1,314,526 / 29,053,749) appears in the material that was read. C-027 stays REPORTED_EXTERNAL.
