# DREAMS PO-01…12 vs CCS PO-001…012: semantic comparison

- **Canonical set:** DREAMS PO-01…PO-12, as supplied by the owner (`DREAMS_CANONICAL_BASELINE.md`).
- **Compared against:** `Weaver_Os/audit-package/formal/ccs/CCS_PROOF_OBLIGATIONS_v1.0.md`
(sha256 `4628063f…2030e`), classified by the owner as a *candidate constitutional predecessor*.
- **Method:** each DREAMS obligation was read for what it requires, and each CCS theorem
statement for what it states. They were matched on meaning, never on number. Both sets
happen to have twelve items, which proves nothing.

**Caution about CCS status.** Every CCS obligation reads `Evidence: pending`. In CCS,
"MODELED" means the obligation is written in the TLA+ schema
(`CCS_FORMAL_VERIFICATION_SCHEMA_v0.1.tla`). That schema has **not** been run through TLC in
this pass. So "covered by CCS" below means "stated in CCS", not "verified".

## Mapping

Coverage scale: **FULL**, **STRONG-PARTIAL**, **PARTIAL**, **WEAK**, **GAP**.

| DREAMS | Requires (reading of the baseline) | Closest CCS | Coverage | What is missing |
|---|---|---|---|---|
| PO-01 Human authorization | A human authorizes consequential execution | PO-006 (CAL cannot execute), PO-007 (MAL cannot authorize) | **PARTIAL** | CCS states only the negative half: certain layers may not execute or authorize. No CCS obligation names a human or a human authorization receipt. |
| PO-02 Authority non-escalation | No path increases execution authority, including EAL-INV-001 (content-identity reconciliation must not raise acceptance or authority) | PO-008 permission non-expansion; PO-012 no hidden authority expansion; PO-006/007 | **STRONG-PARTIAL** | PO-008 *permits* expansion given "accepted proof and admissible governance"; DREAMS needs that path to be explicit and human-authorized. Nothing covers the content-identity → acceptance channel of EAL-INV-001. |
| PO-03 Epistemic separation | Content identity, verification evidence, epistemic acceptance and execution authority stay distinct | PO-006/007 (proposal ≠ execution ≠ authorization), PO-009 | **PARTIAL** | Proposal, routing and execution are separated, but evidence is not separated from acceptance. CCS has no acceptance concept. |
| PO-04 Independent evidence promotion | Independent verification before consequential promotion | CCS "Evidence Rule" and status ladder (MODELED → … → INTERDEPENDENTLY_REPRODUCED → EXTERNALLY_AUDITED) | **WEAK** | In CCS this is a rule about the document's own process (meta-level), not a property of the system. No system obligation forbids promotion without independent receipts. |
| PO-05 Canonical encoding | One canonical byte encoding for everything that is hashed or signed | none | **GAP** | At least three canonicalization profiles coexist (SOURCE_INVENTORY: `cathedral-cjson-2`, `canon.py`, RFC 8785). |
| PO-06 Ledger integrity | Ledger cannot be rewritten, reordered or deleted undetectably | PO-005 Chronicle append-only | **STRONG at model level** | Runtime refinement gap: the shipped Chronicle accepts tail truncation under `verify()` alone (COUNTEREXAMPLES C1). |
| PO-07 Freshness and rollback resistance | A stale or rolled-back state is detected; authenticated freshness (EAL-AAP) | PO-005 (the model forbids deletion) | **WEAK-PARTIAL** | No freshness, authenticated time or external commitment. Runtime rollback to the last anchor is accepted (C3). |
| PO-08 Atomic protected-state effects | A protected-state change either commits completely with its authorization consumed, or not at all | PO-004 immutable-zone protection | **PARTIAL** | Protection is stated, but not atomicity, not single-use consumption of an authorization, and not crash consistency. |
| PO-09 Effect completeness | Every effect is mediated and recorded; no unrecorded side effects | PO-010 origin trace in quarantine; PO-011 eventual resolution | **WEAK** | No "every external effect has a ledger record" obligation. |
| PO-10 Protected adaptive memory | Adaptive memory cannot alter governance or authority | PO-004; PO-002 Genesis preservation | **PARTIAL** | Neither names adaptive memory or cognition (RHI Mynd). The coverage is only implicit through immutable zones. |
| PO-11 Formal-to-runtime refinement | Runtime code provably or testably implements the formal model | none | **GAP** | CCS is model-only. COUNTEREXAMPLES C1/C3 show model and runtime differ for the ledger. |
| PO-12 Fail-closed integration | Any error, ambiguity or missing dependency yields denial | PO-009 (ESCALATE/QUARANTINE cannot silently execute), PO-003 Pi-Gate soundness | **PARTIAL** | CCS covers ambiguity, not exceptions or missing components. The CGIR gate raises on every BLOCK path when run on the reconstruction (COUNTEREXAMPLES G1): fail-closed depends on the caller. |

## Runtime evidence found outside CCS (not part of the CCS comparison)

- **PO-08:** `Weaver--Cathedral-/core/authority/protected_commit.py` commits protected state, consumes a
  single-use Ed25519 grant, and writes the journal and outbox in **one** SQLite transaction. Its 35 tests
  pass (TEST_LEDGER §G). This is reference-profile evidence for one operation (`counter.increment`),
  E2-scoped.
- **PO-09:** `external_effect_001` models `local commit ≠ external observation` (PREPARED → DISPATCHED →
  UNKNOWN_EFFECT → CONFIRMED, idempotent retry). Synthetic, local only. Its verifier passes tampered
  bundles under `python -O` (COUNTEREXAMPLES §7).

## CCS obligations with no DREAMS counterpart

| CCS | Note |
|---|---|
| PO-001 Type safety | Infrastructure property; could serve as a lemma under PO-05 and PO-11 |
| PO-011 Liveness | DREAMS has **no liveness obligation**. CCS adds one, and COUNTEREXAMPLE C4 (an honest ledger rejected after growth) is a real liveness defect. Worth owner consideration. |
| PO-012 Regime transition consistency (the non-contradiction half) | Only the "no hidden authority expansion" half maps onto DREAMS PO-02 |
| PO-002 Genesis preservation | Maps to DREAMS only indirectly (PO-10) |

## Summary

| Coverage | Obligations |
|---|---|
| FULL | none |
| STRONG or STRONG-PARTIAL | 2 (PO-02, PO-06) |
| PARTIAL | 5 (PO-01, PO-03, PO-08, PO-10, PO-12) |
| WEAK or WEAK-PARTIAL | 3 (PO-04, PO-07, PO-09) |
| GAP | 2 (PO-05, PO-11) |

So CCS is a plausible **predecessor** for the authority and ledger part of DREAMS, but it is
**not equivalent**. It has no concepts for human authorization, epistemic acceptance,
canonical encoding, freshness, atomicity, effect completeness or refinement.

All of this is an analyst's reading of short theorem statements (E2-scoped, unreviewed). It
is not a proof of anything.
