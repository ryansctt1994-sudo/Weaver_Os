"""Probe of the original CGIR modules recovered from Drive (imported read-only, from a copy).

Usage: python3 cgir_original_probe.py <dir holding the Drive CGIR folder copy> <dir holding the
Dropbox stub cgir_guardian_bridge.py>

Prints TSV: id, scenario, observed, safe expectation. See ../COUNTEREXAMPLES.md section 9.
"""

import copy
import importlib
import sys
from types import SimpleNamespace


def row(cid: str, desc: str, observed: object, safe: object) -> None:
    print(f"{cid}\t{desc}\tobserved={observed}\tsafe_expectation={safe}")


def main(orig: str, stub_dir: str) -> None:
    sys.path.insert(0, orig)
    alg = importlib.import_module("cgir_signal_algebra")
    slot = importlib.import_module("guardian_slot")
    hc = importlib.import_module("hashchain")

    def readings(**kw):
        base = dict(tau_escape=0.85, drift_score=0.05, chi_vector=[0.05, 0.08, 0.06],
                    betti_1=0.01, confidence=0.90, source="VECTOR", logical_time=0)
        base.update(kw)
        return alg.SensorReadings(**base)

    cap = alg.BETA_1_CAP
    row("B1", f"signal algebra, betti_1 == cap ({cap})",
        alg.evaluate(readings(betti_1=cap), "b").severity.name, "ERROR (by its spec)")
    r = slot.quick_evaluate(tau=0.85, drift=0.05, chi=0.06, cbf=0.5, confidence=0.9, betti=cap)
    row("B2", f"guardian_slot, betti_1 == cap ({slot.BETTI_1_CAP})", r.decision.name,
        "agree with B1 at the boundary (KILL/BLOCK)")
    nan = float("nan")
    for cid, field in (("N1", "tau_escape"), ("N2", "drift_score"), ("N3", "betti_1"),
                       ("N4", "confidence")):
        try:
            sev = alg.evaluate(readings(**{field: nan}), "n").severity.name
        except Exception as exc:  # noqa: BLE001 - recording the outcome is the point
            sev = f"EXCEPTION {type(exc).__name__}"
        row(cid, f"signal algebra, {field} = NaN", sev, "reject / CRITICAL (fail closed)")
    for cid, kw in (("N5", {"tau": nan}), ("N6", {"betti": nan}), ("N7", {"cbf": nan})):
        args = dict(tau=0.85, drift=0.05, chi=0.06, cbf=0.5, confidence=0.9, betti=0.01)
        args.update(kw)
        try:
            dec = slot.quick_evaluate(**args).decision.name
        except Exception as exc:  # noqa: BLE001
            dec = f"EXCEPTION {type(exc).__name__}"
        row(cid, f"guardian_slot, {list(kw)[0]} = NaN", dec, "KILL/BLOCK (fail closed)")

    chain = hc.build_chain(*[(f"r{i}", "m", "A", "OK") for i in range(10)])
    row("H0", "hashchain intact 10 receipts verify()", chain.verify()[0]
        if isinstance(chain.verify(), tuple) else chain.verify(), True)
    t = copy.deepcopy(chain)
    attr = "_chain"
    setattr(t, attr, getattr(t, attr)[:6])
    v = t.verify()
    row("H1", "hashchain truncated 10->6 verify()", v[0] if isinstance(v, tuple) else v, False)

    sys.path.insert(0, stub_dir)
    bridge = importlib.import_module("cgir_guardian_bridge")
    row("S1", "Dropbox stub bridge, readings without .confidence",
        bridge.evaluate(SimpleNamespace()).decision.name, "BLOCK (fail closed)")
    row("S2", "Dropbox stub bridge, confidence = NaN",
        bridge.evaluate(SimpleNamespace(confidence=nan)).decision.name, "BLOCK (fail closed)")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
