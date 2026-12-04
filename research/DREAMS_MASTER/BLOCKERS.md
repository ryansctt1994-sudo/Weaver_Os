# Blockers (documented, work continued around them)

| # | Item | Blocker | What would unblock it |
|---|---|---|---|
| B1 | Save the DREAMS master overview | No document named "DREAMS" exists in Dropbox, Drive or GitHub (searched by name and content). | The checklist itself is saved as `DREAMS_MASTER_OVERVIEW.md`. If a longer narrative overview exists, e.g. in a chat, paste or upload it. |
| B2 | Twelve constitutional proof obligations | No file by that name; best match is CCS PO-001…PO-012 (see SOURCE_INVENTORY). | Owner confirms that this is the intended set. |
| B3 | Master Research Registry; Campaigns 001/002 | No file titled "Master Research Registry", "Campaign 001" or "Campaign 002" anywhere. | Candidates listed in SOURCE_INVENTORY (Six-System Master Registry v1.0–1.2; `00_MASTER_REGISTRY`; LEAN and Persistent-Replay campaigns). Owner confirms the mapping, or supplies the right name. |
| B4 | Full hash census of Dropbox and Drive | ~470 MB in Dropbox, plus Drive. Hashing needs a download per file; Dropbox links come 25 per call. Done for 16 files this pass. | Continue in batches. Reuse `WEAVER_NEXUS_BYTE_HASH_REGISTRY_2026-07-30.json` (Drive) as a starting point. Dropbox's `content_hash` is enough to detect duplicates without downloading. |
| B5 | Sentinel-Substrate builds / Rust tests | Neither copy is a complete workspace (SOURCE_INVENTORY). Crate manifests survive only as flattened `Cargo (N).toml` files. | Reconstruct a **derived** workspace in a scratch directory by matching each `Cargo (N).toml` `name =` to its crate. Originals stay untouched. |
| B6 | CGIR Python recovery | `cgir.py` needs `.canonical` (found: Dropbox `/Cathedral/from_cathedral_2/canonical.py`, not yet fetched). The gate it supports (`cgir_gate.py`) and its `INT-*` tests were not in the recovery folder. | Fetch `canonical.py` and `canon.py`; search for `cgir_gate.py` and `SALVAGE_RECEIPT`. |
| B7 | Independent (E4) MMR reproduction | Needs a party outside the project. The Rust implementation here is spec-only but AI-authored on the owner's behalf. | An outside implementer runs `chronicle_conformance.py` against their own code. |
