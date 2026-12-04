# Review of `PASSING_EVIDENCE` (branch `evidence/passing-evidence-2026-12-04`, commit `7f17102`)

- **Subject:** an evidence collection assembled by another assistant (ChatGPT) on 2026-12-04, pinned to source `228388f` (R16-R2).
- **Reviewer:** Claude, in this session.
- **Nature:** read-only. The subject branch was **not modified**; this review is recorded separately so that the collection remains an unaltered original.

Standing: R4 / E2-SCOPED / W0 / O0 / HOLD. A review by a second assistant is not independent witnessing.

## Confirmed

| Claim in the collection | Check performed | Result |
|---|---|---|
| Additive only | `git diff 228388f 7f17102`, excluding `PASSING_EVIDENCE/` | **0** files changed outside the collection; 45 files added |
| 34 original artifacts copied faithfully | Each manifest entry compared byte for byte with `git show 228388f:<original_path>` | **34/34 identical**. The 2 remaining entries are generated CI snapshots, with no repo source |
| 36/36 SHA-256 | `sha256sum -c 10_MANIFESTS_AND_SUMMARIES/SHA256SUMS`, run from `PASSING_EVIDENCE/` | **PASS** |
| Genuine verifier output byte-identical to a false-green run | sha256 of `test_results/authority/pe001_verify.log` and `pe001_verify_tampered_O.log` | **Identical** (`a4d13c26…`) |
| MMR verify log byte-identical to a void mutation run | sha256 of `test_results/mmr/verify.log` and `mutation_sibling.log` | **Identical** (`4ef6c060…`) |

The `external_effect_001` pairing was not re-checked here, because its tampered counterpart is not in `test_results/authority/`.

## Resolved by the collection

"237 passed" is the **whole `core/authority` pytest suite** at Weaver--Cathedral- `c78b90b` (`test_results/authority/pytest_authority.log`). Protected-commit accounts for 35 of those tests. Any overview that labels 237 as "protected-commit authority tests" has the right number under the wrong label.

## Corrections and additions

1. **Node MMR is superseded.** The collection lists "Node 8,193/8,193 configured cases", and its `EXCLUSIONS.md` says "Node full corpus unexecuted". Both were true at `228388f`. At `881243c` (R16-R3), Node passes the full corpus, 8,197/8,197; the four previously omitted counts pass; and the flipped-root negative control fails as required. See `../../WEAVER_NEXUS_DREAMS_MASTER_R16-R3/node/`.
2. **The current decisive failure is absent.** R16-R3's DREAMS-EXP-001/DQC-001 campaign returned **FAILED_DECISIVE** against `protected_commit@c78b90b`: stale revocation epoch, caller-skewed time, and DB-rollback replay. See `../../WEAVER_NEXUS_DREAMS_MASTER_R16-R3/qualification/`. A collection titled "passing evidence" must be read alongside it. Passing tests at `c78b90b` and the decisive failure at `c78b90b` both hold: the tests do not exercise an untrusted caller or rollback.
3. **The "237 passed under -O" result needs its scope stated.** The log's `PytestConfigWarning` states that assertions *outside test modules* are not executed under `-O`. Pytest still rewrites asserts in test modules, so the tests' own checks ran, but any `assert` in the implementation was stripped. The run therefore says nothing about assert-based checks in runtime code, which is precisely the hazard class of C7 and COUNTEREXAMPLES §7. Classify it as a test-scope pass, not as optimized-mode runtime assurance.
4. **"Hardware simulation: Success"** is a GitHub Actions job conclusion at `228388f`. It is **not** the 13.2M-cycle hardware log, which remains unrecovered (ET-09).
5. **The checksum verification location is unstated.** `SHA256SUMS` paths are relative to `PASSING_EVIDENCE/`. Run `sha256sum -c 10_MANIFESTS_AND_SUMMARIES/SHA256SUMS` from that directory. Run from the repository root, every entry reports "No such file".
6. **Unverified here:** the counts of 87 repositories, 600 Dropbox entries and 31 Drive results. This session's GitHub access is scoped to five repositories, so those counts cannot be checked from here.

## Reproduce this review

```
git fetch origin evidence/passing-evidence-2026-12-04
git diff --name-only 228388f FETCH_HEAD | grep -v '^PASSING_EVIDENCE/' | wc -l   # expect 0
git archive FETCH_HEAD PASSING_EVIDENCE | tar -x -C /tmp/pe
cd /tmp/pe/PASSING_EVIDENCE && sha256sum -c 10_MANIFESTS_AND_SUMMARIES/SHA256SUMS
```

Byte comparison: for each entry in `10_MANIFESTS_AND_SUMMARIES/MANIFEST.json`, compare the file at `consolidated_path` with `git show <source_snapshot>:<original_path>`.
