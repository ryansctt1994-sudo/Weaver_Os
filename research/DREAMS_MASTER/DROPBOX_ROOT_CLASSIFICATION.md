# Dropbox root: 91 loose files, classified

Source: `list_folder("/", recursive=false, files only)`, paginated to the end (`has_more=false`),
2026-12-04. Full table: `DROPBOX_ROOT_CLASSIFICATION.tsv` (name, size, class,
duplicate/variant, open priority).

**Basis.** Classes come from the file name, type and size **only**. Unless a row says
`OPENED`, the file was not read. Nothing was moved or renamed.

| Class | Count |
|---|---:|
| A. Engineering / verification artifact | 23 |
| B. Governance / project control doc | 15 |
| C. Research & theory (own) | 21 |
| D. Third-party / external source | 3 |
| E. Portfolio / status report | 7 |
| F. Off-project (civic, creative, games, personal) | 21 |
| G. Unidentified (`1786649374960.pdf`) | 1 |

Exact duplicates: see SOURCE_INVENTORY. Near-variants (different sizes, so **not**
duplicates): `ARISTOTLE_SUMMARY` vs `(1)`, `why_it_matters` vs `(1)`, `CHANGELOG` vs `(1)`, the
two GitHub CI audit PDFs, and `scaffold_interactive_v0.2.html` vs `-1`/`-2`.

## Opened this pass (7 HIGH-priority items)

| File | What it actually is | Runs |
|---|---|---|
| `conformance-run-1.zip`, `-3.zip` | Earlier conformance campaign: Crosswalk v0.2.0/v0.3.1, **axis_guard v0.1.0**, nms-engine, all checked against lattice-core v0.3 tables. The run-3 report: 610,827 cases, 9 mismatches (D1, axis_guard), none unconfirmed. Runner = author (its own words: not independent). | Shipped `SHA256SUMS`: both OK. Crosswalk tests: v0.2.0 **81 passed**, v0.3.1 **107 passed** (+5 subtests). The full harness needs `lattice-core` v0.3, which is **not present**, so it was not run. |
| `worm_ledger.py` | WORM hash chain for a robot-deployment gate (a separate ledger lineage from Chronicle) | Self-test **13/13**. Truncation probe: **accepted** (COUNTEREXAMPLES §8) |
| `XLINK-PIN-001-execution-trace-20261006.txt` | Recorded trace. Its own host-manifest check **failed** (`receipt.json` mismatch) while the native diagnostic passed. | Read only |
| `WKE001_LOCAL_REPRODUCTION_AND_HARDENING_2026-10-09.md` | Local reproduction and hardening record for a Go kernel experiment. The source archive (`WEAVER_Kernel_Experiment_001_2026-10-09.zip`, sha256 `c31f939e…`) is not at the root. | Read only |
| `round_three_correspondence_closure_v4.zip` + `round_three_v3_to_v4 (1).patch` | **Game-rules** reference model (Round Three: species, locks, skybox). Its `lean/` files are game-rule vectors. Not a DREAMS campaign and not the Lean v0.8 corpus. The loose patch is byte-identical to the zipped one. | Read only |

## Bearing on DREAMS items

- **"Test Axis Guard":** source located. `/motherload/09_CODE_AND_TESTS/axis_guard.py` and
  `test_axis_guard.py` are byte-identical to the digests conformance-run-3 recorded for the Drive
  originals (`3b09abac…`, `6bc7c8f3…`). Blocked as found: the tests load `registry.json`, which
  was `registry-6.json` (`c47eb0f8…`), and that file is not in Dropbox or Drive search. The Drive
  file IDs recorded in `SOURCES.md` now return "not found". `registry-5.json` exists but is a
  different version and was **not** substituted (B8).
- **Campaign 001/002:** nothing at the root matches. The custody gap stands.
