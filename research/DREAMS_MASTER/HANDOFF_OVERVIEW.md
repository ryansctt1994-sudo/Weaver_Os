# DREAMS: handoff overview (as of 2026-12-04, session 011oXphdYDprAjRaCGtAPzSJ)

**Posture:** R4 / E2-scoped / W0 / O0 / HOLD. Nothing is merged, promoted, deployed or
published. Every result below is local, reproducible in one environment, and not independently
witnessed.

## 1. Where things live

| Repo | Branch / PR | Head | State |
|---|---|---|---|
| Weaver_Os | `ccr-b6e6f462-qgsw9r`, PR #156 (draft) | `f1430b8` | CI pending at last check; `research/DREAMS_MASTER/` lives here |
| cathedral-verified | `ccr-b6e6f462-qgsw9r`, PR #19 (draft, "candidate, not for merge") | `483cc6a` | CI green (canonical suite); Chronicle candidate in `chronicle_candidate/` |
| cathedral-verified | `claude/chronicle-c7-c8-tests-1796422113`, PR #20 (draft, owner acceptance required) | `b2ac429` | CI green; C7 exit status + C8 index test |
| Weaver--Cathedral- | `core/authority/protected_commit.py` @ `c78b90b` (read-only for us) | | Subject of the S4 campaign |
| Weaver_Os | PR #21 @ `a8b1b1b3` (open, DRAFT TX-AUTH-001 revocation race) | | Exists; not reviewed by us |

Canonical files that must stay unchanged: `cathedral-verified/chronicle/chronicle.py` (sha256
`22ea38402c9eb7c4…`), and `main` for PR #19. Canonical `test_chronicle.py` changes only on PR #20's
branch, not on `main`.

## 2. Work completed (chronological)

- **Recovery and inventory:** Dropbox root classified (91 files: A23/B15/C21/D3/E7/F21/G1). Drive
  folder `1r0yQrIHmVouDASWE-dV9cJ8PxuZVmQpT` hashed (18 originals). Duplicate groups confirmed by
  Dropbox `content_hash` (12 exact groups). Latest versions settled for three lineages.
- **Baseline and obligations:** owner's DREAMS baseline saved verbatim. DREAMS PO-01…12 compared
  semantically with CCS PO-001…012 (0 full, 2 strong, 5 partial, 3 weak, 2 gaps). CCS is a
  predecessor, not an equivalent. Every CCS obligation is "pending" evidence.
- **S2, CGIR originals (`84434b0`):** 375 self-checks pass on the original modules. The full bridge
  passes 12/12; INT-01…22 pass 21/22 (INT-20 needs unlocated `acbf_vm`). INT-16 and INT-17 are
  vacuous. **NaN in τ, drift, β₁, χ or confidence gives EXECUTE (fail-open).** β₁ boundary is
  `>=` in the signal algebra vs `>` in guardian_slot. Hash chain accepts truncation.
- **S4, protected_commit campaign (`56cec25`):** holds: grant replay on another op rejected,
  signature/digest binding, 8-thread concurrency (1 effect), external dispatch duplicate rejected,
  237 authority tests pass with and without `-O`. **Gaps:** T1 caller-controlled `now`; R1/R2
  caller-controlled revocation/policy epochs; W1 DB-file restore re-enables a consumed grant; D1–D3
  retries return stored results before authentication; A1 no principal registry; N1 nonce never
  checked for reuse.
