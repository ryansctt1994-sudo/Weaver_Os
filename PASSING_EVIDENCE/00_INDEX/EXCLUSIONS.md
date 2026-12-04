# Exclusions and limitations

No unreviewed file is classified as a failure. Originals remain in place. Expected-negative standalone failures are not passes; passing expected-outcome campaigns may contain them.

- `research/DREAMS_MASTER/test_results/cgir_original/summary.tsv`: Mixed exit statuses
- `research/DREAMS_MASTER/test_results/cgir_original/test_full_pipeline.log`: Missing bridge import; failed
- `research/DREAMS_MASTER/test_results/cgir_original/test_full_pipeline_with_motherload_bridge.log`: 21 pass, 1 fail; missing acbf_vm
- `research/DREAMS_MASTER/test_results/authority/external_effect_001_run.log`: Manifest alone does not establish success
- `research/DREAMS_MASTER/test_results/authority/external_effect_001_verify.log`: Same bytes as false-green tampered run; excluded conservatively
- `research/DREAMS_MASTER/test_results/authority/ee001_verify_tampered_O.log`: False green under -O
- `research/DREAMS_MASTER/test_results/authority/pe001_verify.log`: Same bytes as false-green tampered run; excluded conservatively
- `research/DREAMS_MASTER/test_results/authority/pe001_verify_tampered_O.log`: False green under -O
- `research/DREAMS_MASTER/test_results/authority/ee001_verify_tampered.log`: Expected rejection; standalone failed process
- `research/DREAMS_MASTER/test_results/authority/pe001_verify_tampered.log`: Expected rejection; standalone failed process
- `research/DREAMS_MASTER/test_results/authority/assert_false_green.tsv`: Mixed expected rejections and false greens
- `research/DREAMS_MASTER/test_results/mmr/conf_rust_negative.log`: Expected negative-control failure; passing campaign retained separately
- `research/DREAMS_MASTER/test_results/mmr/mutation_root.log`: Expected negative-control failure
- `research/DREAMS_MASTER/test_results/root_files/cr1_sha256sums.log`: Exit code only; no checksum mapping
- `research/DREAMS_MASTER/test_results/root_files/cr3_sha256sums.log`: Exit code only; no checksum mapping
- `research/DREAMS_MASTER/WEAVER_NEXUS_DREAMS_MASTER_R16-R1/VERIFICATION_RECEIPT.md`: Context record; no new execution

Known gaps from ledger: witness dry run 1 and mutation_sibling.log are void, the latter byte-identical to genuine verification. Missing Pass 6, hardware log, R13–R15, DCT/EAL-AAP, K22 Lean, Assurance-Lab ZIP, and Dragon-64 outputs not promoted. Node full corpus unexecuted. Other 86 repositories listed, not recursively reviewed. Dropbox /motherload first page (600 entries) and Drive DREAMS search (31 hits) inventoried only. No private connector material copied into repository. No local project mount. Git DNS unavailable.
