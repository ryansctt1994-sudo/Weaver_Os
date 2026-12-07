# CHRONICLE MMR — Phase-3 Conformance Harness

The admission gate for an independent MMR implementation. It feeds leaf counts to
any implementation (or reads a CSV one produced) and diffs the result against the
canonical `chronicle_golden_vectors.csv`. Pass = byte-identical hash algorithm,
peak positions, and roots. Any mismatch = exit 1. It is a real diff, not a
hard-coded pass — proven below by a non-conforming impl that it rejects.

## Use

```bash
# verify a CSV a third party produced and sent you:
python3 chronicle_conformance.py check --csv their_output.csv

# or drive their implementation end-to-end (feeds counts on stdin):
python3 chronicle_conformance.py run --impl "their_command"   [--max N]
```

The interface an implementation must satisfy is in **CONFORMANCE_SPEC.md** (CLI
contract, canonical payload, hash domains, navigation formulas, bagging rule).

## What was demonstrated here

| Run | Result |
|---|---|
| Python reference adapter (`impl_python_reference.py`), full corpus | **PASS** — 8,197/8,197 counts |
| Independent Node.js impl (`impl_chronicle_mmr.cjs`), from spec, ≤ 2¹⁷ | **PASS** — 8,193/8,193 counts, byte-identical BLAKE3 roots |
| (during build) the harness on the first Node run | **FAIL** — caught a real `stdout`-truncation bug in the Node impl, not a spec error |
| Non-conforming impl (drops the `0x00` leaf domain) | **FAIL** — all roots mismatch, exit 1 |
| Corrupted CSV submission | **FAIL** — mismatch at the corrupted row, exit 1 |

The third row matters most: on its first real use the harness caught an actual
defect (Node `process.exit()` truncating piped output). Debugging confirmed the
MMR math and BLAKE3 were byte-perfect — the spec ported cleanly to a second
language; the bug was in the implementation's I/O. That is conformance testing
working as intended.

## The boundary — read this before upgrading any status

- **The Node implementation is not independent.** It was written by the same author
  as the reference. A from-spec second implementation that reproduces the vectors
  proves the spec is **portable and unambiguous** — a genuinely useful result — but
  it is **not** cross-language conformance as *evidence*. That requires a **third
  party** implementing from CONFORMANCE_SPEC.md alone. Until then, do not mark the
  MMR layer E4; this harness is the **gate**, not the certificate.
- **Still only the MMR layer.** COSE, WAL/LSN, governance, budgets, Rego — all
  remain unimplemented prose. Nothing here speaks to them.

So the accurate status remains: *PR-002 and PR-004 are verified by replay, and the
spec is demonstrably implementable in a second language.* No broader claim.

## Requirements

- Harness + Python adapter: `python3`, `pip install blake3`.
- Node impl: `node` + `npm install @noble/hashes` (its BLAKE3 is byte-identical to
  the Python `blake3` package; verified during build).

## Files

```
CONFORMANCE_SPEC.md          normative interface contract (what an impl is written against)
chronicle_conformance.py     the harness: `run` (drive an impl) and `check` (verify a CSV)
chronicle_golden_vectors.csv canonical vectors (8,197 counts; dense 1–8192 + checkpoints to 2²⁰)
chronicle_mmr_reference.py   the executable reference (used by the Python adapter)
impl_python_reference.py     conforming Python adapter (dogfood)
impl_chronicle_mmr.cjs       conforming Node.js impl, written from the spec (second language)
```
