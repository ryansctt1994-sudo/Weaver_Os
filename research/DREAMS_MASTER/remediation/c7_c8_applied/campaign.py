"""C7/C8 combined campaign over three revisions of cathedral-verified chronicle/test_chronicle.py.

Usage: python3 -I campaign.py <cathedral-verified checkout> <orig rev> <c7 rev> <c7c8 rev>

The implementation is always chronicle/chronicle.py at <orig rev> (never written). Each
mutant is applied in a temp dir. A needle that is not found exactly once is reported as
MUTATION-NOT-APPLIED and never counted. Z0 mutates the *harness* so that no check is counted.
"""

import os
import subprocess
import sys
import tempfile

IMPL_MUTANTS = [
    ("M0", "unmodified implementation", None, None),
    ("M1", "content-hash check disabled", "if recomputed != e.hash:",
     "if False and recomputed != e.hash:"),
    ("M2", "prev-link check disabled", "if e.prev_hash != prev:",
     "if False and e.prev_hash != prev:"),
    ("M3", "index check disabled", "if e.index != i:", "if False and e.index != i:"),
    ("M4", "anchor count check disabled", 'if len(chron.entries) != anchor["count"]:',
     'if False and len(chron.entries) != anchor["count"]:'),
    ("M5", "implementation crashes on import", "GENESIS_PREV = ",
     "raise RuntimeError('mutant')\nGENESIS_PREV = "),
]
HARNESS_MUTANT = ("Z0", "harness counts no checks (zero-check condition)",
                  "    if cond: P += 1; print(f\"  PASS: {name}\")\n"
                  "    else:    F += 1; print(f\"  FAIL: {name}\")",
                  "    print(f\"  (uncounted) {name}\")")


def show(repo: str, rev: str, path: str) -> str:
    return subprocess.run(["git", "-C", repo, "show", f"{rev}:{path}"], capture_output=True,
                          text=True, check=True).stdout


def mutate(text: str, needle, repl):
    if needle is None:
        return text
    if text.count(needle) != 1:
        return None
    return text.replace(needle, repl)


def run(impl: str, harness: str, optimize: bool) -> str:
    with tempfile.TemporaryDirectory() as tmp:
        for name, text in (("chronicle.py", impl), ("test_chronicle.py", harness)):
            with open(os.path.join(tmp, name), "w") as fh:
                fh.write(text)
        cmd = [sys.executable] + (["-O"] if optimize else []) + ["test_chronicle.py"]
        res = subprocess.run(cmd, cwd=tmp, capture_output=True, text=True, check=False)
        summary = [ln.strip() for ln in res.stdout.splitlines() if "FAILED:" in ln]
        return f"exit {res.returncode} [{summary[-1] if summary else 'no summary'}]"


def main(repo: str, orig: str, c7: str, c7c8: str) -> None:
    impl = show(repo, orig, "chronicle/chronicle.py")
    harnesses = [show(repo, r, "chronicle/test_chronicle.py") for r in (orig, c7, c7c8)]
    print("id\tcase\tflags\toriginal\tc7\tc7+c8\trequired_c7+c8")
    for mid, desc, needle, repl in IMPL_MUTANTS:
        mimpl = mutate(impl, needle, repl)
        for opt in (False, True):
            cells = ["MUTATION-NOT-APPLIED" if mimpl is None else run(mimpl, h, opt)
                     for h in harnesses]
            want = "exit 0" if mid == "M0" else "non-zero"
            print(f"{mid}\t{desc}\t{'-O' if opt else '-'}\t" + "\t".join(cells) + f"\t{want}")
    zid, zdesc, zn, zr = HARNESS_MUTANT
    for opt in (False, True):
        cells = []
        for h in harnesses:
            mh = mutate(h, zn, zr)
            cells.append("MUTATION-NOT-APPLIED" if mh is None else run(impl, mh, opt))
        print(f"{zid}\t{zdesc}\t{'-O' if opt else '-'}\t" + "\t".join(cells) + "\tnon-zero")


if __name__ == "__main__":
    main(*sys.argv[1:5])
