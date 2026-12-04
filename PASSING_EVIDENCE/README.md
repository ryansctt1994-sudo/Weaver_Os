# PASSING_EVIDENCE — bounded consolidation

**PARTIAL — not an exhaustive portfolio sweep.** Source: Weaver_Os @ `228388f3dbbb01ab533824dd2dfb1e6036c686f2`. Evidence reviewed for recorded scope; no new tests or independent reproductions. R4 / E2-SCOPED / W0 / O0 / HOLD.

- 34 exact-blob copies (61030 bytes); 2 CI metadata snapshots with 10 successful provider runs.
- 558 tracked source files and 132 directories recursively inventoried; 50 adjudicated for collection; 508 not adjudicated.
- Zero moves or deletions. Node is configured-scope only. C7/C8 final expected-outcome campaign includes deliberately failing old and negative-control outcomes.

## Navigation

[Human-readable manifest](10_MANIFESTS_AND_SUMMARIES/MANIFEST.md) · [JSON manifest](10_MANIFESTS_AND_SUMMARIES/MANIFEST.json) · [SHA-256](10_MANIFESTS_AND_SUMMARIES/SHA256SUMS) · [Discovery](00_INDEX/DISCOVERY_INDEX.json) · [Exclusions](00_INDEX/EXCLUSIONS.md) · [Coverage](10_MANIFESTS_AND_SUMMARIES/COVERAGE.json) · [Reproduction](00_INDEX/REPRODUCTION.md)

From this directory run `sha256sum -c 10_MANIFESTS_AND_SUMMARIES/SHA256SUMS`. Compare original paths at the pinned ref. Git does not preserve per-file filesystem mtimes. Source histories are untouched. Identity checks do not establish correctness.

## Evidence index

