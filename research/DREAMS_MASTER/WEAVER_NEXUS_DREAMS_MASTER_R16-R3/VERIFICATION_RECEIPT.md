# R16-R3 — Verification receipt

- Authorization: owner message 2026-12-04, "You may proceed", answering the R16-R2 request (Node full corpus, Dragon-64 fresh run, DREAMS-EXP-001/DQC-001 campaign).
- Baselines preserved: R16-R1 `7327f01` and R16-R2 `228388f`, both unchanged (check with their own `SHA256SUMS`).
- Execution environment: Linux x86_64 container; Python 3.13.18; Node v22.23.5. Dragon-64 ran in an isolated venv (numpy 2.5.5, sympy 1.14.0). Node used `@noble/hashes` 2.4.0. The campaign used system Python with `cryptography`.
- Recovered code executed: only the 3 Dragon-64 scripts, from scratch copies whose sha256 equals the receipt pins. They contain no file or network I/O.
- Target untouched: `Weaver--Cathedral-` at `c78b90b`, `git status` clean after every run. The target was read via `git show` only.
- Failed and void attempts preserved: Node attempt 1 (missing dependency) and attempt 2 (operator error); Dragon-64 NC2 (INCONCLUSIVE, timeout).
- Reruns after lint: the campaign and the comparison were rerun from the committed, lint-clean code. Rows were identical to the first run.
- Results are self-run and W0. They are not proofs, not independent witnessing, and not authorization. No assurance promotion.
- `SHA256SUMS` covers every file in this directory except itself.
