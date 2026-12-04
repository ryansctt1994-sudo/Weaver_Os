#!/usr/bin/env bash
# CHRONICLE MMR witness run. Needs: python3, pip install blake3, cargo (for step 4-5).
# Exit codes are taken with pipefail (an earlier draft read tail's exit code: false green).
# Exit 0 only if every expected outcome is observed (including the expected FAILURE in step 5).
set -u -o pipefail; cd "$(dirname "$0")"; fail=0
step() { echo; echo "== $1"; }
expect() { local want=$1 got=$2 name=$3; if [ "$want" = "$got" ]; then echo "OK   $name (exit $got)"; else echo "BAD  $name (exit $got, expected $want)"; fail=1; fi; }
step "1. integrity of canonical files"; (cd canonical && sha256sum -c --quiet MANIFEST.sha256); expect 0 $? manifest
sha256sum -c --quiet PACKAGE.sha256; expect 0 $? package-digests
step "2. reference selftest";  (cd canonical && python3 chronicle_mmr_reference.py selftest >/dev/null); expect 0 $? selftest
step "3. reference verify (8,197 roots + 16 inclusion proofs + tamper case)"
(cd canonical && python3 chronicle_mmr_reference.py verify | tail -1); expect 0 $? verify
step "4. Rust implementation (written from CONFORMANCE_SPEC.md) through the harness"
(cd rust_impl && cargo build --release -q) && (cd canonical && python3 chronicle_conformance.py run --impl ../rust_impl/target/release/chronicle_mmr_rs | tail -1); expect 0 $? rust-conformance
step "5. negative control: Rust impl without the 0x00 leaf domain MUST fail"
# The control must BUILD; otherwise a missing binary would also "fail" and give a false green.
NEG="${TMPDIR:-/tmp}/mmr_neg_$$"; PKG="$PWD"
rm -rf "$NEG" && cp -r rust_impl "$NEG" && rm -rf "$NEG/target" && (cd "$NEG" && patch -s -p1 < "$PKG/negative_control/drop_leaf_domain.patch" && cargo build --release -q) && [ -x "$NEG/target/release/chronicle_mmr_rs" ]; expect 0 $? negative-control-build
(cd canonical && python3 chronicle_conformance.py run --impl "$NEG/target/release/chronicle_mmr_rs" --max 4096 | tail -1); expect 1 $? negative-control
rm -rf "$NEG"
echo; [ $fail = 0 ] && echo "WITNESS RUN: ALL EXPECTED OUTCOMES OBSERVED" || echo "WITNESS RUN: MISMATCH (see BAD lines)"; exit $fail
