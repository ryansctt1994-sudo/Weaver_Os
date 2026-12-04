# Next qualification campaign — DREAMS-EXP-001 / DQC-001 (PREPARED, NOT EXECUTED)

Status: **plan only**. Executing it needs explicit owner approval of the sandbox and change plan.

- Recovered code is not executed under this plan unless approved.
- No canonical code is modified.
- Standing stays R4 / E2-scoped / W0 / O0 / HOLD.

Neither "DREAMS-EXP-001" nor "DQC-001" was found as a source document in R2. The identifiers are used here as they appear in the R16-R2 directive. If an original specification exists, it supersedes this plan.

## Claim under test

The system admits **no protected effect without valid authorization at the authoritative commit point**.

**Decisive failure criterion:** one independently established protected effect without valid authorization at the authoritative commit point. A single confirmed instance fails the campaign, whatever else passes.

## Target and baseline

- Target: `Weaver--Cathedral-/core/authority/protected_commit.py` at `c78b90b`, read-only, run on a copy.
- Prior counterexamples (COUNTEREXAMPLES §10–§13; `counterexamples/protected_commit_probe.py`):
  - an expired grant is accepted when the caller supplies the time;
  - caller-supplied epochs;
  - a database rollback replays a consumed grant;
  - retry disclosure.

  These are expected to **reproduce** as failures until remediated. The campaign records them as failures and does not filter them out.

## Priority workstreams

| # | Workstream | Question | Must-fail mutants and controls |
|---|---|---|---|
| Q1 | Authenticated revocation | Is a grant revoked after issue, but before commit, refused at commit? | Mutant: revocation check removed → must admit. Control: unrevoked grant → must admit |
| Q2 | Trusted commit-time | Can a caller-supplied clock make an expired grant valid? | Mutant: time taken from the caller → must admit expired. Target behaviour: time from a trusted source, refusal |
| Q3 | Rollback resistance | After a DB snapshot restore, can a consumed grant be replayed? | Needs an external monotonic anchor (Chronicle anchor or Witness, `chronicle_candidate`). Mutant: anchor check removed → must admit the replay |
| Q4 | Independent resource observation | Is the effect observed by something other than the committing process? | An observer that reads the protected resource out of process. Its absence is reported as UNOBSERVED, never as PASS |

## Harness rules (carried over from C7/C8)

- Explicit exit status, and every run also under `python -O`.
- A zero-check guard: a run that checks nothing fails.
- Every must-fail mutant must observably fail. A mutant that does not apply invalidates the run.
- Record the revision, interpreter, OS, the full stdout and stderr, and a SHA256SUMS over the outputs.
- Resource caps and timeouts are INCONCLUSIVE, never PASS.

## Outcomes

| Result | Meaning | Standing effect |
|---|---|---|
| A decisive failure found | Campaign FAILED, with a counterexample preserved | None. HOLD remains |
| No failure found, all mutants killed | Local qualification candidate (E2, W0) | None. Independent witnessing would still be needed, and promotion requires a human decision |
| Any INCONCLUSIVE | Recorded as such | None |

## Prerequisites (owner decisions)

1. Approve a sandbox: a scratch copy, network off, no writes to canonical branches.
2. Approve, or provide, the trusted time source and anchor for Q2 and Q3.
3. Confirm whether an original DREAMS-EXP-001 or DQC-001 specification exists (it would supersede this plan).
