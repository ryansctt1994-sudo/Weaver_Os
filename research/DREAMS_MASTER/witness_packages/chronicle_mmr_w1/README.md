# CHRONICLE MMR witness package (for an outside party)

**Purpose.** Let someone **outside the project** reproduce the CHRONICLE Merkle Mountain Range
results on their own machine, so that the project can record a *scoped* W1 for this one
component. Until an outside party runs it and reports back, the status stays
**R4 / E2-scoped / W0 / O0 / HOLD**. A run by the authors, including the dry runs listed
below, does not count.

**Scope.** This is about the MMR *engine only*: leaf positions, peaks, bagging, roots and
inclusion proofs. It says **nothing** about the SHA-256 hash-chain Chronicle, the CGIR gate,
authority or governance.

## Contents

| Path | What |
|---|---|
| `canonical/` | The recovered conformance kit, **unchanged** (Dropbox `/PROJECTS/CHRONICLE_MMR_RECOVERY/chronicle-mmr-conformance.zip`). Its own `MANIFEST.sha256` covers 7 files. |
| `canonical/CONFORMANCE_SPEC.md` | The spec. An independent implementation should be written from this alone. |
| `canonical/chronicle_golden_vectors.csv` | 8,197 golden roots (checkpoints to 2²⁰ leaves) |
| `canonical/chronicle_inclusion_fixtures.json` | 16 inclusion proofs plus a tamper case |
| `rust_impl/` | A Rust implementation written from the spec. Its author is an AI assistant working for the owner, so it is **not** independent. |
| `negative_control/drop_leaf_domain.patch` | Removes the `0x00` leaf domain byte. The patched build **must fail** conformance. |
| `run_witness.sh` | Runs everything and checks every expected outcome |
| `PACKAGE.sha256` | SHA-256 of every file above (except itself) |

## Requirements

- `python3` with `pip install blake3`
- `cargo` (Rust) for steps 4–5
- `patch` and `sha256sum`

The dry runs used Python 3.13.18, blake3 1.0.11 and cargo/rustc 1.97.0 on Linux.

## Run

```
bash run_witness.sh
```

| Step | Expected |
|---|---|
| 1 | `MANIFEST.sha256` and `PACKAGE.sha256` both verify → exit 0 |
| 2 | Reference `selftest` → 0 |
| 3 | Reference `verify` (8,197 roots, 16 proofs, tamper rejected) → 0 |
| 4 | Rust build passes the harness → 0 |
| 5a | Patched negative control **builds** → 0 |
| 5b | Patched negative control is **rejected** by the harness → 1 |

The script exits 0 and prints `WITNESS RUN: ALL EXPECTED OUTCOMES OBSERVED` only if every
row matches. A failed build in 5a is reported as BAD and is never counted as the expected
failure in 5b.

## What would make this a W1 (scoped) witness

The strongest result, in order:

1. An outside party writes **their own** implementation from `CONFORMANCE_SPEC.md`, without
   reading `rust_impl/` or the reference, and runs
   `python3 canonical/chronicle_conformance.py run --impl <their binary>`.
2. Short of that, they run `run_witness.sh` unmodified on their own machine.

Either way, they report:
- the `PACKAGE.sha256` digest they started from (`sha256sum PACKAGE.sha256`);
- the full console output;
- OS, Python, blake3 and Rust versions;
- any deviation.

Any failure is reported as it is and kept.

## Known history

The author's first draft of `run_witness.sh` produced a **false green**: it read `tail`'s
exit code instead of the test's. A later review found a second hazard of the same kind (a
negative control that fails to *build* would look like an expected rejection). Both were
fixed, and the void log is kept in `../../test_results/mmr/`. Please read the script before
trusting it; that is the point of the exercise.
