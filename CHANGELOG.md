# Changelog

All notable changes to Weaver OS will be documented here.

## Unreleased

### Added

- Professional CI workflow, pull request template, promotion rules, security policy and
  contributing guide.
- Signed Weaver witness reproduction packet, with a pinned archive key that rejects
  substituted packages (#42, #43).
- Pinned multi-event Triad ledger verifier with tamper probes, one-snapshot verification and a
  bounded acceptance matrix (#44, #46, #47).
- Concrete bounded TLA+ witness model with pinned TLC in CI (#45).
- CI runs the witness from the verified archive snapshot and checks verifier gate mutations (#48).
- Bedrock admission and pathology tests collected by default `pytest -q` (#49).
- Local spine verification, executable A1 transition invariant, runtime-state digest contract,
  bounded local authority-state replay and the witness RC1 runtime-state adapter
  (#70, #71, #72, #73, #74).
- Bounded remote CI spine receipts, with the PR source head kept separate from the verified
  merge commit, and the preserved mainline remote CI receipt (#76, #77).
- Malformed verifier and per-step exit codes are refused before an aggregate PASS (#92).
- Unified system outline with step 1 ratified (GD-0001, single steward) (#97).
- Unified outline steps 2 to 4: `packages/contracts` (WX-CJSON-1, wx-receipt-1, PG-001R), a
  single-owner ReceiptLedger with a read-only verifier, and the verifier trust domain
  (GD-0002) (#98, #99, #100).
- Step 5: TriadLedger race fix, Lucifer Latch twin on shared RTL vectors and the execution gate
  (#101, #102). #101 carries a post-merge correction on how many cycles were compared.
- Step 6: runtime state reconstructed from the ReceiptLedger with a versioned digest (#103).
- Step 7 custody design, C-GATE-001 candidate and wx-checkpoint-1 custody with a simulated
  witness; everything stays at W0 and nothing is closed (GD-0003, GD-0005) (#104, #105, #106).
- Fail-closed evidence-record path and JSON intake (#108).
- Clean main-based P0 verifier and stale-evidence integration (#116).
- Exact-commit operator rehearsal on every PR and main push (#117).
- Key registry rollback refusal through a persisted registry-sequence store (WVR-009, #119).
- Signing-domain and schema-version allowlists in the verifier (WVR-010, #122).
- Release-readiness receipts reconciled against main (WVR-002, #123).
- Readiness gaps reconciled after #122, and a recorded local reproduction of main and #125
  test and mutation results (#124, #126).
- Gate 1 auth harness runs on pull requests (#142).
- Source-pinned four-owner test ledger (#148).
- Non-normative Labyrinth and T81–Weaver architecture visualization (#149).

### Changed

- Refocused README on the current MVP verification spine, with a reviewer start-here table.
- Repaired verifier CI failures and enforced quality gates (#36).
- Repaired manifest binding semantics (#69).
- Reconciled portfolio status to the 2026-10-06 evidence boundary (#79).
- CI propagates simulator failures and restricts workflow token scope (#115).
- An action can no longer change the proposal it was authorized for (#118).
- The operator rehearsal rejects an all-zero commit SHA before checkout (#147).

## 0.5.0

### Status

Initial public verification spine for:

- authority/refusal signature verification,
- replay-cache protection,
- schema-aligned validation,
- release provenance generation and verification.
