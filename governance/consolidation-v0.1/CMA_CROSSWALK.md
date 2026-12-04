# CMA-CONSOLIDATION-001 — WC-4R crosswalk (candidate)

Review-only. No change to the canonical owner assignments, AP-0001, evidence ladder or operational standing. E2 / W0 / O0 withheld / HOLD / production prohibited.

CMA in [Math_Build1994 PR #10](https://github.com/ryansctt1994-sudo/Math_Build1994/pull/10) is a qualification **consumer and coordinator**, not a replacement for the four-repository consolidation campaign. The machine-readable [crosswalk](cma-crosswalk.json) maps work to existing candidate families in [catalog.json](catalog.json). It is not an event ledger or a new canonical inventory. Pins describe inspected revisions, not claims of qualified dependencies; the MathBuild revision is a draft-branch pin.

| Existing owner | CMA relationship |
|---|---|
| Weaver_Os | Owns portfolio registry, canonical runtime contracts, authorization, receipts, checkpoint and replay verification. |
| Assurance-Lab | Owns finite-state evaluation and mutation/negative-control research. CMA runs its existing pinned quick snapshot campaign rather than copying it. |
| Alpha-OmegaLeanTeam | Owns the formal theorem registry, mutation oracle and refinement/proof replay. MathBuild and K22 remain version-isolated proof sources and consumers. |
| Weaver--Cathedral- | Owns isolated integrations, hardware simulation and agent-adapter staging. |
| Math_Build1994/CMA (candidate) | Coordinates mathematical/scientific component qualification and records fixture-specific tests; no new runtime authority. |

## Reuse decisions

- Existing WX-CJSON-1 and WTIB must be compared on golden vectors before a serialization migration. CMA v1 remains unchanged.
- Existing [WX-CHECKPOINT-1](../specs/WX-CHECKPOINT-1.md) already defines out-of-band pinned witness keys, signed checkpoints, split-view and regression/fork rejection. Use that as the first candidate anchor contract; MMR is a potential extension only, not a prerequisite or duplicate implementation. External custody and independent witnesses remain open.
- PG-001R has already been moved into Weaver contracts/verifier: reuse the canonical copy, not a new clone.
- Historical Triad adversarial fixture remains separate. No original archive, credentials or unsafe implementation imported. The first four tests are fixture-specific, not proof of AAG or Weaver security.
- Preserve the existing 18-family catalog, historical pins and event streams unchanged. Report actual future attempts through their established counting rules only after review. Do not count the same test twice or promote a CI result to independent reproduction.

Next: confirm hosted CMA and Assurance-Lab candidate checks; evaluate current checkpoint verifier against ADV-001/002 with synthetic witnesses and paired controls; reconcile canonicalization; review candidate registry and policy interfaces before E001. No new operational permission.
