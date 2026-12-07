# R16-R2 — Classification ambiguity review

The R16-R1 categories (VERIFIED_LOCAL, VERIFIED_ARTIFACT, REPORTED_EXTERNAL, HISTORICAL, PROPOSED, CONTRADICTED, UNRESOLVED) mix four different questions in one label. R2 separates them into four axes, which are now explicit columns in `CLAIM_REGISTER_DELTA.csv`.

| Axis | Question it answers | Does NOT answer |
|---|---|---|
| **Artifact integrity** | Are these the exact bytes the record refers to (sha256, content_hash, pinned-hash match)? | Whether the content is correct |
| **Historical record** | Does an original record state that a check was run and what it found? | Whether that run was sound, or whether it would pass today |
| **Fresh reproduction** | Did this session re-execute the check and observe the result? | Independence: same-operator reruns stay W0 |
| **Independent witness** | Did a separate operator, environment and toolchain reproduce it? | Mathematical truth (tests are not proofs) or authorization |

## Ambiguities found in R1 labels

| R1 label | Ambiguity | R2 handling |
|---|---|---|
| VERIFIED_ARTIFACT | Used both for "file exists and hashes" and for "log shows a pass" | Split into integrity + historical record. E.g. C-023 Dragon-64 now has integrity = yes (pinned hashes match) and historical = yes (receipts), with fresh = no and independent = none |
| VERIFIED_LOCAL | Could be read as "true" | Means a fresh reproduction in this session only. It never implies independent witnessing or proof |
| UNRESOLVED | R1 used it for "not inspected", which is how C-021 came to be misclassified | UNRESOLVED now means "searched or inspected, and the evidence is insufficient". An item not inspected is labelled NOT-INSPECTED |
| REPORTED_EXTERNAL vs HISTORICAL | C-026 was REPORTED_EXTERNAL from a catalog line. Once the original record (the Alpha-Omega matrix) was found, it became HISTORICAL | REPORTED_EXTERNAL = a secondary mention only. HISTORICAL = the original record was read |
| CONTRADICTED | Used both for "the claim is false" and for "the claim's scope is not supported" (C-018 is a coverage gap, not an observed mismatch) | R2 keeps CONTRADICTED but adds the cause in a note. Readers must not infer that the implementation fails |

## Invariants kept

- A matching hash is not evidence acceptance.
- A passing test is not a mathematical proof.
- A mathematical proof is not execution authorization.
- An "UNRESOLVED" in this session does not mean the underlying research is false or nonexistent.
- No R2 reclassification promotes assurance. C-021 and C-023 change label because evidence was **read or located**, not because anything was re-run.
