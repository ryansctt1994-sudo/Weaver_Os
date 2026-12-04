# Source inventory (partial: first pass, 2026-12-04)

This is a map of where things are, not a full hash census. Size-equal pairs are
**candidates** for duplicates until hashed. "Verified identical" means equal SHA-256.

## GitHub (5 repos, all cloned and test-run; see TEST_LEDGER §A)

`Weaver_Os` (400 files), `Weaver--Cathedral-` (97), `Delta-717` (28), `cathedral-verified` (14),
`zorel-kernel` (17).

## Dropbox (~470 MB)

Root: 91 loose files + 9 folders.

| Folder | Size | Notes |
|---|---|---|
| `/WEAVER_NEXUS` | 332 MB | Organized 00–08 + 90_REVIEW_REQUIRED, `consolodate`, `Passing`, `from_cathedral_2` |
| `/WEAVER_NEXUS/00_MASTER_REGISTRY` | — | **Best candidate for the "Master Research Registry"**: CATHEDRAL_MASTER_MANIFEST, CATHEDRAL_OS_FINAL_REGISTRY, CATHEDRAL_OS_ARTIFACT_REGISTRY, `PORTFOLIO/` (PORTFOLIO_REGISTER.pdf ×2, Integrated Portfolio zips 2026-10-19, CROSS_LANE_HANDOFF 2026-11-19, Research Atlas PDF) |
| `/Cathedral` | 102 MB | VOID_OS runtime/swarm, Consolidation_Intake, `from_cathedral_2` (has `canonical.py`, `canon.py`, CATHEDRAL_WITNESS_KIT_v2.1.zip) |
| `/_REVIEW_DUPLICATES` | 15 MB | Already set aside by owner; not touched |
| `/motherload` | 12.8 MB | Sorted 01–10 + 90_PROBABLE_DUPLICATES + 99_OFF_PROJECT; `03_GOVERNANCE_KERNEL` has witness_kit copies |
| `/PROJECTS` | 3.3 MB | CHRONICLE_MMR_RECOVERY, CHRONICLE_HASH_CHAIN_RECOVERY, CGIR_RECOVERY (16 files downloaded and verified: `hashes/`), FACECORE-P0, NEURAL_COSMOS, OPEN_CIRCLE, CIVILIZATION_FORESIGHT_ATLAS |
| `/Labyrinth` | — | Sentinel-Substrate-organized (1) and (2); flattened `from_cathedral_2/Cargo (N).toml` files |
| `/_JOINT`, `/_OTHER`, `/_THIRD_PARTY` | — | not yet listed |

### Sentinel-Substrate: two distinct trees (comparison from listings)

| | `WEAVER_NEXUS/02_ENGINEERING/Cathedral/Sentinel-Substrate-organized` (A) | `…/Sentinel-Substrate-organized (2)` (B) |
|---|---|---|
| Size | 67 KB | 250 KB |
| Root workspace `Cargo.toml` | **absent** | present (1,291 B) |
| Crate `lib.rs` sizes | 0.4–1.4 KB (stub-like) | 1.8–5.9 KB |
| `cgir-types/src/lib.rs` | 13,002 B | 13,002 B (same size, so probably the same file) |
| Per-crate `Cargo.toml` | mostly present | **many missing** |
| Extra | — | `tests/adversarial/threat_model.py`, `execution/cgir/schema/cgir_schema.py`, `epistemic/archive/recall_protocol.py`, archive READMEs |

Neither tree builds on its own. B looks like the later, fuller version. Its missing crate
manifests appear to survive as flattened `Cargo (N).toml` files under
`/Labyrinth/from_cathedral_2` and `/Labyrinth/Labyrinths_Laboratory_fragment_2026-06`.

### Verified latest versions

| Lineage | Latest | Evidence |
|---|---|---|
| Chronicle hash-chain | GitHub `cathedral-verified/chronicle/chronicle.py` | passes both test suites; superset of recovered `chronicle-3.py` |
| MMR reference | `chronicle_mmr_reference-1.py` == zipped reference (v1.0.1) | byte-identical (cmp) |
| MMR golden vectors | loose CSV == both zipped CSVs | byte-identical; sha256 manifests OK |

### Duplicate candidates (size-equal, not yet hashed)

Root ↔ `/motherload/03_GOVERNANCE_KERNEL`: `witness_kit.py` (20,563 B), `witness_kit_v0.5.py` (22,427 B),
`witness_kit_v0.5.1.py` (24,313 B). Root pairs: `WITNESS_RECORD.md`/`-1` (2,783 B),
`Wikipedia_corpus_synthesis.md`/`-1` (19,951 B), `scaffold_interactive.html`/`-1` (58,669 B),
`scaffold_interactive_v0.2-1/-2.html` (102,113 B), Sinkholes report `.docx`/`-1` (58,416 B).
`/PROJECTS/FACECORE-P0`: v0.1 ×3 (50,462 B) and v0.1.1 ×3 (46,424 B).
`WEAVER_NEXUS_OVERALL_PORTFOLIO_STATUS_2026-08-15.md`/`-1` (81,872 B).

## Google Drive (registry / campaign candidates found by search)

| Item | Note |
|---|---|
| `Weaver_Nexus_Six_System_Master_Registry_v1.0 / v1.1_CORRECTED / v1.2_NEWKIN .zip` | **Master Registry lineage**; v1.2 (2026-09-18) is latest by version and date |
| `WEAVER_LEAN_CAMPAIGN_2026-10-26.zip` and `(1).zip` | both 2,028,894 B, probable duplicates. Campaign candidate |
| `Weaver_Persistent_Replay_Campaign_2026-10-21.zip` | 2,854,103 B. Campaign candidate |
| `WEAVER_NEXUS_BYTE_HASH_REGISTRY_2026-07-30.json` | existing byte-level duplicate registry (1.5 MB); reuse before re-hashing |
| `WEAVER_CATHEDRAL_SOURCE_REGISTRY_R3.sqlite`, `…VISUAL_SOURCE_REGISTRY_2026-10-17_R1` (Sheet) | prior source registries |
| `weaver-formal-core-v0.3-lean-verified.zip`, `Weaver_Lean_Formalization_Roadmap_2026-09-12.md` ×2 | Lean sources (Section 4): roadmap reports Lean 4.19.0 checked 74 declarations in v0.2.0-rc2 |
| `weaver_a717_disk_replay_v03_signed_anchored (1).zip` | A717 disk-replay (Section 2) |
| `PROTO-SR-2.zip`, `angela-os-v0.2.0/0.2.1.zip`, `Weaver_Claim_Register_Candidate_2026-10-28.zip`, `Weaver_Evidence_Upgrade_2026-10-28.zip` | Section 2/6 items |

## The twelve constitutional proof obligations

Best match: `Weaver_Os/audit-package/formal/ccs/CCS_PROOF_OBLIGATIONS_v1.0.md`
(sha256 `4628063f…2030e`). PO-001…PO-012: 7 MODELED, 1 MODELED/FAIRNESS_PENDING,
1 MODELED/PARTIAL, 3 UNMODELED/PARTIAL. Its own conclusion: "no Tier-3 verification
authority is claimed." It sits next to `CCS_FORMAL_VERIFICATION_SCHEMA_v0.1.tla` and
`CCS_COUNTEREXAMPLE_SUITE.md`. It is already saved in git, so no second copy was made.
**Needs owner confirmation** that this is the set meant.
