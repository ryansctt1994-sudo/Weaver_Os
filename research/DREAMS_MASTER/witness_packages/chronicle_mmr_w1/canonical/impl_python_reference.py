#!/usr/bin/env python3
"""Reference Python implementation of the CHRONICLE MMR CLI contract.

Reads leaf counts (one integer per line) on stdin; writes canonical CSV on stdout.
Thin wrapper over chronicle_mmr_reference.py — used to dogfood the conformance
harness against the known-good reference.
"""
import sys
from chronicle_mmr_reference import stream_roots, HASH_NAME


def main() -> int:
    counts = sorted({int(x) for x in sys.stdin.read().split() if x.strip()})
    if not counts:
        return 0
    roots = stream_roots(set(counts), max(counts))
    out = sys.stdout
    out.write("leaf_count,hash_alg,num_peaks,peak_positions,root_hex\n")
    for c in counts:
        r = roots[c]
        out.write(f"{c},{HASH_NAME},{len(r['peaks'])},"
                  f"{';'.join(map(str, r['peaks']))},{r['root']}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
