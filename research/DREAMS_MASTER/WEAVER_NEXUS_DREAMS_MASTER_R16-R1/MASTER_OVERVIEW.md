# Weaver Nexus / DREAMS / Cathedral: master research overview, R16-R1

**Standing:** R4 / E2-SCOPED / W0 / O0 / HOLD. CANDIDATE_UNRATIFIED. Nothing here is promoted.
Governing principles: NO SILENT BRIDGE. NO SILENT PROMOTION. NO THRONE.

This overview is a **map to evidence**, not a source of truth. Every substantive statement carries
a claim ID (`C-###`) that resolves in `CLAIM_EVIDENCE_REGISTER.csv`, and each classification is
one of: VERIFIED_LOCAL, VERIFIED_ARTIFACT, REPORTED_EXTERNAL, HISTORICAL, PROPOSED, CONTRADICTED,
UNRESOLVED. Artifact integrity, mathematical correctness and operational qualification are
judged separately. Passing tests, matching hashes and green CI are not verification, proof or
authorization.

## 1. Engineering status (corrected)

- **C7 (test-harness exit status)** — VERIFIED_LOCAL (C-001, C-002). Candidate on draft PR #20
  (`cathedral-verified` `c6bbfa7`). Unmerged. Not operationally qualified.
- **C8 (index-integrity test)** — VERIFIED_LOCAL (C-003). Same PR #20, commit `b2ac429`. Unmerged.
- **Chronicle Rust MMR, 8,197 / 8,197** — VERIFIED_ARTIFACT (C-019), bound to the Weaver_Os PR #156
  evidence (`test_results/mmr/conf_rust.log`). The Rust implementation was written from the spec by an
  AI session; it is not an E4 third-party reproduction.
- **Chronicle Node, 8,193 / 8,193** — VERIFIED_ARTIFACT but **scope-limited** (C-017). The run fed 8,193
  leaf counts; the canonical set has 8,197. The "cross-language, all counts" claim is CONTRADICTED
  (C-018).
- **Leaf-position formula** — VERIFIED_ARTIFACT as text (C-020). It is in
  `witness_packages/.../CONFORMANCE_SPEC.md` §3, which states that the earlier rule was
  replay-falsified. **Its origin is not established** as our discovery. Do not attribute it to us until
  original provenance is shown.

## 2. Verified local results (reproduced in the working session)

- CGIR original modules: 375 self-checks pass (C-004). Full bridge INT-01..22 passes 21/22 (C-008).
- CGIR fail-open: NaN in five sensor fields yields EXECUTE (C-005). Critical remediation proposed.
- protected_commit (`Weaver--Cathedral-` @ `c78b90b`): holds grant binding, single use and
  concurrency (C-012); 237 authority tests pass with and without `-O` (C-013). Gaps: caller-controlled
  time and epochs (C-010), DB rollback replay (C-011), retry disclosure (C-009).
- Chronicle canonical: tail truncation passes `verify()` (C-014). Candidate in PR #19: 37/37 (C-015).

## 3. Reported or unresolved (not established here)

- Dragon-64 exact corroboration (C-023), K22 closure packages (C-024, C-025), Cathedral R13/R14
  inventories (C-029), R16 candidate counts (C-030), the 13.2M-cycle hardware figure (C-022), and the
  Pass 6 approval matrix and engineering packages (C-035, C-036): **UNRESOLVED**. No artifact is in
  the current environment. See `EVIDENCE_TRANSFER_REQUESTS.md`.
- Alpha-Omega Lean 124/124 (C-026), Assurance-Lab state counts (C-027), Cathedral gate and custody
  models (C-028): **REPORTED_EXTERNAL**. The catalog lists them as candidates with `NOT_RUN` status.
- EAL-AAP specification text (C-038), DCT-001–012 namespace (C-039), DREAMS-EXP-001 and DQC-001
  (C-042): **UNRESOLVED**.

## 4. Architecture (proposed)

See `ARCHITECTURE_CROSSWALK.md`. Components are proposed responsibilities and are not verified
runtime dependencies. Grand Convergence is a sovereign interoperability **research program**; it is
not an implemented integration (C-041 CONTRADICTED as an integration claim).

## 5. Constitutional obligations

See `CONSTITUTIONAL_OBLIGATION_REGISTER.csv`. The PO-01..12 coverage is from our CCS comparison and
is PROPOSED. Runtime evidence contradicts PO-06, PO-07 and PO-12 for the cases above. All twelve
remain open at the integrated level (0 / 12). DCT-001–012 is kept as a separate namespace and not
declared equivalent to PO-01..12.

## 6. Contradictions and open gaps

See `CONTRADICTIONS_AND_OPEN_GAPS.md`.

## 7. Sources

See `SOURCE_PROVENANCE_REGISTER.json` for every file (sha256) and repository reference (commit or PR
head), and for every absent source.

## 8. Limits

- All results are AI-authored and reproduced in a single environment (W0).
- Overlapping campaigns cannot be summed into a single unique-artifact total.
- This overview is additive. Prior baselines (`DREAMS_CANONICAL_BASELINE.md`, `DREAMS_MASTER_OVERVIEW.md`,
  `HANDOFF_OVERVIEW.md`) are preserved unchanged.
