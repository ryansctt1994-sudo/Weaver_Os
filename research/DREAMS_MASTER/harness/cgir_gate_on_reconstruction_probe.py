"""Calls cgir_gate.evaluate() directly on graphs built with the cgir.py reconstruction.
Run from a directory holding cgir_gate.py, cgirpkg/{cgir,canonical}.py and the 3 derived shims."""
import cgir_gate as gate
from cgirpkg.cgir import CGIRGraph, Node, Severity, Signal, validate


def run(label, sev):
    g = CGIRGraph().add_node(Node(id="n0"))
    if sev is not None:
        g.raise_signal(Signal(signal_id="s0", category="TEST", severity=sev))
    v = validate(g)
    try:
        r = gate.evaluate(g)
        out = f"{r.decision.value}"
    except Exception as e:  # record, do not hide
        out = f"EXCEPTION {type(e).__name__}: {e}"
    print(f"{label}\tvalid={v.valid}\t{out}")


run("no signals", None)
for s in (Severity.INFO, Severity.WARNING, Severity.ERROR, Severity.CRITICAL):
    run(s.value, s)