- **S5, Chronicle candidate (`483cc6a`, PR #19):** derived hardened copy; canonical unchanged.
  37/37 tests normally and under `-O`. C3 rollback, C4 honest-growth liveness, C5 fork, C6 Merkle
  ambiguity addressed. C1 documented as a limit (truncation not detectable by `verify()` alone).
- **C7, test-harness exit status (remediation prep `ad49f4d`; applied on PR #20 `c6bbfa7`):**
  canonical `test_chronicle.py` printed FAILURES but exited 0. Two-line patch now exits 1 on any
  failed check or zero checks run. Original harness blob `a6a9966d`; patched `fbd4582b`-era copy.
- **C8, index-integrity coverage (PR #20 `b2ac429`):** index check was untested (mutant M3
  survived). New test T13 catches a terminal-index change with recomputed hash.
- **Combined campaign** (`remediation/c7_c8_applied/campaign.tsv`): original vs C7 vs C7+C8,
  against M0–M5 and zero-check Z0, with and without `-O`. All 14 rows meet the requirement.

## 3. Standing decisions and constraints

- Owner approved C7 and C8 "Proceed" on a dedicated branch, separate commits, draft PR, no merge.
- Do not merge, deploy, migrate canonical encoding, or promote assurance without the owner.
- Preserve originals and failed runs. Never equate passing tests, matching hashes or CI green with
  verification, proof or authorization.
- The Pass 6 packages (`dreams-p6-engineering_2026-12-04/`, `dreams-p6-recovery_2026-12-04/`) and
  Grok's/ChatGPT's assessments are **not in this environment**. Their claims (27-row approval
  matrix, Q1–Q10, VT specs, Omega inventory, Sentinel options O1–O4) are **unverified** here. Treat
  them as claims until the bundle and checksums are supplied.

## 4. Open issues by priority (from the Pass 6 assessment, adopted as proposals)

- **P0 verification integrity:** C7 applied on PR #20 (pending acceptance). Zero-check guard included.
- **P0 CGIR fail-closed admission:** reject non-finite or missing sensor values; replace vacuous
  INT-16/17 with behavioral checks. Not started.
- **P0 authenticated authority:** remove caller-controlled freshness and epochs; authenticate retries;
  enforce principal admission; prevent nonce reuse. Not started.
- **P0 rollback resistance:** independent, durable commitment that detects restored protected state.
  Design blocked on the witness/Omega inventory and on which source is trusted for freshness.
- **P1 Chronicle qualification:** canonical encoding, persistent witnessing, atomic consumption,
  recovery. Owner decision needed for encoding.
- **P1 Sentinel-Substrate reconstruction:** blocked. Tree 2 lacks 17 member manifests and `common`;
  `aegis-cesk` source not found; conflicting pins (`uuid =1.6.1`, `chrono =0.4.38`).

## 5. Known gaps and limits

- Not available in this session: the 120-entry master index, Passes 1–5, RES-001, the 18 registered
  research gaps, the DREAMS registry and Campaign 001/002 packages (custody gaps, never substituted).
- Not located: `acbf_vm`, `registry-6.json` (axis_guard blocked), lattice-core v0.3, the Oct 11
  closure-candidate verifier, the CTWP definition, EAL-AAP spec text.
- Not done: Lean v0.8 environment (disk may be insufficient), Sentinel reconstruction,
  dry-run of Grok's reconciliation patch against the moved PR #156 head (`f1430b8`).
- Dropbox exposes no content hashes for some docx/html pairs; those duplicates stay unresolved.
- AI-authored results. Nothing has been independently reproduced by a third party (E4 not met).

## 6. Pending owner decisions

1. Accept or reject PR #20 (C7 + C8), and whether to merge later.
2. Whether to apply the same C7 fix to the Dropbox recovered copy (Grok's EC-01, `030f427a`).
3. Canonical Chronicle encoding (RFC 8785 vs v1 for float timestamps).
4. Freshness source for authority (GAP-016), root-key custody, nonce pruning.
5. Whether to proceed with Sentinel reconstruction, and which option (O1–O4) if so.

## 7. Where the evidence is

- TEST_LEDGER: `research/DREAMS_MASTER/TEST_LEDGER_2026-12-04.md` (§J CGIR originals, §K
  protected_commit, §L Chronicle candidate, §M C7 evidence, §N C7+C8 campaign)
- COUNTEREXAMPLES: `research/DREAMS_MASTER/COUNTEREXAMPLES.md` (§9–§13)
- Remediation: `research/DREAMS_MASTER/remediation/`
- Checksums: `research/DREAMS_MASTER/hashes/` and per-folder `SHA256SUMS`
- Plans awaiting approval: `research/DREAMS_MASTER/PLANS_AWAITING_APPROVAL.md`