- [PE-001 — pytest_authority.log](09_HISTORICAL_PASSES/Authority/pytest_authority.log) — 237 tests passed
- [PE-002 — pytest_authority_O.log](09_HISTORICAL_PASSES/Authority/pytest_authority_O.log) — 237 passed under -O; assertion warning retained; not demo verifier safety
- [PE-003 — pytest_protected.log](09_HISTORICAL_PASSES/Authority/pytest_protected.log) — 35 protected-commit/external-effect/schema tests passed
- [PE-004 — conf_python.log](09_HISTORICAL_PASSES/MMR/conf_python.log) — 8197/8197 canonical counts; explicit conformance PASS
- [PE-005 — conf_rust.log](09_HISTORICAL_PASSES/MMR/conf_rust.log) — 8197/8197 canonical counts; explicit conformance PASS
- [PE-006 — conf_node.log](09_HISTORICAL_PASSES/Scope_Limited/conf_node.log) — 8193/8193 configured cases pass; 4 full-corpus counts omitted; not full conformance
- [PE-007 — selftest.log](09_HISTORICAL_PASSES/MMR/selftest.log) — 9 explicit positive checks; BLAKE3 self-test
- [PE-008 — verify.log](09_HISTORICAL_PASSES/MMR/verify.log) — 8197 roots and positions; 16 proofs; expected tamper rejection; ledger B distinguishes void duplicate mutation_sibling.log
- [PE-009 — phase1_navigation_selftest.log](09_HISTORICAL_PASSES/MMR/phase1_navigation_selftest.log) — 200000 leaf positions, 0 divergences; old formula fails as expected
- [PE-010 — pytest_crosswalk-0.3.1.log](09_HISTORICAL_PASSES/Crosswalk/pytest_crosswalk-0.3.1.log) — 107 passed, 5 subtests passed
- [PE-011 — aegis_cesk.log](09_HISTORICAL_PASSES/CGIR/aegis_cesk.log) — 20 passed, 0 failed
- [PE-012 — cgir_core.log](09_HISTORICAL_PASSES/CGIR/cgir_core.log) — 24 passed, 0 failed
- [PE-013 — cgir_determinism.log](09_HISTORICAL_PASSES/CGIR/cgir_determinism.log) — 18 passed, 0 failed
- [PE-014 — cgir_gate.log](09_HISTORICAL_PASSES/CGIR/cgir_gate.log) — 21 passed, 0 failed; later fail-open counterexample remains
- [PE-015 — cgir_guardian_bridge_with_motherload_bridge.log](09_HISTORICAL_PASSES/CGIR/cgir_guardian_bridge_with_motherload_bridge.log) — 12 passed, 0 failed; NaN counterexample not covered
- [PE-016 — cgir_ledger.log](09_HISTORICAL_PASSES/CGIR/cgir_ledger.log) — 24 passed, 0 failed
- [PE-017 — cgir_signal_algebra.log](09_HISTORICAL_PASSES/CGIR/cgir_signal_algebra.log) — 29 passed, 0 failed; threshold discrepancy remains
- [PE-018 — cgir_types.log](09_HISTORICAL_PASSES/CGIR/cgir_types.log) — 21 passed, 0 failed
- [PE-019 — cgir_validator.log](09_HISTORICAL_PASSES/CGIR/cgir_validator.log) — 25 passed, 0 failed
- [PE-020 — council_resolver.log](09_HISTORICAL_PASSES/CGIR/council_resolver.log) — 21 passed, 0 failed
- [PE-021 — guardian_slot.log](09_HISTORICAL_PASSES/CGIR/guardian_slot.log) — 28 passed, 0 failed
- [PE-022 — hashchain.log](09_HISTORICAL_PASSES/CGIR/hashchain.log) — 29 passed, 0 failed; truncation limitations remain
- [PE-023 — tau_baseline_generator.log](09_HISTORICAL_PASSES/CGIR/tau_baseline_generator.log) — 26 tests passed, 0 failed; 50 seeded nominal runs
- [PE-024 — test_watcher_council.log](09_HISTORICAL_PASSES/CGIR/test_watcher_council.log) — 30 passed, 0 failed
- [PE-025 — watcher_a.log](09_HISTORICAL_PASSES/CGIR/watcher_a.log) — 12 passed, 0 failed
- [PE-026 — watcher_b.log](09_HISTORICAL_PASSES/CGIR/watcher_b.log) — 9 passed, 0 failed
- [PE-027 — receipt.log](09_HISTORICAL_PASSES/CGIR/receipt.log) — 25 passed, 0 failed
- [PE-028 — campaign.tsv](01_TEST_RESULTS/Regression/campaign.tsv) — 14 final expected exit outcomes; M0 17/17; old false greens intentionally retained
- [PE-029 — pytest_crosswalk.log](09_HISTORICAL_PASSES/Crosswalk/pytest_crosswalk.log) — 81 passed; historical separate version
- [PE-030 — witness_package_dryrun4.log](09_HISTORICAL_PASSES/MMR/witness_package_dryrun4.log) — All expected outcomes observed; negative control builds and exits 1 as required
- [PE-031 — chronicle_candidate_run.log](09_HISTORICAL_PASSES/Chronicle/chronicle_candidate_run.log) — 37/37 normal and optimized; documented limitations; candidate not canonical
- [PE-032 — worm_ledger_selftest.log](09_HISTORICAL_PASSES/WORM/worm_ledger_selftest.log) — 13 passed, 0 failed; not truncation resistance
- [PE-033 — weaver_os_verify_all_report.json](02_VALIDATION/weaver_os_verify_all_report.json) — overall PASS, clean tree, 39 nested PASS status fields, 7 verifiers; historical exact commit
- [PE-034 — VERIFICATION_RECEIPT.md](07_AUDIT_AND_COMPLIANCE/VERIFICATION_RECEIPT.md) — Reported successful integrity checks only; no recovered code executed
- [PE-035 — weaver_os_228388f.json](03_BUILD_AND_CI/weaver_os_228388f.json) — 9 provider run records explicitly completed with success; no job-level verification
- [PE-036 — cathedral_verified_b2ac429.json](03_BUILD_AND_CI/cathedral_verified_b2ac429.json) — 1 provider run records explicitly completed with success; no job-level verification

## Reconciliation result

[Final reconciliation receipt](10_MANIFESTS_AND_SUMMARIES/RECONCILIATION.json): 36/36 destination SHA-256 and size checks matched, 34/34 original/destination blob identities matched, and all 558 tracked original files were unchanged. This is an integrity pass for the manifested collection only. PR #156 was observed at a newer head `881243c45c38870b06a488a462533d923aba4e76` during reconciliation; it was not incorporated in this pinned-source sweep. Both PR #156 and PR #20 were still draft and unmerged at observation. No independent assurance promotion.
