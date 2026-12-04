"""Adversarial probe of cathedral-verified/chronicle/chronicle.py (imported read-only).

Usage: python3 -I chronicle_rollback_probe.py <dir containing chronicle.py>

Prints one TSV row per case: id, scenario, observed result, safe expectation.
See ../COUNTEREXAMPLES.md section 1 for interpretation.
"""

import copy
import importlib
import sys


def main(chronicle_dir: str) -> None:
    sys.path.insert(0, chronicle_dir)
    chron = importlib.import_module("chronicle")

    def build(n: int):
        c = chron.Chronicle()
        for i in range(n):
            c.append({"op": i}, timestamp=1000.0 + i)
        return c

    def case(cid: str, desc: str, observed: object, safe: object) -> None:
        print(f"{cid}\t{desc}\tobserved={observed}\tsafe_expectation={safe}")

    # C1: tail truncation vs verify() alone.
    c = build(10)
    t = copy.deepcopy(c)
    t.entries = t.entries[:6]
    case("C1", "verify() on chain truncated 10->6", t.verify()[0], False)

    # C2: truncation below an anchor taken at 10.
    a10 = chron.make_anchor(c)
    case("C2", "verify_against_anchor after truncation 10->6",
         chron.verify_against_anchor(t, a10)[0], False)

    # C3: rollback to the last anchor (post-anchor entries dropped).
    c = build(6)
    a6 = chron.make_anchor(c)
    for i in range(6, 10):
        c.append({"op": i}, timestamp=1000.0 + i)
    r = copy.deepcopy(c)
    r.entries = r.entries[:6]
    case("C3", "rollback to last anchor (entries after anchor silently dropped)",
         chron.verify_against_anchor(r, a6)[0], "False (needs post-anchor witness)")

    # C4: honest growth after an anchor (liveness).
    case("C4", "honest chain grown 6->10 vs anchor@6 (liveness)",
         chron.verify_against_anchor(c, a6)[0], "True (prefix-consistent)")

    # C5: two divergent histories of equal length, no anchor.
    f1 = build(5)
    f2 = build(4)
    f2.append({"op": "EVIL"}, timestamp=1004.0)
    case("C5", "two divergent 5-entry forks both verify() alone",
         f1.verify()[0] and f2.verify()[0], "detectable only with witness")

    # C6: duplicate-last-node Merkle ambiguity.
    c3 = build(3)
    d = copy.deepcopy(c3)
    d.entries.append(copy.deepcopy(d.entries[-1]))
    case("C6", "merkle_root ambiguous: 3 entries vs 3+duplicate-last",
         c3.merkle_root() == d.merkle_root(), False)
    case("C6b", "...but chain verify() rejects the duplicated chain", d.verify()[0], False)


if __name__ == "__main__":
    main(sys.argv[1])
