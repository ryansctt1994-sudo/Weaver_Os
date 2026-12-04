# CHRONICLE MMR — Conformance Interface Contract (v1.0.1)

An implementation **conforms** if, given the inputs below, it reproduces the
canonical `chronicle_golden_vectors.csv` byte-for-byte (per leaf count: hash
algorithm, peak positions, and root hash). This document is the contract an
independent implementation is written against. `chronicle_mmr_reference.py` is
the executable normative reference; this prose must not contradict it.

## 1. CLI contract (language-agnostic)

An implementation is any executable that:

- **reads** leaf counts from **stdin**, one non-negative integer per line;
- **writes** to **stdout** one CSV row per input count, columns exactly:

  ```
  leaf_count,hash_alg,num_peaks,peak_positions,root_hex
  ```

  where `peak_positions` is the 1-indexed peak positions joined by `;` and
  `root_hex` is lowercase hex. A header row is permitted and ignored. Row order
  is irrelevant (the harness keys by `leaf_count`).

The harness invokes `your_impl < counts.txt` and diffs the output. That is the
entire integration surface — no shared library, no language assumption.

## 2. Canonical definitions (must match exactly)

- **Leaf payload** for leaf index `i` (0-indexed): the 8-byte **big-endian**
  encoding of `i`.
- **Hash**: `BLAKE3`, 32-byte output. (The reference also supports a labeled
  `SHA-256`/`BLAKE2b-256` mode; vectors are only comparable within one algorithm,
  recorded in the `hash_alg` column.)
- **Domain-separated hashing**:
  - leaf node:      `H(0x00 ‖ payload)`
  - internal node:  `H(0x01 ‖ left_hash ‖ right_hash)`
  - bag step:       `H(0x03 ‖ acc ‖ peak_hash)`
  - `0x02` is reserved and unused in v1.0.1 bagging.

## 3. Navigation (post-order MMR, 1-indexed positions)

For 0-indexed leaf `i`, with `j = i + 1`:

```
leaf_position(i) = 2*j - 1 - popcount(j - 1)
```

`height(P)`: subtract the largest `2^k - 1 ≤ P` until `P` is all-ones (`P & (P+1) == 0`),
then `height = bit_length(P) - 1`.

`peaks(leaf_count)`: for each set bit `2^b` of `leaf_count` from high to low,
accumulate subtree size `2*2^b - 1`; the running total after each set bit is a
peak position. Order is left-to-right.

> These replace the v1.0 prose, which was replay-falsified: the published
> `P = 2j - bit_length(j)` is wrong on >99.9% of leaves; `height = trailing_ones`
> mis-scores `P=2` as `-1`. Do not implement the old rules.

## 4. Root (bagging)

Given peak hashes `p[0..k-1]` left-to-right:

```
root = p[0]
for m in 1..k-1:  root = H(0x03 ‖ root ‖ p[m])
```

A single peak (power-of-two leaf count) is the root unwrapped.

## 5. Conformance procedure

```
# verify a submitted CSV against the canonical vectors:
python3 chronicle_conformance.py check --csv your_output.csv

# or have the harness drive your implementation end-to-end:
python3 chronicle_conformance.py run --impl "your_impl_command"
```

Pass ⇒ every tested leaf count matches canonical on hash_alg, peaks, and root.
Any single mismatch ⇒ FAIL, exit 1.

## 6. What conformance does and does not establish

- **Does**: your implementation agrees with the canonical MMR structure and roots
  (PR-002, PR-004) for the tested counts.
- **Does not**: validate anything outside the MMR layer (COSE, WAL, governance,
  etc. are unimplemented), and — critically — a passing implementation **written
  by the same author as the reference is not independent**. Cross-language
  conformance as *evidence* (E4) requires a **third party** implementing from this
  contract alone. A self-authored second implementation only demonstrates the
  contract is portable and unambiguous.
