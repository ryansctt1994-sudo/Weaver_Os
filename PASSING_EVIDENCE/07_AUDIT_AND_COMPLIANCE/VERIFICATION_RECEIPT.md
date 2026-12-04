# R16-R2 — Verification receipt

- Baseline preserved: R16-R1 at `7327f01`. The R1 files are byte-unchanged; check with `sha256sum -c ../WEAVER_NEXUS_DREAMS_MASTER_R16-R1/SHA256SUMS`.
- Access: Dropbox (search, list, fetch, download through temporary links), Google Drive (search, read, download), GitHub code search. All read-only. No file in Dropbox or Drive was created, modified, moved, shared or deleted.
- Integrity checks performed:
  - each Dropbox download was compared with its Dropbox `content_hash`: 6 files OK;
  - each Dragon-64 receipt's pinned `sha256.script` was compared with the recovered script: 3 of 3 match;
  - the v0.2 receipt's `sha256.results` was compared with the verification JSON: match;
  - the Drive and Dropbox copies of the shared Dragon-64 scripts were compared: identical;
  - the CCS source sha256 was re-checked: `4628063f…` unchanged.
- Executions: **none** of the recovered code. The only commands run were hashing, text extraction from docx and html, and file listing.
- Not verified: the Alpha-Omega PDF bytes (read as extracted text only); the Assurance-Lab zip (not available); any claim's mathematical or operational truth.
- Classification changes: C-021 (R1 error corrected), C-023, C-024, C-025, C-026, plus new C-NEW-01..03. None is an assurance promotion. Standing is unchanged: R4 / E2-SCOPED / W0 / O0 / HOLD.
- Checksums: `SHA256SUMS` covers every file in this directory except itself.
