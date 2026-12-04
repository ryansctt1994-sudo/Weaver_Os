# Architecture crosswalk (proposed; not verified runtime dependencies)

Each row maps a proposed component to its responsibility, the **evidence we hold**, and its
standing. A component appearing here does not imply it is integrated, tested together with the others,
or authorized to act.

| Component | Proposed responsibility | Evidence held here | Standing |
|---|---|---|---|
| DREAMS | Decision intelligence orchestration | DREAMS_MASTER folder; obligations comparison | PROPOSED |
| PHILOSOPHIA | Dialectical and epistemic reasoning | none in this environment | UNRESOLVED |
| RHI Mynd | Adaptive cognition, memory separation | none in this environment | UNRESOLVED |
| EAL / EAL-AAP | Epistemic acceptance boundary | references only (C-038) | UNRESOLVED |
| WFIC | Mathematical and formal infrastructure | Dragon-64, K22: not located (C-023–025) | UNRESOLVED |
| Alpha-Omega | Formal authority invariants | catalog candidate NOT_RUN (C-026) | REPORTED_EXTERNAL |
| CATHEDRAL | Constitutional resource-owner enforcement | protected_commit probe (C-009–013) | VERIFIED_LOCAL (scoped) |
| CGIR | Governance admission and validation | original modules, NaN probe (C-004–008) | VERIFIED_LOCAL; fail-open CONTRADICTED for NaN (C-005) |
| Weaver OS | Protected computational execution | runtime and gate tests; not re-run this pass | PROPOSED |
| Chronicle | Cryptographic evidence continuity | probes, candidate, MMR conformance (C-014–019) | VERIFIED_LOCAL / VERIFIED_ARTIFACT; runtime gaps |
| WITNESS | Independent reproduction and challenge | W0: no independent witness | UNRESOLVED |
| Lucifer Latch | Experimental hardware veto | simulation testbench; cycle figure unresolved (C-022, C-040) | VERIFIED_ARTIFACT (simulation only) |
| Grand Convergence | Sovereign interoperability | none implemented | PROPOSED research program (C-041) |

## Non-equivalence rules
- Naming alignment across sessions does not establish equivalence of two components.
- DCT-001–012 and PO-01..12 are separate namespaces. Their correspondence has not been established
  and must not be declared (C-039).
