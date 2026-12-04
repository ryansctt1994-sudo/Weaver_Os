"""Compare fresh R16-R3 Dragon-64 outputs with the recovered 2026-09-10 receipt values.

Usage: python3 compare_to_receipts.py <R16-R2 recovered/dragon64 dir> <R16-R3 dragon64 dir>
Exit 0 only if every compared value matches and at least one comparison ran.
"""

import json
import re
import sys
from pathlib import Path


def grab(pattern: str, text: str, flags: int = 0) -> str:
    m = re.search(pattern, text, flags)
    if m is None:
        raise ValueError(f"pattern not found in output: {pattern}")
    return m[1]


def main(rec_dir: str, run_dir: str) -> int:
    rec, run = Path(rec_dir), Path(run_dir)
    rows: list[tuple[str, object, object]] = []

    perm = json.loads((rec / "dragon64_exact_permutation_commutant_v0_1.receipt.json").read_text())[
        "result"
    ]
    out = (run / "dragon64_exact_permutation_commutant_v0_1.out").read_text()
    rows.append(
        (
            "perm |<S,T>|",
            perm["group_generated_order"],
            int(grab(r"\|<S,T>\| = (\d+)", out)),
        )
    )
    rows.append(
        (
            "perm |SL2(Z8)|",
            perm["SL2_Z8_order_by_direct_enumeration"],
            int(grab(r"\|SL\(2,Z/8Z\)\| = (\d+)", out)),
        )
    )
    rows.append(
        (
            "perm generated==SL2",
            perm["generated_group_equals_SL2_Z8"],
            "True" in out.split("generated equals SL2:")[1].splitlines()[0],
        )
    )
    fd = {int(k): v for k, v in perm["fixed_point_distribution"].items()}
    got = eval(out.split("fixed-point distribution:")[1].splitlines()[0])  # noqa: S307 - literal dict from our own run
    rows.append(("perm fixed-point distribution", fd, got))
    rows.append(
        (
            "perm Burnside orbitals",
            perm["burnside_orbits_on_XxX"],
            int(grab(r"Burnside orbitals = (\d+)", out)),
        )
    )

    wed = json.loads((rec / "dragon64_exact_wedderburn_v0_1.receipt.json").read_text())["result"]
    out = (run / "dragon64_exact_wedderburn_v0_1.out").read_text()
    m = re.search(r"\|G\| (\d+) dim A' (\d+) dim Z\(A'\) (\d+)", out)
    if m is None:
        raise ValueError("Wedderburn summary line not found")
    rows.append(("wedd dim A'", wed["dimension_check"], int(m[2])))
    rows.append(("wedd dim Z(A')", wed["center_dimension_exact"], int(m[3])))
    fac = [(f["factor"], f["exponent"]) for f in wed["charpoly_factorization"]]
    got_fac = re.findall(
        r"\(([^(),]+(?:\*\*2)?[^(),]*), (\d+)\)", out.split("factorization")[1].splitlines()[0]
    )
    rows.append(("wedd charpoly factorization", fac, [(a.strip(), int(b)) for a, b in got_fac]))
    rows.append(
        (
            "wedd dimension",
            wed["dimension_check"],
            int(grab(r"^dimension (\d+)", out, re.M)),
        )
    )

    ver = json.loads((rec / "dragon64_verification_v0_2.json").read_text())
    out = (run / "dragon64_verify_v0_2.out").read_text()
    pairs = {
        "S_unitarity_fro": r"\|\|S†S-I\|\|F = (\S+)",
        "T_unitarity_fro": r"\|\|T†T-I\|\|F = (\S+)",
        "S2_equals_C_fro": r"\|\|S²-C\|\|F = (\S+)",
        "ST_cubed_equals_C_fro": r"\|\|\(ST\)\^3-C\|\|F = (\S+)",
        "S4_equals_I_fro": r"\|\|S\^4-I\|\|F = (\S+)",
        "U0_modular_drift": r"delta_mod\(U0\) = (\S+)",
        "U1_modular_drift": r"delta_mod\(U1\) = (\S+)",
    }
    for k, pat in pairs.items():
        rows.append((f"v0.2 {k}", ver["checks"][k], float(grab(pat, out))))
    rows.append(("v0.2 Z(T^3)", ver["Z_T3"], float(grab(r"Z\(T\^3\) = (\S+)", out))))

    bad = 0
    for name, want, got in rows:
        ok = want == got
        bad += not ok
        print(f"{'MATCH' if ok else 'DIFF '}\t{name}\treceipt={want}\tfresh={got}")
    print(f"compared={len(rows)} mismatches={bad}")
    return 0 if rows and bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
