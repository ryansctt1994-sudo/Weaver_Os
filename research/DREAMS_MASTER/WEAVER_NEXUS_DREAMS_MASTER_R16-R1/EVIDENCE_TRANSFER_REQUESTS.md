# Evidence transfer requests

These are requests to the session or owner that holds each package. We do **not** reconstruct any
missing original from summaries and present it as recovered evidence. A transfer does not establish
the correctness of every claim inside it. Each package needs: original files, a SHA-256 manifest,
the command used to produce each result, and the toolchain versions.

| Request | Package | Needed for | Claims |
|---|---|---|---|
| ET-01 | Pass 6 engineering package `dreams-p6-engineering_2026-12-04/` (all files and checksums) | Approval matrix, Q1–Q10, VT specs | C-035 |
| ET-02 | Pass 6 recovery package `dreams-p6-recovery_2026-12-04/` | Omega/witness inventory, Sentinel options | C-036, C-037 |
| ET-03 | Cathedral R13 archive identity, custody and inventory | Inventory claims | C-029 |
| ET-04 | Cathedral R14 requirements, lineage, adjudication | Frontier adjudication | C-029 |
| ET-05 | Weaver R15 consolidated package and R15 review transfer | Source reconciliation | C-030 |
| ET-06 | Weaver Nexus Evidence Register | Historical formal records | C-026–C-028 |
| ET-07 | K22-PROOF-CLOSURE-001 (Lean sources, replay logs, manifest) | K22 closures | C-024, C-025 |
| ET-08 | Formal mathematics consolidation incl. Dragon-64 computation scripts and outputs | Dragon-64 corroboration | C-023 |
| ET-09 | Hardware simulation log with the cycle count and mismatch count | 13.2M-cycle claim | C-022 |
| ET-10 | Full-corpus Node MMR run (all 8,197 counts) with the implementation revision | Cross-language claim | C-017, C-018 |
| ET-11 | R16 candidate acquisition lists and identity reconciliation output | R16 figures | C-030 |
| ET-12 | EAL-AAP specification text | Protocol analysis | C-038 |
| ET-13 | DCT-001–012 namespace source | Obligation reconciliation | C-039 |
| ET-14 | Oct 11 closure-candidate verifier source | Closure analysis | G-06 |
| ET-15 | Provenance for the leaf-position correction (who derived it, when, against what) | Attribution | C-020 |
| ET-16 | Fresh Alpha-Omega Lean run and Assurance-Lab run with logs | Catalog NOT_RUN entries | C-026, C-027 |

Priority for owner review: ET-01 and ET-02 (they gate the Pass 6 priorities), then ET-10 and ET-15
(they resolve the two contradictions most likely to be cited).
