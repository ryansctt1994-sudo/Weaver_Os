# Evidence manifest

## PE-001 — pytest_authority.log
- Source: `research/DREAMS_MASTER/test_results/authority/pytest_authority.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/Authority/pytest_authority.log](../09_HISTORICAL_PASSES/Authority/pytest_authority.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Weaver--Cathedral- c78b90b098085b97baeecdb2cf5058b67d5836b5
- Timestamp: not recorded
- Size: 340 bytes; SHA-256: `54c5da2f01e723db442f731e9689bf2777dd267600c28340dcc8fc0277ddd68f`
- Git blob: 03226e1f4c36e3cfeed5b9cdb659cd29677844f1
- Reason: 237 tests passed
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-002 — pytest_authority_O.log
- Source: `research/DREAMS_MASTER/test_results/authority/pytest_authority_O.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/Authority/pytest_authority_O.log](../09_HISTORICAL_PASSES/Authority/pytest_authority_O.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Weaver--Cathedral- c78b90b098085b97baeecdb2cf5058b67d5836b5
- Timestamp: not recorded
- Size: 894 bytes; SHA-256: `6f3c16e746d37ac582946ad40b29af761240b8e1b4b34a5630c455522aacc142`
- Git blob: 3b0cf69125d17e6e17e54a78dfae910ded8afdf1
- Reason: 237 passed under -O; assertion warning retained; not demo verifier safety
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-003 — pytest_protected.log
- Source: `research/DREAMS_MASTER/test_results/authority/pytest_protected.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/Authority/pytest_protected.log](../09_HISTORICAL_PASSES/Authority/pytest_protected.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Weaver--Cathedral- c78b90b098085b97baeecdb2cf5058b67d5836b5
- Timestamp: not recorded
- Size: 99 bytes; SHA-256: `f5e33de12f15ac9ea39db0f81795169d8a75aabe729a25dcabff94320b4c4972`
- Git blob: d3986b27032b95e9636be7fd077c5f8964c92c5e
- Reason: 35 protected-commit/external-effect/schema tests passed
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-004 — conf_python.log
- Source: `research/DREAMS_MASTER/test_results/mmr/conf_python.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/MMR/conf_python.log](../09_HISTORICAL_PASSES/MMR/conf_python.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered MMR phase 1/2; see ledger B/E/F
- Timestamp: not recorded
- Size: 259 bytes; SHA-256: `3cb920f5e81a092547bf6da1b537d95b390cbcb4e403867ed97ab4bc526746eb`
- Git blob: afe5071a45b37efd9f171029bc1a00005db3f21e
- Reason: 8197/8197 canonical counts; explicit conformance PASS
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-005 — conf_rust.log
- Source: `research/DREAMS_MASTER/test_results/mmr/conf_rust.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/MMR/conf_rust.log](../09_HISTORICAL_PASSES/MMR/conf_rust.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered MMR phase 1/2; see ledger B/E/F
- Timestamp: not recorded
- Size: 281 bytes; SHA-256: `2198e9e8af3817f4600abde75abff1280c8895145819b7f2e96869ab25b86b0f`
- Git blob: ffc33c98146dbe48b6379fb482bd30f0be1f75ee
- Reason: 8197/8197 canonical counts; explicit conformance PASS
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-006 — conf_node.log
- Source: `research/DREAMS_MASTER/test_results/mmr/conf_node.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/Scope_Limited/conf_node.log](../09_HISTORICAL_PASSES/Scope_Limited/conf_node.log)
- Status: PASS_CONFIGURED_SCOPE_ONLY; historical
- Version: MMR Node cap 131072; R16-R2
- Timestamp: not recorded
- Size: 303 bytes; SHA-256: `284b8a268154b44a93300a4ae1ac99336e5cdf12c9a71824737b82ac8ce7f6ce`
- Git blob: 0ba7a096f13b19ca2acad87dc8499dc9533d3434
- Reason: 8193/8193 configured cases pass; 4 full-corpus counts omitted; not full conformance
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-007 — selftest.log
- Source: `research/DREAMS_MASTER/test_results/mmr/selftest.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/MMR/selftest.log](../09_HISTORICAL_PASSES/MMR/selftest.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered MMR phase 1/2; see ledger B/E/F
- Timestamp: not recorded
- Size: 413 bytes; SHA-256: `793d201c3c64f1391dcef9b66f375dddb692b08e32f9563243f96e3c0c95a4e2`
- Git blob: a4e0013a117a2917ba15abbc016f514134caffe5
- Reason: 9 explicit positive checks; BLAKE3 self-test
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-008 — verify.log
- Source: `research/DREAMS_MASTER/test_results/mmr/verify.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/MMR/verify.log](../09_HISTORICAL_PASSES/MMR/verify.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered MMR phase 1/2; see ledger B/E/F
- Timestamp: not recorded
- Size: 289 bytes; SHA-256: `4ef6c060d3623b04cafa49ce9e10c28bafb3ca3b63999bd8e9719897b102fbc7`
- Git blob: 2b036d661b9331cb45ec169303095898d98676d5
- Reason: 8197 roots and positions; 16 proofs; expected tamper rejection; ledger B distinguishes void duplicate mutation_sibling.log
- Duplicate aliases: research/DREAMS_MASTER/test_results/mmr/mutation_sibling.log
- Action: copied_exact_git_blob

## PE-009 — phase1_navigation_selftest.log
- Source: `research/DREAMS_MASTER/test_results/mmr/phase1_navigation_selftest.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/MMR/phase1_navigation_selftest.log](../09_HISTORICAL_PASSES/MMR/phase1_navigation_selftest.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered MMR phase 1/2; see ledger B/E/F
- Timestamp: not recorded
- Size: 356 bytes; SHA-256: `577b0c2fc4ab71ff8056968c36f66a8b20257305dc385341fcc0cc46e1097338`
- Git blob: a2553b155e066c9c0385fbde7a70487063107e5b
- Reason: 200000 leaf positions, 0 divergences; old formula fails as expected
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-010 — pytest_crosswalk-0.3.1.log
- Source: `research/DREAMS_MASTER/test_results/root_files/pytest_crosswalk-0.3.1.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/Crosswalk/pytest_crosswalk-0.3.1.log](../09_HISTORICAL_PASSES/Crosswalk/pytest_crosswalk-0.3.1.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Historical crosswalk; exact revision unknown
- Timestamp: not recorded
- Size: 194 bytes; SHA-256: `e766433fdbd7f41a4d9318c010b2133bb558af922c1c83848137fe50806cf5ee`
- Git blob: bc5a5c06137dc958381f8cce48be25f9d8171e44
- Reason: 107 passed, 5 subtests passed
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-011 — aegis_cesk.log
- Source: `research/DREAMS_MASTER/test_results/cgir_original/aegis_cesk.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/CGIR/aegis_cesk.log](../09_HISTORICAL_PASSES/CGIR/aegis_cesk.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered original module; source hash in log where recorded
- Timestamp: not recorded
- Size: 1797 bytes; SHA-256: `98287f9720b670f8527eaa9f48d032de64a5d01277428aebdb6a728c05f2253b`
- Git blob: f6dba5dcd6b6d5010ba2032f0382e0aac89de7fc
- Reason: 20 passed, 0 failed
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-012 — cgir_core.log
- Source: `research/DREAMS_MASTER/test_results/cgir_original/cgir_core.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/CGIR/cgir_core.log](../09_HISTORICAL_PASSES/CGIR/cgir_core.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered original module; source hash in log where recorded
- Timestamp: not recorded
- Size: 1537 bytes; SHA-256: `7ce732c1b927ddf9f462e1f8b5661e83453f56612cf6e53deac75f0099cf84b7`
- Git blob: 83a4821b74e65dfaa856d427e3b685ed5d23afbb
- Reason: 24 passed, 0 failed
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-013 — cgir_determinism.log
- Source: `research/DREAMS_MASTER/test_results/cgir_original/cgir_determinism.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/CGIR/cgir_determinism.log](../09_HISTORICAL_PASSES/CGIR/cgir_determinism.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered original module; source hash in log where recorded
- Timestamp: not recorded
- Size: 1381 bytes; SHA-256: `6cef173933c2b9797acff5cc101b495b2470102d01d48964bfb49d78c7be02e1`
- Git blob: 9c05d764a2e24b168550b7c643c42efe94bbf028
- Reason: 18 passed, 0 failed
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-014 — cgir_gate.log
- Source: `research/DREAMS_MASTER/test_results/cgir_original/cgir_gate.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/CGIR/cgir_gate.log](../09_HISTORICAL_PASSES/CGIR/cgir_gate.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered original module; source hash in log where recorded
- Timestamp: not recorded
- Size: 1444 bytes; SHA-256: `80dfe8c08a0a831f0f706ccac0510a90ef7dafab179b3f1af1778a9e01b8d616`
- Git blob: ad6ce3f85b49d18fc39884236e0903bdc8329d3f
- Reason: 21 passed, 0 failed; later fail-open counterexample remains
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-015 — cgir_guardian_bridge_with_motherload_bridge.log
- Source: `research/DREAMS_MASTER/test_results/cgir_original/cgir_guardian_bridge_with_motherload_bridge.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/CGIR/cgir_guardian_bridge_with_motherload_bridge.log](../09_HISTORICAL_PASSES/CGIR/cgir_guardian_bridge_with_motherload_bridge.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered original module; source hash in log where recorded
- Timestamp: not recorded
- Size: 1156 bytes; SHA-256: `a46b8b832c87caadd6c44fa5fa31409477ba582b3538d68ac417a38863e24c8e`
- Git blob: 9d48884d6087bd3a970c28104717d2b38930e6d5
- Reason: 12 passed, 0 failed; NaN counterexample not covered
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-016 — cgir_ledger.log
- Source: `research/DREAMS_MASTER/test_results/cgir_original/cgir_ledger.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/CGIR/cgir_ledger.log](../09_HISTORICAL_PASSES/CGIR/cgir_ledger.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered original module; source hash in log where recorded
- Timestamp: not recorded
- Size: 1748 bytes; SHA-256: `f345a91cb9729e2e615497342500e59055f17a8f59fc8a32a6450275eedac6c6`
- Git blob: 626ce71fb9c32c821344b3dc7e5ba5574162c683
- Reason: 24 passed, 0 failed
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-017 — cgir_signal_algebra.log
- Source: `research/DREAMS_MASTER/test_results/cgir_original/cgir_signal_algebra.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/CGIR/cgir_signal_algebra.log](../09_HISTORICAL_PASSES/CGIR/cgir_signal_algebra.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered original module; source hash in log where recorded
- Timestamp: not recorded
- Size: 2090 bytes; SHA-256: `de1535ea2696527ac18484abedc0c86f231558df4894c83cb1e4012ff838276e`
- Git blob: 36b6b1efcdc9279ca739058cd76971338f8e19db
- Reason: 29 passed, 0 failed; threshold discrepancy remains
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-018 — cgir_types.log
- Source: `research/DREAMS_MASTER/test_results/cgir_original/cgir_types.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/CGIR/cgir_types.log](../09_HISTORICAL_PASSES/CGIR/cgir_types.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered original module; source hash in log where recorded
- Timestamp: not recorded
- Size: 1363 bytes; SHA-256: `24bbe21bbd7e60b80e454582711f5af40622d21e184ab72f588563feac886aab`
- Git blob: bac68325dde861200174d8f5e5c107b8a3078640
- Reason: 21 passed, 0 failed
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-019 — cgir_validator.log
- Source: `research/DREAMS_MASTER/test_results/cgir_original/cgir_validator.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/CGIR/cgir_validator.log](../09_HISTORICAL_PASSES/CGIR/cgir_validator.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered original module; source hash in log where recorded
- Timestamp: not recorded
- Size: 1610 bytes; SHA-256: `b4833d1097f14bdf2f2127adb92ae891107c81adb8880d5407b600cca8d58a82`
- Git blob: d5de041e7d777d036246f8833a3b3b022711c341
- Reason: 25 passed, 0 failed
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-020 — council_resolver.log
- Source: `research/DREAMS_MASTER/test_results/cgir_original/council_resolver.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/CGIR/council_resolver.log](../09_HISTORICAL_PASSES/CGIR/council_resolver.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered original module; source hash in log where recorded
- Timestamp: not recorded
- Size: 1632 bytes; SHA-256: `a12a5c8ac66bf99123c8b874ce4834443749d59b466ffcbed1c6229d8b2c3ad7`
- Git blob: 929d10a99a1444615f781e19360f019afce4175e
- Reason: 21 passed, 0 failed
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-021 — guardian_slot.log
- Source: `research/DREAMS_MASTER/test_results/cgir_original/guardian_slot.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/CGIR/guardian_slot.log](../09_HISTORICAL_PASSES/CGIR/guardian_slot.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered original module; source hash in log where recorded
- Timestamp: not recorded
- Size: 2042 bytes; SHA-256: `4cb71cae2538d002a83c051a8029b06518ad8abda34236934ea245f404ea4d38`
- Git blob: 03d872d8c319e45c4ff7dff7100857ac1ac8922e
- Reason: 28 passed, 0 failed
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-022 — hashchain.log
- Source: `research/DREAMS_MASTER/test_results/cgir_original/hashchain.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/CGIR/hashchain.log](../09_HISTORICAL_PASSES/CGIR/hashchain.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered original module; source hash in log where recorded
- Timestamp: not recorded
- Size: 2241 bytes; SHA-256: `b0833b65e2244a63ad99ca8da1f5327432feaaa2bd6d58d32bfabf03bc4f854f`
- Git blob: 55097424b2b6bc319754103c6765c89d3b11b474
- Reason: 29 passed, 0 failed; truncation limitations remain
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-023 — tau_baseline_generator.log
- Source: `research/DREAMS_MASTER/test_results/cgir_original/tau_baseline_generator.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/CGIR/tau_baseline_generator.log](../09_HISTORICAL_PASSES/CGIR/tau_baseline_generator.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered original module; source hash in log where recorded
- Timestamp: not recorded
- Size: 2196 bytes; SHA-256: `3c10f48118e65970a1b8153b45e7ef815bf2fd24318376c4a9f35b0edd3268a9`
- Git blob: 17613f4c288fc05147496b3ba2056a72a917ccb6
- Reason: 26 tests passed, 0 failed; 50 seeded nominal runs
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-024 — test_watcher_council.log
- Source: `research/DREAMS_MASTER/test_results/cgir_original/test_watcher_council.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/CGIR/test_watcher_council.log](../09_HISTORICAL_PASSES/CGIR/test_watcher_council.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered original module; source hash in log where recorded
- Timestamp: not recorded
- Size: 1782 bytes; SHA-256: `e374be299a24c83d0254291fbe7a626a1b5c7b5f32940353be78cf14cebfb9e7`
- Git blob: c6a4dbe1fab0213c54723e8ab8059a2268eecce6
- Reason: 30 passed, 0 failed
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-025 — watcher_a.log
- Source: `research/DREAMS_MASTER/test_results/cgir_original/watcher_a.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/CGIR/watcher_a.log](../09_HISTORICAL_PASSES/CGIR/watcher_a.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered original module; source hash in log where recorded
- Timestamp: not recorded
- Size: 927 bytes; SHA-256: `7175c47635eeb88a7a98f74c187c99af72bcf5a30e747f10389322e1d7100c30`
- Git blob: bff811a27ee59fa0eefe86c3d5af6ef3d8eac1c7
- Reason: 12 passed, 0 failed
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-026 — watcher_b.log
- Source: `research/DREAMS_MASTER/test_results/cgir_original/watcher_b.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/CGIR/watcher_b.log](../09_HISTORICAL_PASSES/CGIR/watcher_b.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered original module; source hash in log where recorded
- Timestamp: not recorded
- Size: 845 bytes; SHA-256: `9584d52e8a596ea11a604d276c546b789c53c0133687981d48ab13300ea20353`
- Git blob: 03565c56b4c17cf0ff699d7ec36d40642908745b
- Reason: 9 passed, 0 failed
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-027 — receipt.log
- Source: `research/DREAMS_MASTER/test_results/cgir_original/receipt.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/CGIR/receipt.log](../09_HISTORICAL_PASSES/CGIR/receipt.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered original module; source hash in log where recorded
- Timestamp: not recorded
- Size: 1831 bytes; SHA-256: `81065fcf56581c38006e517e7db4cb32682e204bceabe482a033c43d85b457ae`
- Git blob: 268d64cd3c066c5e9464f766be1c86e2fe6be754
- Reason: 25 passed, 0 failed
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-028 — campaign.tsv
- Source: `research/DREAMS_MASTER/remediation/c7_c8_applied/campaign.tsv`
- Destination: [PASSING_EVIDENCE/01_TEST_RESULTS/Regression/campaign.tsv](../01_TEST_RESULTS/Regression/campaign.tsv)
- Status: PASS_EXPECTED_CAMPAIGN_OUTCOMES; historical
- Version: cathedral-verified b2ac429f6b84a23d60b85ee0b91c00617cda0c59 PR #20
- Timestamp: not recorded
- Size: 1930 bytes; SHA-256: `31deeccf0ccd46761b0883e8e13ccfa0b719738f7fbd5ff7f824d287c4e7b4d8`
- Git blob: f69270973b4da30401c27269125fbd472c1bd563
- Reason: 14 final expected exit outcomes; M0 17/17; old false greens intentionally retained
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-029 — pytest_crosswalk.log
- Source: `research/DREAMS_MASTER/test_results/root_files/pytest_crosswalk.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/Crosswalk/pytest_crosswalk.log](../09_HISTORICAL_PASSES/Crosswalk/pytest_crosswalk.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Historical crosswalk; exact revision unknown
- Timestamp: not recorded
- Size: 179 bytes; SHA-256: `2719f21feb8c0086b4dfc27540575e7f0c3049b6862b952af817443c866a6715`
- Git blob: 6c94adb115ee569eebde3b0fed6abbe6e1062799
- Reason: 81 passed; historical separate version
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-030 — witness_package_dryrun4.log
- Source: `research/DREAMS_MASTER/test_results/mmr/witness_package_dryrun4.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/MMR/witness_package_dryrun4.log](../09_HISTORICAL_PASSES/MMR/witness_package_dryrun4.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered MMR phase 1/2; see ledger B/E/F
- Timestamp: not recorded
- Size: 646 bytes; SHA-256: `8bd52c2fc53510726257245f4c5b42d9a96fdd843ca8fca28851e0bd104c730d`
- Git blob: 3de2a033caedc0767dd2c2b9eebd9797fcd08dd7
- Reason: All expected outcomes observed; negative control builds and exits 1 as required
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-031 — chronicle_candidate_run.log
- Source: `research/DREAMS_MASTER/test_results/chronicle_candidate_run.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/Chronicle/chronicle_candidate_run.log](../09_HISTORICAL_PASSES/Chronicle/chronicle_candidate_run.log)
- Status: PASS_EXPECTED_CAMPAIGN_OUTCOMES; historical
- Version: cathedral-verified 483cc6a PR #19 candidate
- Timestamp: not recorded
- Size: 6796 bytes; SHA-256: `cb4ade7ce38f400a9867b995976e1349d97e2d538a6cff9ff4f9968b82a2a0c0`
- Git blob: c8542e714a8870ce5ace893687cfbab14a5bdf70
- Reason: 37/37 normal and optimized; documented limitations; candidate not canonical
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-032 — worm_ledger_selftest.log
- Source: `research/DREAMS_MASTER/test_results/root_files/worm_ledger_selftest.log`
- Destination: [PASSING_EVIDENCE/09_HISTORICAL_PASSES/WORM/worm_ledger_selftest.log](../09_HISTORICAL_PASSES/WORM/worm_ledger_selftest.log)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Recovered Labyrinth-OS WORM; exact revision unknown
- Timestamp: not recorded
- Size: 759 bytes; SHA-256: `cf2bee05e6fa0aa6de63ea0118ef87bce63c805b756d27d1515eefeda69d1eea`
- Git blob: 630ad6ecd9f7b235c1c51545bc6d429a4cb6f951
- Reason: 13 passed, 0 failed; not truncation resistance
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-033 — weaver_os_verify_all_report.json
- Source: `research/DREAMS_MASTER/test_results/weaver_os_verify_all_report.json`
- Destination: [PASSING_EVIDENCE/02_VALIDATION/weaver_os_verify_all_report.json](../02_VALIDATION/weaver_os_verify_all_report.json)
- Status: PASS_RECORDED_TEST_SCOPE; historical
- Version: Weaver_Os 08161b29285a2731558ac146a7ce99a200401ff4
- Timestamp: 2026-12-04T21:08:06.620224+00:00
- Size: 18227 bytes; SHA-256: `10123daaf591ff04e2f6d2a8a0f5f0a4548a28240cd1e39c8e65939e1229ee4f`
- Git blob: 50f4dd4643f2b1e50b3465cdae6221319ae7b510
- Reason: overall PASS, clean tree, 39 nested PASS status fields, 7 verifiers; historical exact commit
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-034 — VERIFICATION_RECEIPT.md
- Source: `research/DREAMS_MASTER/WEAVER_NEXUS_DREAMS_MASTER_R16-R2/VERIFICATION_RECEIPT.md`
- Destination: [PASSING_EVIDENCE/07_AUDIT_AND_COMPLIANCE/VERIFICATION_RECEIPT.md](../07_AUDIT_AND_COMPLIANCE/VERIFICATION_RECEIPT.md)
- Status: PASS_RECORDED_INTEGRITY_CHECKS_ONLY; historical
- Version: R16-R2 228388f
- Timestamp: not recorded
- Size: 1443 bytes; SHA-256: `d9acac8bffdac3be4acf35410a2c7be940f7c7f3446718050783014127402795`
- Git blob: 3b0be3e2e6421c914635b095bd3b3ee5aa5c7fc3
- Reason: Reported successful integrity checks only; no recovered code executed
- Duplicate aliases: none in source tree
- Action: copied_exact_git_blob

