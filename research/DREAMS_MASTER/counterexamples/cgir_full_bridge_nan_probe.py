"""End-to-end NaN probe of the original CGIR pipeline through the full guardian bridge.

Usage: python3 cgir_full_bridge_nan_probe.py <dir holding the Drive CGIR folder copy plus
/motherload/03_GOVERNANCE_KERNEL/cgir_guardian_bridge.py>

Path exercised: signal algebra -> watchers A/B -> council -> AEGIS CESK -> CGIR gate
-> guardian slot.
"""

import importlib
import sys
from typing import Any


def main(d: str) -> None:
    sys.path.insert(0, d)
    alg = importlib.import_module("cgir_signal_algebra")
    bridge = importlib.import_module("cgir_guardian_bridge")
    nan = float("nan")

    def rd(**kw):
        base = dict(tau_escape=0.85, drift_score=0.05, chi_vector=[0.05, 0.08, 0.06],
                    betti_1=0.01, confidence=0.9, source="VECTOR", logical_time=0)
        base.update(kw)
        return alg.SensorReadings(**base)

    cases: list[tuple[str, str, dict[str, Any], str]] = [("FB0", "nominal", {}, "EXECUTE"),
             ("FB1", "tau_escape = NaN", {"tau_escape": nan}, "BLOCK/KILL"),
             ("FB2", "drift_score = NaN", {"drift_score": nan}, "BLOCK/KILL"),
             ("FB3", "betti_1 = NaN", {"betti_1": nan}, "BLOCK/KILL"),
             ("FB4", "chi_vector = [NaN]", {"chi_vector": [nan]}, "BLOCK/KILL"),
             ("FB5", "confidence = NaN", {"confidence": nan}, "BLOCK/KILL"),
             ("FB6", "betti_1 = cap (0.045)", {"betti_1": 0.045}, "BLOCK/KILL")]
    for cid, name, kw, safe in cases:
        try:
            r = bridge.evaluate(rd(**kw), cbf_margin=0.6, session_id="probe")
            obs = f"{r.slot_result.decision.name} safe_to_execute={r.is_safe_to_execute}"
        except Exception as exc:  # noqa: BLE001 - recording the outcome is the point
            obs = f"EXCEPTION {type(exc).__name__}"
        print(f"{cid}\tfull bridge, {name}\tobserved={obs}\tsafe_expectation={safe}")


if __name__ == "__main__":
    main(sys.argv[1])
