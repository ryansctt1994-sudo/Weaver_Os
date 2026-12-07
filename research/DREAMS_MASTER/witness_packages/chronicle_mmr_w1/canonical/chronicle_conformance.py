#!/usr/bin/env python3
"""
chronicle_conformance.py — CHRONICLE MMR Phase-3 conformance harness.

Admission test for any independent MMR implementation. Two modes:

    # drive an implementation end-to-end (feeds counts on stdin, diffs its CSV):
    python3 chronicle_conformance.py run --impl "node impl_chronicle_mmr.cjs"

    # verify a CSV a third party already produced and sent you:
    python3 chronicle_conformance.py check --csv their_output.csv

A run/check passes only if every tested leaf count matches the canonical vectors
on hash algorithm, peak positions, and root hash. Any single mismatch → exit 1.
This is a real diff against the canonical corpus, not a hard-coded pass: corrupt
one root and it goes red.
"""
from __future__ import annotations

import argparse
import csv
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CANONICAL = os.path.join(HERE, "chronicle_golden_vectors.csv")


def load_csv(path: str) -> dict[int, dict]:
    rows: dict[int, dict] = {}
    with open(path, newline="") as f:
        for parts in csv.reader(f):
            if not parts or not parts[0].strip().lstrip("-").isdigit():
                continue  # skip header / blank
            lc = int(parts[0])
            rows[lc] = {"hash_alg": parts[1].strip(),
                        "peaks": parts[3].strip(),
                        "root": parts[4].strip().lower()}
    return rows


def parse_csv_text(text: str) -> dict[int, dict]:
    rows: dict[int, dict] = {}
    for parts in csv.reader(text.splitlines()):
        if not parts or not parts[0].strip().lstrip("-").isdigit():
            continue
        lc = int(parts[0])
        rows[lc] = {"hash_alg": parts[1].strip(),
                    "peaks": parts[3].strip(),
                    "root": parts[4].strip().lower()}
    return rows


def diff(submitted: dict[int, dict], canonical: dict[int, dict]) -> int:
    checked = sorted(set(submitted) & set(canonical))
    if not checked:
        print("[FAIL] submission shares no leaf counts with the canonical corpus")
        return 1
    alg_bad, peak_bad, root_bad = [], [], []
    for lc in checked:
        s, c = submitted[lc], canonical[lc]
        if s["hash_alg"] != c["hash_alg"]:
            alg_bad.append((lc, s["hash_alg"], c["hash_alg"]))
        if s["peaks"] != c["peaks"]:
            peak_bad.append(lc)
        if s["root"] != c["root"]:
            root_bad.append(lc)

    ok = True

    def line(label, bad, sample=None):
        nonlocal ok
        print(f"[{'PASS' if not bad else 'FAIL'}] {label}")
        if bad:
            ok = False
            print(f"       {len(bad)} mismatch(es); first: {(sample or bad)[:5]}")

    line(f"hash algorithm matches canonical ({len(checked)} counts)", alg_bad)
    line("peak positions reproduce", peak_bad)
    line("root hashes reproduce", root_bad)

    covered = len(checked)
    missing = len(set(canonical) - set(submitted))
    print(f"\ncovered {covered:,} of {len(canonical):,} canonical leaf counts"
          + (f"  ({missing:,} canonical counts not present in submission)" if missing else ""))
    return 0 if ok else 1


def cmd_check(args) -> int:
    canonical = load_csv(args.canonical)
    submitted = load_csv(args.csv)
    print(f"checking {args.csv} against canonical {os.path.basename(args.canonical)}\n")
    rc = diff(submitted, canonical)
    print("\nCONFORMANCE: PASS" if rc == 0 else "\nCONFORMANCE: FAIL")
    return rc


def cmd_run(args) -> int:
    canonical = load_csv(args.canonical)
    counts = sorted(canonical)
    if args.max is not None:
        counts = [c for c in counts if c <= args.max]
    counts_in = "\n".join(map(str, counts)) + "\n"
    print(f"invoking: {args.impl}")
    print(f"feeding {len(counts):,} leaf counts on stdin"
          + (f" (capped at --max {args.max:,})" if args.max else "") + "\n")
    try:
        proc = subprocess.run(args.impl, shell=True, input=counts_in,
                              capture_output=True, text=True, timeout=args.timeout)
    except subprocess.TimeoutExpired:
        print(f"[FAIL] implementation timed out after {args.timeout}s")
        print("\nCONFORMANCE: FAIL")
        return 1
    if proc.returncode != 0:
        print(f"[FAIL] implementation exited {proc.returncode}")
        if proc.stderr.strip():
            print("       stderr:", proc.stderr.strip().splitlines()[-1])
        print("\nCONFORMANCE: FAIL")
        return 1
    submitted = parse_csv_text(proc.stdout)
    # restrict canonical to the counts we actually fed
    canon_subset = {c: canonical[c] for c in counts}
    rc = diff(submitted, canon_subset)
    print("\nCONFORMANCE: PASS" if rc == 0 else "\nCONFORMANCE: FAIL")
    return rc


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="CHRONICLE MMR conformance harness")
    ap.add_argument("--canonical", default=DEFAULT_CANONICAL,
                    help="canonical golden-vector CSV (default: bundled)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check"); c.add_argument("--csv", required=True)
    r = sub.add_parser("run")
    r.add_argument("--impl", required=True, help="shell command for the implementation")
    r.add_argument("--max", type=int, default=None, help="only test leaf counts ≤ MAX")
    r.add_argument("--timeout", type=int, default=600)
    a = ap.parse_args(argv)
    if a.cmd == "check":
        return cmd_check(a)
    if a.cmd == "run":
        return cmd_run(a)
    return 2


if __name__ == "__main__":
    sys.exit(main())