## PE-035 — weaver_os_228388f.json
- Source: `GitHub Actions query for ryansctt1994-sudo/Weaver_Os@228388f3dbbb01ab533824dd2dfb1e6036c686f2`
- Destination: [PASSING_EVIDENCE/03_BUILD_AND_CI/weaver_os_228388f.json](../03_BUILD_AND_CI/weaver_os_228388f.json)
- Status: PROVIDER_REPORTED_COMPLETED_SUCCESS; current_at_observation_for_pinned_commit
- Version: 228388f3dbbb01ab533824dd2dfb1e6036c686f2
- Timestamp: not recorded
- Size: 3103 bytes; SHA-256: `5c32365213554e79a5dbe8a2dd7bdd848665b794d67ae880e2b75bdd5fd73a34`
- Git blob: generated
- Reason: 9 provider run records explicitly completed with success; no job-level verification
- Duplicate aliases: none in source tree
- Action: generated_provider_metadata_snapshot

## PE-036 — cathedral_verified_b2ac429.json
- Source: `GitHub Actions query for ryansctt1994-sudo/cathedral-verified@b2ac429f6b84a23d60b85ee0b91c00617cda0c59`
- Destination: [PASSING_EVIDENCE/03_BUILD_AND_CI/cathedral_verified_b2ac429.json](../03_BUILD_AND_CI/cathedral_verified_b2ac429.json)
- Status: PROVIDER_REPORTED_COMPLETED_SUCCESS; current_at_observation_for_pinned_commit
- Version: b2ac429f6b84a23d60b85ee0b91c00617cda0c59
- Timestamp: not recorded
- Size: 735 bytes; SHA-256: `a7055f3c99c71839810dc6cb29503e56d5193485b9aea3bdcfa9a88657348148`
- Git blob: generated
- Reason: 1 provider run records explicitly completed with success; no job-level verification
- Duplicate aliases: none in source tree
- Action: generated_provider_metadata_snapshot
