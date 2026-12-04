"""C8: is the index-check mutant (M3) equivalent? Usage: m3_probe.py <canonical> <mutant>."""

import importlib.util
import sys


def load(path: str, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)  # type: ignore[arg-type]
    sys.modules[name] = mod
    spec.loader.exec_module(mod)  # type: ignore[union-attr]
    return mod


for label, path in (("canonical", sys.argv[1]), ("M3 mutant", sys.argv[2])):
    ch = load(path, label.replace(" ", "_"))
    c = ch.Chronicle()
    for i in range(4):
        c.append({"op": i}, timestamp=1000.0 + i)
    e = c.entries[-1]
    e.index = 99
    e.hash = ch.compute_hash(e.index, e.timestamp, e.payload, e.prev_hash)
    print(f"{label}\tlast entry index 3->99, its hash recomputed\tverify()={c.verify()[0]}")
