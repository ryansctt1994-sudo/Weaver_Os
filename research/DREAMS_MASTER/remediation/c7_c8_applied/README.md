# C7 + C8 applied on a dedicated branch (owner-approved, bounded; NOT merged)

The owner approved on 2026-12-04 ("Proceed"), after the forwarded bounded authorization.

- Repository: `ryansctt1994-sudo/cathedral-verified`
- Branch: `claude/chronicle-c7-c8-tests-1796422113` (from `main` `1c41817`)
- Draft PR: #20, which requires owner acceptance. PR #19 and branch `ccr-b6e6f462-qgsw9r` are untouched.
- Posture: R4 / E2-scoped / W0 / O0 / HOLD.

| Commit | Change | `chronicle/test_chronicle.py` after (git blob / sha256) |
|---|---|---|
| `1c41817` (base) | none | `a6a9966d6ee9…` / `fa8a572bf7e7c008…` |
| `c6bbfa7b3c8e9f07f266e2d27181dfb3a52471a1` | C7: exit 1 on any failure or zero checks (byte-equal to `../c7_chronicle_exit/test_chronicle.PATCHED.py.txt`) | |
| `b2ac429f6b84a23d60b85ee0b91c00617cda0c59` | C8: T13 terminal-index tamper with recomputed hash | `fbd4582b68a7…` / `3a698f407cdabd02…` |

`chronicle/chronicle.py` is unchanged from `main` (sha256 `22ea38402c9eb7c4…`).

## Campaign (`campaign.tsv`)

Command: `python3 -I campaign.py <cathedral-verified> origin/main c6bbfa7 b2ac429`, on Python
3.13.18. It runs each version of the suite, each of the M0–M5 implementation mutants, and
the harness mutant Z0 that counts no checks. Every case runs with and without `-O`.

All 14 rows give the required result for C7+C8:
- M0 exits 0, with 17 checks passing.
- M1–M5 and Z0 exit non-zero.

M3 survives C7 alone and is killed by C8. Z0 exits 0 under the original suite and 1 under
C7: this is the explicit zero-check condition. `make test-chronicle` on the branch exits 0.

## Classification

- **C7:** a fixed verification-infrastructure defect, pending owner acceptance.
- **C8:** a confirmed test-coverage defect, now covered. It is not a demonstrated production
  vulnerability; its security severity stays provisional until the consequences of accepting
  malformed indices are evaluated.

## Residual

- Evidence comes from one environment and is not independently witnessed (W0).
- The CI workflow file is unchanged. It now fails on failures because the script's exit status changed.
- The Dropbox recovered copy (Grok's EC-01 target, `030f427a`) has the same root defect. It is
  not touched here.
- The Pass 6 packages are still unverified in this session.
