# Contradictions and open gaps (R16-R1)

## Contradictions with prior statements

| ID | Earlier statement | Finding | Record |
|---|---|---|---|
| X-01 | "Node reproduces 8,193/8,193" read as full cross-language reproduction | Node run fed 8,193 counts; canonical set has 8,197. The denominator is the run's own input size. | C-017, C-018 |
| X-02 | Leaf formula called "corrected" and presented as a finding | Spec text says the prior rule was replay-falsified; origin of the correction is not established in our records | C-020 |
| X-03 | "C7/C8 remediation" in the Pass 6 summary | Candidate on draft PR #20, unmerged; canonical `main` is unchanged | C-001–C-003 |
| X-04 | Hardware "13.2M cycles, 0 mismatches" | Cited in a README; no log with that count located; testbench timing expectations differ in scale | C-022 |
| X-05 | "Grand Convergence" integration | Catalog states candidates NOT_IMPORTED, authority O0_WITHHELD, production PROHIBITED | C-041 |
| X-06 | "DCT-001–014" in an earlier overview | Transcription error; the namespace is DCT-001–012 and no source was located | C-039 |
| X-07 | Passing CI as evidence of correctness | CI for the Chronicle canonical suite passed while failures were present (C7); CI status is not verification | C-001 |
| X-08 | R16 inventory figures summed or presented as unique artifacts | Campaigns overlap; sums are invalid. Figures are UNRESOLVED without source bindings | C-029, C-030 |

## Open gaps (no contradiction; evidence absent or incomplete)

- **G-01** Original Pass 6 packages, not present (A-PASS6-ENG, A-PASS6-REC).
- **G-02** Cathedral R13/R14, Weaver R15, Evidence Register, K22 closure, formal consolidation packages (not located).
- **G-03** Full-corpus Node MMR run over 8,197 counts (A-NODE-FULL).
- **G-04** Dragon-64 source and recomputation.
- **G-05** Alpha-Omega Lean and Assurance-Lab fresh runs (catalog NOT_RUN).
- **G-06** EAL-AAP spec text; DCT-001–012 source; Oct 11 verifier source.
- **G-07** Chronicle canonical encoding decision (PO-05).
- **G-08** Authenticated freshness and rollback anchor (PO-07): design blocked on witness inventory.
- **G-09** `acbf_vm` (INT-20), `registry-6.json` (axis_guard), lattice-core v0.3: not located.
- **G-10** Sentinel-Substrate: tree 2 incomplete; `aegis-cesk` source not found.
- **G-11** Independent witnessing (W0) for every result.
- **G-12** Dropbox docx/html duplicate pairs without content hashes (6 pairs).
- **G-13** Protected-commit gaps C-009–C-011 remain open; no fixes applied.
- **G-14** CGIR NaN fail-open (C-005) and vacuous INT-16/17 (C-007) remain open.
