"""C7 evidence: original vs patched chronicle test harness, on the unmodified implementation
and on deliberately defective mutants, normally and under python -O.

Usage: python3 -I c7_evidence.py <cathedral-verified/chronicle dir> <this remediation dir>
Prints TSV. A mutant whose needle is absent is reported MUTATION-NOT-APPLIED (never counted).
"""

import os
import shutil
import subprocess
import sys
import tempfile

MUTANTS = [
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


def run(impl_src: str, test_src: str, needle, repl, optimize: bool) -> str:
    with tempfile.TemporaryDirectory() as tmp:
        text = open(impl_src).read()
        if needle is not None:
            if text.count(needle) != 1:
                return "MUTATION-NOT-APPLIED"
            text = text.replace(needle, repl)
        with open(os.path.join(tmp, "chronicle.py"), "w") as fh:
            fh.write(text)
        shutil.copy(test_src, os.path.join(tmp, "test_chronicle.py"))
        cmd = [sys.executable] + (["-O"] if optimize else []) + ["test_chronicle.py"]
        res = subprocess.run(cmd, cwd=tmp, capture_output=True, text=True, check=False)
        summary = [ln.strip() for ln in res.stdout.splitlines() if "FAILED:" in ln]
        return f"exit {res.returncode} [{summary[-1] if summary else 'no summary'}]"


def main(chron_dir: str, here: str) -> None:
    impl = os.path.join(chron_dir, "chronicle.py")
    orig = os.path.join(here, "test_chronicle.ORIGINAL.py.txt")
    patched = os.path.join(here, "test_chronicle.PATCHED.py.txt")
    print("id\tmutant\tflags\toriginal_harness\tpatched_harness\trequired")
    for mid, desc, needle, repl in MUTANTS:
        for opt in (False, True):
            want = "exit 0" if needle is None else "non-zero"
            print(f"{mid}\t{desc}\t{'-O' if opt else '-'}\t"
                  f"{run(impl, orig, needle, repl, opt)}\t"
                  f"{run(impl, patched, needle, repl, opt)}\t{want}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
