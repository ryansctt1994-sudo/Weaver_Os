# WN-CONSOLIDATION-001 — candidate consolidation boundary

Status: CANDIDATE_UNRATIFIED. E2 / W0 / O0 / HOLD. Production prohibited.

This is a narrow follow-on to draft PR #153, not a release or authority grant. The source observations in consolidation-plan.json pin main-branch commits; the parent of this change is the federation candidate, not a replacement for canonical main. No source code has been copied from another repository, and all existing source trees, upstream attributions, licenses, and historical evidence remain intact. A repository pin is not proof of its behavior or permission to copy it.

## Ownership decision proposed for review

- Retain UADR-0001 contracts/runtime/verifier separation. The existing Weaver ReceiptLedger is the proposed sole canonical linkage owner; Lumen and legacy ledgers become read-only projections or import adapters only after compatibility tests. Do not implement a second authority engine or ledger to satisfy this plan.
- Cathedral is the protected-effect reference, with atomic local state changes and explicit UNKNOWN_EFFECT handling. Review its draft revocation work separately; do not inherit candidate evidence.
- ZOREL retains the original authorship seal including its historical limitations. New provenance records are separate objects, never a rehash of old evidence.
- Delta's embedded Sentinel is an advisory research input. An uncertainty veto may withhold; an advisory allow cannot grant authority.
- Lumen-Nexus PG-001R remains distinct from missing PG-001. Preserve contradiction dispositions and original evidence terminology.
- Cathedral Verified contributes negative-control requirements; Chronicle CI propagation and latch watchdog are distinct qualifications. No hardware claim follows.
- Pandora, IntrospectionTwin and Assurance-Lab are reference and assurance sources, not runtime privileges.
- OpenShell remains an independently qualified cage. T81 remains independent collaborative research, not a subsystem. Quillan and OpenMythos are external proposal clients, not grant issuers.

## First executable vertical slice (not implemented by this change)

Use one bounded local SQLite protected write with a resource-owned transaction. Bind the exact proposal, policy revision, human approval, nonce, expiry and resource identity. Refuse invalid or revoked grants. Keep the nonce/authorization decision and protected state transition consistent at the resource boundary; capture effect observation separately. Never replay an ambiguous external dispatch. Record a canonical outcome through the single ledger linkage owner. Store an outbox intent durably and archive idempotently; a remote archive failure leaves ARCHIVE_PENDING, never a successful archive claim. Verify retrieval bytes, enforced retention and an externally held checkpoint before evidence review. A WORM archive is not a truth oracle and does not replace complete mediation. No real external side effect, cloud storage provisioning or key creation is authorized by this plan.

## Acceptance order

The machine-readable plan records nine OPEN gates; no gate is closed by this commit. C04 is independently actionable while contracts are reviewed. Use the existing 19 valid and 14 reject WX-CJSON-1 vectors. Preserve all legacy profile bytes. For C04 require clean success, intended negative-control diagnostics, nonzero process exit, failed hosted required check, and restoration to clean success. For C06 use separately controlled retention and checkpoint custody, including rollback and interrupted-write controls. For C07 cover allow, deny, hold, expiry, replay, revocation, ambiguous effect, crash recovery, and archive failure; verify both positive liveness and negative safety outside the candidate process. No same-origin CI or signature substitutes for C08. C09 is a human decision, never an automatic state transition.

## Run the manifest-only checks

    python -m pytest tests/portfolio/test_consolidation_plan.py -q

These tests check the proposed ownership/pin/hold contract and reject manifest mutations. They do not run any component, verify external commits, implement WORM, establish isolation, or qualify the federation. The exact source commit observations must be rechecked before implementation. License and provenance review remain OPEN.
