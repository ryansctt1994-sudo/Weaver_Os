# CHRONICLE MMR — Phase-2 Reference & Conformance Corpus (v1.0.1)

This turns CHRONICLE's MMR claims from prose into **replayable receipts**. It exists
because the v1.0 handoff's "locked" formulas were replay-falsified (the position
formula was wrong on >99.9% of leaves). The code here is the **executable
specification**; where prose disagrees, the code wins.

## Reproduce (three commands)

```bash
python3 chronicle_mmr_reference.py selftest   # primitives vs an independent oracle
python3 chronicle_mmr_reference.py gen        # regenerate the golden corpus
python3 chronicle_mmr_reference.py verify     # re-derive & check every vector
```

`selftest` is 9 checks; `verify` ends in `CHRONICLE-VERIFY: PASS`. Both can fail:
corrupt any root in the CSV, or any sibling in a fixture, and `verify` exits 1.
Requires `python3` and (recommended) `pip install blake3`. Without blake3 it falls
back to BLAKE2b-256 and records that in every artifact — so vectors are only
comparable across runs using the **same** algorithm (shown in each file).

## What is now verified (by replay, here)

| Requirement | Claim | Status |
|---|---|---|
| PR-002 | post-order navigation: position, height, parent, sibling, peaks | **reproduced** — closed forms match the oracle exactly over 50k leaves |
| PR-004 | left-to-right peak bagging → root | **reproduced** — 8,197 golden roots (dense 1–8192 + checkpoints to 2²⁰) |
| (incl.) | inclusion proofs | **reproduced** — 16 proofs verify; tamper case fails |

Corrected primitives (replacing the broken prose):

- **Leaf position** (0-indexed `i`): `j = i+1`, `P = 2j − 1 − popcount(j−1)`
- **Height**(`P`): subtract the largest `2^k − 1` until all-ones, then `bit_length − 1`
- **Hash domains**: leaf `H(0x00‖payload)`, internal `H(0x01‖L‖R)`, bag `H(0x03‖acc‖peak)`
- **Bagging**: peaks left-to-right; single peak = root unwrapped; `0x02` reserved/unused

## What is NOT verified (the honest boundary)

This corpus covers the **MMR layer only**. Everything else in the CHRONICLE handoff —
COSE_Sign1 envelopes, the WAL/LSN commit pipeline, the four-trigger homeostasis model,
continuity budgets, async Rego policy eval, the governance/amendment process, and the
continuity-engineering thesis itself — remains **design prose with no implementation**.
None of it has been replayed. So:

> CHRONICLE is **not** a v1.0 candidate. One layer (MMR) now has receipts; the rest is
> still narration. "PR-002 and PR-004 are verified" is now a true statement. No broader
> claim is.

Cross-language conformance (Phase 3: independent Go/Rust producing byte-identical roots)
is the next real gate and has **not** been done — these vectors are the input to it, not
evidence of it. A second implementation reproducing this CSV is what would earn it.

## Files

```
chronicle_mmr_reference.py        executable spec + selftest + gen + verify (the CLI)
chronicle_golden_vectors.csv      8,197 rows: leaf_count, hash_alg, peaks, root
chronicle_inclusion_fixtures.json 16 inclusion proofs + 1 negative (tamper) fixture
chronicle_genesis_manifest.json   digests of the corpus (birth certificate, spec 7.3)
```
