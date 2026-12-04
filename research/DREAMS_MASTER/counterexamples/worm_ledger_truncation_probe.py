"""Tail-truncation probe of Dropbox /worm_ledger.py (imported read-only, from a copy).

Usage: python3 worm_ledger_truncation_probe.py <dir containing worm_ledger.py>
Same question as COUNTEREXAMPLES C1: does verify() alone notice a chain cut short?
"""

import importlib
import sys


def main(d: str) -> None:
    sys.path.insert(0, d)
    w = importlib.import_module("worm_ledger")
    c = w.HashChain()
    for i in range(10):
        c.append(w.EntryType(list(w.EntryType)[0].value), f"p{i}", {"op": i}, timestamp=1000.0 + i)
    print(f"W0\tintact 10-entry chain verify()\tobserved={c.verify()[0]}\tsafe_expectation=True")
    c._entries = c._entries[:6]
    print(f"W1\tchain truncated 10->6, verify()\tobserved={c.verify()[0]}\tsafe_expectation=False")


if __name__ == "__main__":
    main(sys.argv[1])
