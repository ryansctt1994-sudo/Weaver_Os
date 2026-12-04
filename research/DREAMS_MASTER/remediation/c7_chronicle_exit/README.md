# C7 remediation: Chronicle test harness exit status (prepared, NOT applied)

This change is bounded as the owner's forwarded Pass 6 recommendation asks:
- Failure propagation changes; Chronicle production semantics do not.
- No change to any canonical file, branch or PR. Applying it needs the owner's word.
- Posture: R4 / E2-scoped / W0 / O0 / HOLD. Nothing is promoted.

## Inputs

| File | Source | SHA-256 |
|---|---|---|
| `test_chronicle.ORIGINAL.py.txt` | `cathedral-verified/chronicle/test_chronicle.py` @ `origin/main` `1c41817` (byte copy) | `fa8a572bf7e7c008b2d71a68e57c6ba5431ec936ca1ebd03e8d1000a5b9de824` |
| implementation under test | `cathedral-verified/chronicle/chronicle.py` @ `1c41817` (read in place, never written) | `22ea38402c9eb7c49408d7dc5d4007c9ee375551d6b0aad8251afc5651bce541` |

## The change (`c7_exit_status.patch`)

The patch makes two edits. It adds `sys` to the imports, and it ends the file with
`sys.exit(1 if (F or P == 0) else 0)`, so the suite fails both when a check fails and when no
check ran. No check, test case or implementation line changes. The result is
`test_chronicle.PATCHED.py.txt`.

## Evidence (`c7_evidence.tsv`, from `python3 -I c7_evidence.py <chronicle dir> .`)

| Mutant | Original harness | Patched harness |
|---|---|---|
| M0 unmodified implementation | exit 0 (15/0) | **exit 0** (15/0) ✔ |
| M1 content-hash check disabled | exit 0 with FAILED 2 ✘ | **exit 1** ✔ |
| M2 prev-link check disabled | exit 0 with FAILED 1 ✘ | **exit 1** ✔ |
| M3 index check disabled | exit 0, 0 failures | exit 0, 0 failures, **survives** (see C8) |
| M4 anchor count check disabled | exit 0 with FAILED 1 ✘ | **exit 1** ✔ |
| M5 implementation crashes on import | exit 1 | exit 1 |

Every row was also run under `python -O`, with identical results. The suite uses no `assert`.

## C8 (new): test-coverage gap, recorded, not fixed

M3 is **not** an equivalent mutant. Take the last entry, change its index from 3 to 99, and
recompute its hash: the canonical `verify()` rejects it, but the mutant accepts it
(`m3_nonequivalence.tsv`, `m3_probe.py`). No test in the suite covers that case. Adding one
changes test content, so it falls outside the bounded C7 change and is left for a separate
owner decision. Severity: low. The index check itself works; the suite just doesn't
exercise it.

## To apply (owner action, not done)

From the cathedral-verified root: `git apply <this folder>/c7_exit_status.patch`. Then re-run `c7_evidence.py` against the
applied tree. The fix does not establish Chronicle's correctness; it only makes CI failures
visible.
