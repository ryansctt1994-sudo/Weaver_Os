# DREAMS_MASTER

Central research folder for the DREAMS program. Created 2026-12-04.

**Posture: R4 / E2-scoped / W0 / O0 / HOLD.** Nothing in this folder grants authority,
promotes an evidence level beyond the scope stated next to each result, or changes
any original artifact. Discovery ≠ verification ≠ authorization.

## Files

| File | What it is |
|---|---|
| `DREAMS_MASTER_OVERVIEW.md` | The prioritized to-do list as received, with per-item status |
| `TEST_LEDGER_2026-12-04.md` | Every command run, its result, and how to reproduce it |
| `COUNTEREXAMPLES.md` | Failures and counterexamples found (preserved, not fixed) |
| `SOURCE_INVENTORY.md` | Where the research lives (Dropbox, Drive, GitHub); duplicates; latest versions |
| `BLOCKERS.md` | What could not be done and why |
| `DREAMS_CANONICAL_BASELINE.md` | Owner-supplied portable baseline and PO-01…12, verbatim |
| `OBLIGATIONS_COMPARISON.md` | DREAMS PO-01…12 vs CCS PO-001…012, compared on meaning |
| `CLAIM_AUDIT_BASELINE_main.md` | 32 claim-audit errors already present on `main` (not from this folder) |
| `DROPBOX_ROOT_CLASSIFICATION.md` / `.tsv` | The 91 loose Dropbox root files, classified; 7 opened |
| `PLANS_AWAITING_APPROVAL.md` | Sandbox and change plans that need owner approval before any execution |
| `witness_packages/chronicle_mmr_w1/` | Self-contained MMR package for an **outside** party to run (route to scoped W1) |
| `harness/` | Derived CGIR shims and probe (labelled; not originals) |
| `hashes/` | SHA-256 + Dropbox content_hash of every file downloaded this session |
| `test_results/` | Raw logs and reports |
| `counterexamples/` | Probe scripts and their outputs |
| `independent_impl/chronicle_mmr_rs/` | New: Rust MMR implementation written from the conformance spec |

## Handling rules applied

- Originals were **downloaded read-only** into a scratch area, verified against Dropbox's
  `content_hash`, and run from copies. Nothing in Dropbox, Drive or the repos' existing
  files was moved, renamed, merged, overwritten or deleted.
- Recovered originals are **referenced by path and SHA-256**, not copied into git.
- Failed runs are kept and labeled. Failures caused by the test environment are marked as
  such, not counted as code defects.
