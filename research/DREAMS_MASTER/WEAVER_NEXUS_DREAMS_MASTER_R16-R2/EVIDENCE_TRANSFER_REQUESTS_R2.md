# R16-R2 — Evidence transfer requests (status update)

This file adds to R16-R1 `EVIDENCE_TRANSFER_REQUESTS.md` and does not replace it. Status vocabulary:

- **RESOLVED**: the original was located, its bytes were obtained and hashed, and the claim was rebound.
- **PARTIAL**: an original record was located, but part of the request is still outstanding.
- **LOCATED-NOT-TRANSFERRED**: the item is known to exist (a pointer, manifest or README was seen), but its bytes are not reachable.
- **NOT FOUND**: searches came back with nothing. This does not mean the item does not exist.

Searches covered:

- Dropbox: full-text and title search.
- Google Drive: title and fullText search.
- GitHub: code search, restricted to the five repositories in this session's scope (default branches only).

The GitHub code search returned 0 for every R13/R14/R15/R16/Pass-6 term. No positive control was run to confirm the search works, so a "NOT FOUND" from GitHub is weak (see ET-20).

| ET | Item | R2 status | What was found | Remaining |
|---|---|---|---|---|
| ET-01 | Pass 6 engineering package `dreams-p6-engineering_2026-12-04/` | NOT FOUND | No hit on "dreams-p6", "Pass 6", the approval matrix or VT specs in Dropbox or Drive | Owner transfer. C-035 stays UNRESOLVED |
| ET-02 | Pass 6 recovery package `dreams-p6-recovery_2026-12-04/` | NOT FOUND | as ET-01 | Owner transfer. C-036, C-037 stay UNRESOLVED |
| ET-03 | Cathedral R13 archive | NOT FOUND | — | Owner transfer |
| ET-04 | Cathedral R14 | NOT FOUND | — | Owner transfer |
| ET-05 | Weaver R15 package and review | NOT FOUND | Lead not read: Drive `WEAVER_CATHEDRAL_MASTER_SYNTHESIS_R3_2026-10-14.md` (15d5qEFx…), which predates R13 | Owner transfer |
| ET-06 | Weaver Nexus Evidence Register | PARTIAL | `Must-Keep Evidence Register.html` (R2-A13, 2026-10-04) recovered and read. It is a Drive audit of countable releases. It does **not** contain the Alpha-Omega / Assurance-Lab / Cathedral-gate figures of C-026–C-028, so it may not be the document ET-06 meant | Owner to confirm which register ET-06 refers to |
| ET-07 | K22-PROOF-CLOSURE-001 | PARTIAL | Two versions of the K22 Lean Proof-Status Ledger (R2-A10, R2-A11) recovered and read | Lean sources, the K22Kernel bundle with its SHA256SUMS, replay logs, and the "18/18" and "43/43" figures, which appear in neither ledger. Leads not opened: Drive K22 folders `1LPlyuvS…`, `1HZv_gtG…`, `1RQyk-aH…`, and Dropbox `lean-workers-union` zips |
| ET-08 | Dragon-64 scripts and outputs | PARTIAL | 5 receipts and 3 scripts recovered (R2-A01..A08). Every receipt-pinned script hash matches | Five referenced outputs not located: permutation results `10939a95…`, Wedderburn results `8d1df5c5…`, numerical commutant data `f9bc6920…` and results `29c1fdab…` (that receipt pins no script hash), and v0.2 data `1a9137b6…`. The numerical commutant script was not located. Leads not opened: Dropbox `Dragon64Core-v0.1.0.tar.gz`, `proofs-arena-dragon-kernel` zips |
| ET-09 | Hardware log with 13.2M cycles | NOT FOUND | — | C-022 stays UNRESOLVED |
| ET-10 | Full-corpus Node MMR run | SPEC PREPARED | Cause of the gap found: `--max 131072` excluded counts 262144, 700000, 1000000 and 1048576 | Execute `NODE_FULL_CORPUS_REPRODUCTION_SPEC.md` (R16-R3, needs approval) |
| ET-11 | R16 acquisition lists | NOT FOUND | — | Owner transfer |
| ET-12 | EAL-AAP specification | NOT FOUND | — | Owner transfer |
| ET-13 | DCT-001–012 source | NOT FOUND | — | Owner transfer. See `DCT_PO_CCS_RECONCILIATION.md` |
| ET-14 | Oct 11 closure-candidate verifier | NOT FOUND | — | Owner transfer |
| ET-15 | Provenance of the leaf-position correction | PARTIAL | Earliest located statement: Phase-2 corpus README, Drive createdTime 2026-08-18 (R2-A09) | Authorship and prior art: see ET-17 |
| ET-16 | Fresh Alpha-Omega and Assurance-Lab runs | PARTIAL | Alpha-Omega historical record recovered (R2-A12). Assurance-Lab package located; see ET-18 | No fresh run in R2. A fresh run requires approval |

## New requests

| ET | Item | Why |
|---|---|---|
| ET-17 | Prior-art check of P(j)=2j−1−popcount(j−1) against public MMR implementations and literature | To separate independent rediscovery from original derivation. I recall, without verification, that equivalent position arithmetic exists in published MMR code. No citation has been checked, so nothing is asserted |
| ET-18 | `assurance-lab-validation-evidence.zip`, sha256 `00bbfff3df9d5d5efd7b00a8608b5f2d9ff10ec000403479e25564a2f16e6f4e`, 226,923 B | The README in Dropbox says the zip was staged but **not uploaded**, because the Dropbox connector accepts text only. It contains RECEIPT.md, the counterexample reproducers and the discrepancy register. The same limit applies to the two WF-001 zips, `c8d65a55…` and `a13c1c84…` |
| ET-19 | Byte-level sha256 of the Alpha-Omega Evidence Matrix PDF, and a comparison with its "(1)" duplicate | Read only through text extraction. No byte hash yet |
| ET-20 | Positive control for GitHub code search, i.e. a term known to exist on a default branch | Without one, the 0-hit results cannot tell "absent" apart from "search not working" |
| ET-21 | Chronicle Phase-2 and conformance zips (Drive `1FUY9LT_…` 401,481 B, `1pZQwsRz…` 405,059 B) | Would show whether the Node implementation and its original run log are in the historical package. Not downloaded in R2 |
