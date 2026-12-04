# Weaver_Os claim-audit baseline (pre-existing, on `main`)

Auditor: Weaver--Cathedral- `skills/governance/claim_audit` at `cd34963b` (the ref CI pins). Run on `main` @ `08161b2` with no DREAMS files present.
Result: passed=False, errors=32, warnings=16, report_hash `e4aa5cbcdd40eb7c16854bf8ebe1e5ae810cefdd86a7339c23429d31140dfbea`.

These errors are **not** introduced by PR #156; the count is identical with and without `research/DREAMS_MASTER/`. Weaver_Os CI does not currently run this auditor. Recorded only; none were changed.

| # | File:line | Term | Excerpt |
|---|---|---|---|
| 1 | `PORTFOLIO_STATUS.md:23` | validated | **Architecturally advanced · substantially implemented in bounded areas · locally evidence-bearing · independe |
| 2 | `PORTFOLIO_STATUS.md:141` | production-ready | 5. “Verified,” “proven,” “production-ready,” “independent,” and equivalent language must name the exact eviden |
| 3 | `audit-package/E3_1_RECEIPTED_REPLAY_PACKAGE.md:27` | safe | - Replay-safe |
| 4 | `audit-package/REPLAY_REPORT.md:23` | safe | Replay-safe actions: |
| 5 | `demo/boundary_integrity_demo.py:150` | validated | print("AXIOM STATUS  : Conservation Validated. The Throne Remains Empty.") |
| 6 | `docs/ENFORCED_VS_METADATA.md:44` | validated | \| `registry_id` \| Runtime enforced when a sequence store is supplied \| Must be a non-empty string; names th |
| 7 | `docs/ENFORCED_VS_METADATA.md:64` | validated | \| `replay_domain.scope_hash` \| Runtime enforced \| Used in replay key and schema-validated when production s |
| 8 | `docs/P0_MAIN_RELANDED_SOURCE_MAP_2026-11-11.md:17` | validated | The GitHub compare API identifies the shared ancestor above and reports PR #91 `47 ahead / 37 behind` the insp |
| 9 | `docs/architecture/UNIFIED_SYSTEM_OUTLINE.md:164` | validated | policy version, payload hash, admissibility, replay result, verifier) validated |
| 10 | `docs/triadic-controls/ARCHITECTURE.md:37` | safe | Level 1 — Safe hold |
| 11 | `docs/triadic-controls/README.md:3` | autonomous | `triadic-controls` is an authority-decay and cryptographic authorization-control framework for high-stakes aut |
| 12 | `docs/triadic-controls/README.md:105` | secure | The v0.5.0 baseline is structurally hardened for local integration pilots, but safety-critical deployment stil |
| 13 | `docs/triadic-controls/ROADMAP.md:57` | safe | - Add events for root registry validation, signature validation, replay detection, quorum failure, authority l |
| 14 | `docs/triadic-controls/ROADMAP.md:90` | secure | ## v1.0.0 — Mandatory Secure Mode |
| 15 | `governance/consolidation-v0.1/README.md:29` | validated | `catalog.json` contains **18 candidate families**. `events.jsonl` starts empty: **0 fresh attempts, 0 fresh pa |
| 16 | `governance/specs/WX-CJSON-1.md:16` | safe | \| Integers in `[-(2^53-1), 2^53-1]` \| The I-JSON safe range. Larger integers lose precision in JavaScript an |
| 17 | `hardware/lucifer_latch/README.md:66` | safe | - Once TRIGGERED, no input except reset changes anything. Unknown state encodings fail safe to |
| 18 | `hardware/lucifer_latch/lucifer_latch.v:86` | safe | // Fail-safe: unknown state triggers latch |
| 19 | `operator-kit/local_vs_cloud_routing_policy.md:39` | validated | - Treating fast local inference as validated cognition. |
| 20 | `packages/contracts/weaver_contracts/canonical.py:9` | safe | - floats are rejected, and so are integers outside the I-JSON safe range |
| 21 | `packages/contracts/weaver_contracts/canonical.py:89` | safe | raise CanonicalizationError(f"integer outside the I-JSON safe range: {value}") |
| 22 | `packages/contracts/weaver_contracts/canonical.py:128` | safe | raise CanonicalizationError(f"integer outside the I-JSON safe range: {text}") |
| 23 | `packages/contracts/weaver_contracts/pg001r.py:174` | clinical | raise ContractError(f"unknown clinical safety level: {clinical_level!r}") |
| 24 | `packages/contracts/weaver_contracts/vectors/wx_cjson_1.json:169` | safe | "id": "X10-int-over-safe", |
| 25 | `packages/contracts/weaver_contracts/vectors/wx_cjson_1.json:171` | safe | "reason_contains": "safe range" |
| 26 | `packages/contracts/weaver_contracts/vectors/wx_cjson_1.json:174` | safe | "id": "X11-int-under-safe", |
| 27 | `packages/contracts/weaver_contracts/vectors/wx_cjson_1.json:176` | safe | "reason_contains": "safe range" |
| 28 | `packages/runtime/weaver_runtime/gate.py:109` | validated | """The proposal as submitted: its canonical bytes and its validated id.""" |
| 29 | `packages/runtime/weaver_runtime/veto.py:100` | safe | else:  # unknown encoding: fail safe |
| 30 | `tests/contracts/test_pg001r_contracts.py:93` | clinical | ({"clinical_safety_level": "C9"}, "clinical"), |
| 31 | `tools/mathos_bench/mathos_bench_claimset_key_v0_1.json:98` | independently verified | "text": "A second LLM agreed with the critique, so the result is independently verified.", |
| 32 | `tools/mathos_bench/mathos_bench_v0_1.py:8` | certified | 2. Judgment checks that require a human or other certified independent judge. |

Total listed: 32
