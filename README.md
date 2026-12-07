# Weaver OS

**Deterministic verification and replay substrate for bounded probabilistic cognition.**

Weaver OS is a compact verification spine for checking authority claims, replay protection, schema alignment, and release provenance. The repository is intentionally kept small: useful code, tests, schemas, and promotion rules stay; speculative or non-executable material belongs in external research notes until it has implementation evidence.

## For reviewers: start here

| Question | Where |
| --- | --- |
| What does the runtime actually enforce, and what is schema-only? | [`docs/ENFORCED_VS_METADATA.md`](docs/ENFORCED_VS_METADATA.md) |
| What is not claimed? | [`audit-package/LIMITATIONS_AND_NONCLAIMS.md`](audit-package/LIMITATIONS_AND_NONCLAIMS.md) and [Security Boundary](#security-boundary) below |
| How do I reproduce the replay package? | [`audit-package/REPRODUCTION_INSTRUCTIONS.md`](audit-package/REPRODUCTION_INSTRUCTIONS.md). Its `SHA256SUMS.txt` is still a placeholder until the package is frozen, so step 1 cannot be completed yet. |
| What earns promotion? | [`docs/PROMOTION_RULES.md`](docs/PROMOTION_RULES.md) |

Fastest local check (about a minute):

```bash
python -m pip install -e ".[dev]"
pytest -q                                  # verifier, policy, replay, release tests
python -m tools.check_verifier_mutations   # verifier gate mutations must be killed
bash demo/run_demo.sh                      # ACCEPT / REJECT / REJECT / DEFER verdict sequence
```

## Portfolio Status

See [`PORTFOLIO_STATUS.md`](PORTFOLIO_STATUS.md) for the canonical portfolio status and [`PORTFOLIO_REGISTRY.md`](PORTFOLIO_REGISTRY.md) for the complete repository/upstream provenance inventory.

## Core Thesis

Cognition may propose, but it cannot authorize itself. Weaver OS turns authority claims into signed, replay-checked, schema-validated artifacts so rejected or invalid claims cannot silently become trusted state.

## Current Scope

This repo currently contains:

| Module or directory | Purpose |
| --- | --- |
| `packages/` | Unified trust domains (UADR-0001): `contracts` (WX-CJSON-1, receipt and anchor shapes, PG-001R contracts), `runtime` (ReceiptLedger, replay caches), `verifier` (CryptoVerifier, ledger verifier, claim transition, PG-001R evaluator) |
| `triadic_controls/` | Triad ledger and authority schemas; `crypto/` is a re-export shim for `packages/` |
| `src/weaver_release_guard/` | Release provenance CLI, OIDC verification, and utilities |
| `canonical/` | Re-export of WX-CJSON-1 (`weaver_contracts.canonical`) |
| `chronicle/` | Defers to the RC1 witness archive; the in-tree successor is `weaver_runtime.ledger` |
| `chronicle-raft/` | Go HTTP attestation snippet |
| `compression/` | Residual monitoring |
| `kernel/` | Defers to the RC1 witness archive |
| `policy/` | `claim_transition` re-export shim; `policy_gate.py` and `signed_verifier_adapter.py` are TODO stubs (C-STUB-001) |
| `receipt/` | Defers to the RC1 witness archive; the receipt contract is `weaver_contracts.receipt` |
| `weaver_auth/` | Identity resolution and bedrock admission/pathology checks |
| `witness_py/` | Attestation signing helper |
| `tools/` | Archive and ledger verification, verified witness runner, mutation checks, and MathOS benchmark |
| `demo/` | Demonstration inputs and execution scripts |
| `operator-kit/` | Operator runbook and receipt tooling |
| `schemas/` | Shared artifact schemas |
| `tests/` | Verification, policy, replay, and release tests |

Root scripts include `inject_ledger.py` and `verify_attestations.py`. Default
`pytest -q` also collects the admission and pathology tests in
`weaver_auth/bedrock/tests/`. These components have different validation scopes;
being listed here does not imply certification or deployment authority.

## Repository Policy

```text
architecture != authority
specification != implementation
declared_success != replay_verified_success
capability != authorization
```

Promotion requires passing tests, reproducible commands, and explicit receipts. See [`docs/PROMOTION_RULES.md`](docs/PROMOTION_RULES.md).

## Install

```bash
python -m pip install -e ".[dev]"
```

## Run Tests

```bash
pytest -q
```

## Build

```bash
python -m build
```

## CLI

Generate release provenance:

```bash
weaver-release-guard generate \
  --dist-dir dist \
  --manifest manifest.json \
  --slsa provenance.json \
  --out weaver_provenance.json \
  --version 0.5.0 \
  --build-id "$BUILD_ID" \
  --policy-version v0.5.1 \
  --lease-id "$LEASE_ID" \
  --authority-level 3
```

Verify release provenance:

```bash
weaver-release-guard verify \
  dist/example.whl \
  manifest.json \
  weaver_provenance.json \
  --slsa provenance.json
```

## Triad assurance and review documents

- [Evidence labels](docs/triad/EVIDENCE_LABELS.md) and [validation/label assignment procedure](docs/triad/VALIDATION_AND_LABELS.md)
- [Explicit non-claims](docs/triad/NON_CLAIMS.md)
- [Single-writer and distributed boundary](docs/triad/DISTRIBUTED_BOUNDARY.md)
- [Independent-review checklist](docs/triad/EXTERNAL_AUDIT_CHECKLIST.md)
- [P12 negative-control rule](docs/triad/P12_SELF_FALSIFICATION.md)

These pages set review expectations only; they do not establish verified enforcement, independent witnessing, or production authority. See [Gate Zero issue #29](https://github.com/ryansctt1994-sudo/Weaver_Os/issues/29) for the active integration hold.

## Security Boundary

This package verifies cryptographic authorization claims. It does not prove human legitimacy, moral legitimacy, operational safety, or production readiness. Those require higher-level governance, Chronicle/replay evidence, deployment policy, and independent receipts.

## Status

```text
MVP_VERIFICATION_SPINE
ARCHITECTURE_FROZEN
EVIDENCE_NOT_FROZEN
AUTHORITY_NOT_EARNED
```

`weaver_runtime.replay_cache.SQLiteReplayCache` provides a persistent replay cache whose
check-and-record is a single atomic SQLite insert on one host. Production deployment still
requires replay state shared across hosts, operational key management, deployment-specific
governance policy, and independent replay receipts.

## License

MIT
