#!/usr/bin/env python3
"""
chronicle_mmr_reference.py  —  CHRONICLE v1.0.1 normative MMR reference engine.

This module is the EXECUTABLE specification for Chronicle MMR navigation and
roots. Where it disagrees with prose, this code wins (the prose's "locked"
formulas were replay-falsified; see NORMATIVE DECISIONS). Every structural
claim is checked against an independent simulation oracle in `selftest`.

CLI:
    python3 chronicle_mmr_reference.py selftest
    python3 chronicle_mmr_reference.py gen   [--max 8192] [--out-dir .]
    python3 chronicle_mmr_reference.py verify [--vectors F] [--fixtures F]

NORMATIVE DECISIONS (frozen for v1.0.1; each replaces a broken/ambiguous prose rule)
  1. Leaf position (0-indexed i):  j=i+1 ;  P = 2*j - 1 - popcount(j-1).
     (Replaces P = 2j - bit_length(j), which was wrong on >99.9% of leaves.)
  2. Height(P): subtract the largest full subtree (2^k - 1) until all-ones,
     then height = bit_length - 1. (Replaces "trailing_ones", which mis-scores
     e.g. P=2 -> -1.)
  3. Hash domains (5.3):  leaf = H(0x00 || payload) ;
     internal = H(0x01 || left || right) ;  bag step = H(0x03 || acc || peak).
  4. Bagging (PR-004): peaks left-to-right; root = p0, then
     root = H(0x03 || root || p_k) for each subsequent peak. A single peak
     (power-of-two leaf count) is the root unwrapped. Domain 0x02 ("peak") is
     RESERVED and intentionally unused in v1.0.1 bagging, to keep one
     unambiguous root definition.
  5. Canonical leaf payload for vectors: 8-byte big-endian leaf index.
  6. Hash: BLAKE3 if installed, else BLAKE2b-256 fallback. The algorithm name
     is recorded in every emitted artifact (algorithm-neutral, per 7.3).
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
from collections import defaultdict

try:
    from blake3 import blake3 as _blake3
    HASH_NAME = "BLAKE3"
    def _H(data: bytes) -> bytes: return _blake3(data).digest()
except ImportError:  # deterministic, clearly-labeled fallback
    import hashlib
    HASH_NAME = "BLAKE2b-256"
    def _H(data: bytes) -> bytes: return hashlib.blake2b(data, digest_size=32).digest()

DOM_LEAF, DOM_INTERNAL, DOM_PEAK, DOM_ROOT = 0x00, 0x01, 0x02, 0x03


def h_leaf(payload: bytes) -> bytes:     return _H(bytes([DOM_LEAF]) + payload)
def h_internal(l: bytes, r: bytes) -> bytes: return _H(bytes([DOM_INTERNAL]) + l + r)
def h_bag(acc: bytes, peak: bytes) -> bytes: return _H(bytes([DOM_ROOT]) + acc + peak)


# ───────────────────────── navigation (verified vs oracle) ──────────────────
def popcount(x: int) -> int: return bin(x).count("1")
def all_ones(n: int) -> bool: return n > 0 and (n & (n + 1)) == 0


def leaf_position(i: int) -> int:
    j = i + 1
    return 2 * j - 1 - popcount(j - 1)


def height(pos: int) -> int:
    p = pos
    while not all_ones(p):
        p -= (1 << (p.bit_length() - 1)) - 1
    return p.bit_length() - 1


def peaks_for(leaf_count: int) -> list[int]:
    """Peak positions, left to right, for a given leaf count."""
    res: list[int] = []
    if leaf_count <= 0:
        return res
    cum, bit = 0, 1 << (leaf_count.bit_length() - 1)
    while bit:
        if leaf_count & bit:
            cum += 2 * bit - 1
            res.append(cum)
        bit >>= 1
    return res


def family(pos: int) -> tuple[int, int]:
    """(parent, sibling) for a non-peak node, by structural closed form."""
    h, hp = height(pos), height(pos + 1)
    S = (1 << (h + 1)) - 1
    if hp > h:                       # right child: parent is next node
        return pos + 1, pos - S
    return pos + S + 1, pos + S       # left child: sibling/parent to the right


def canonical_payload(leaf_index: int) -> bytes:
    return leaf_index.to_bytes(8, "big")


# ───────────────────────── oracle (independent ground truth) ────────────────
class MMROracle:
    """Simulates post-order insertion with no closed forms. Used to verify
    the closed forms above, and to build inclusion proofs."""

    def __init__(self) -> None:
        self.pos = 0
        self._peaks: list[tuple[int, int]] = []
        self.leaf_positions: list[int] = []
        self.height: dict[int, int] = {}
        self.parent: dict[int, int] = {}

    def add_leaf(self) -> int:
        self.pos += 1
        self._peaks.append((0, self.pos))
        self.height[self.pos] = 0
        self.leaf_positions.append(self.pos)
        while len(self._peaks) >= 2 and self._peaks[-1][0] == self._peaks[-2][0]:
            h, right = self._peaks.pop()
            _, left = self._peaks.pop()
            self.pos += 1
            self.height[self.pos] = h + 1
            self.parent[left] = self.parent[right] = self.pos
            self._peaks.append((h + 1, self.pos))
        return self.leaf_positions[-1]

    def build(self, n: int) -> "MMROracle":
        for _ in range(n):
            self.add_leaf()
        return self

    def peaks(self) -> list[int]:
        return [p for _, p in self._peaks]


# ───────────────────────── full MMR (stores node hashes) ────────────────────
class MMR:
    """Append-only MMR that stores node hashes, for roots and inclusion proofs."""

    def __init__(self) -> None:
        self.nodes: dict[int, bytes] = {}
        self.pos = 0
        self._peaks: list[tuple[int, int]] = []   # (height, position)
        self.leaf_count = 0
        self.leaf_pos: list[int] = []

    def append(self, payload: bytes) -> int:
        self.pos += 1
        self.nodes[self.pos] = h_leaf(payload)
        self._peaks.append((0, self.pos))
        self.leaf_pos.append(self.pos)
        self.leaf_count += 1
        while len(self._peaks) >= 2 and self._peaks[-1][0] == self._peaks[-2][0]:
            h, right = self._peaks.pop()
            _, left = self._peaks.pop()
            self.pos += 1
            self.nodes[self.pos] = h_internal(self.nodes[left], self.nodes[right])
            self._peaks.append((h + 1, self.pos))
        return self.leaf_pos[-1]

    def peak_positions(self) -> list[int]:
        return [p for _, p in self._peaks]

    def bagged_root(self) -> bytes:
        ph = [self.nodes[p] for p in self.peak_positions()]
        if not ph:
            return _H(b"")
        root = ph[0]
        for p in ph[1:]:
            root = h_bag(root, p)
        return root

    def inclusion_proof(self, leaf_index: int) -> dict:
        """Sibling path from leaf to its peak + the peak set, for verification."""
        pos = self.leaf_pos[leaf_index]
        peakset = set(self.peak_positions())
        path = []
        while pos not in peakset:
            parent, sib = family(pos)
            path.append({"sibling": self.nodes[sib].hex(),
                         "sibling_is_right": sib > pos})
            pos = parent
        peaks = self.peak_positions()
        return {
            "leaf_index": leaf_index,
            "leaf_count": self.leaf_count,
            "payload": canonical_payload(leaf_index).hex(),
            "path": path,
            "peak_index": peaks.index(pos),
            "peak_hashes": [self.nodes[p].hex() for p in peaks],
            "root": self.bagged_root().hex(),
        }


def verify_inclusion(proof: dict, payload: bytes | None = None) -> bool:
    """Recompute the root from payload + path + peaks; compare to proof['root']."""
    pl = payload if payload is not None else bytes.fromhex(proof["payload"])
    cur = h_leaf(pl)
    for step in proof["path"]:
        sib = bytes.fromhex(step["sibling"])
        cur = h_internal(cur, sib) if step["sibling_is_right"] else h_internal(sib, cur)
    peaks = [bytes.fromhex(x) for x in proof["peak_hashes"]]
    if cur != peaks[proof["peak_index"]]:        # climbed hash must equal its peak
        return False
    root = peaks[0]
    for p in peaks[1:]:
        root = h_bag(root, p)
    return root.hex() == proof["root"]


# ───────────────────────── streaming roots (O(n) at scale) ──────────────────
def stream_roots(record_counts: set[int], max_count: int) -> dict[int, dict]:
    """Walk leaves 1..max_count keeping only the peak stack; snapshot roots at
    requested counts. O(max_count) hashing, O(log) memory."""
    out: dict[int, dict] = {}
    stack: list[tuple[int, bytes]] = []     # (height, hash)
    pos = 0
    for i in range(max_count):
        pos += 1
        stack.append((0, h_leaf(canonical_payload(i))))
        while len(stack) >= 2 and stack[-1][0] == stack[-2][0]:
            h, rh = stack.pop()
            _, lh = stack.pop()
            stack.append((h + 1, h_internal(lh, rh)))
        c = i + 1
        if c in record_counts:
            ph = [hh for _, hh in stack]
            root = ph[0]
            for p in ph[1:]:
                root = h_bag(root, p)
            out[c] = {"root": root.hex(), "peaks": peaks_for(c)}
    return out


# ───────────────────────── self-test ────────────────────────────────────────
def selftest(n: int = 50_000) -> int:
    o = MMROracle().build(n)
    ok = True

    def check(label, cond):
        nonlocal ok
        print(f"[{'PASS' if cond else 'FAIL'}] {label}")
        ok = ok and cond

    check("leaf_position exact vs oracle", all(leaf_position(i) == o.leaf_positions[i] for i in range(n)))
    check("height exact vs oracle", all(height(p) == o.height[p] for p in o.height))
    check("peaks exact vs oracle (1..2000)",
          all(peaks_for(lc) == MMROracle().build(lc).peaks() for lc in range(1, 2000)))

    kids = defaultdict(list)
    for c, p in o.parent.items():
        kids[p].append(c)
    sib_truth = {}
    for cs in kids.values():
        if len(cs) == 2:
            a, b = sorted(cs)
            sib_truth[a], sib_truth[b] = b, a
    par_ok = sib_ok = True
    for pos in range(1, o.pos):
        if pos in o.parent:
            par, sib = family(pos)
            par_ok = par_ok and par == o.parent[pos]
            sib_ok = sib_ok and sib == sib_truth.get(pos)
    check("parent closed form vs oracle", par_ok)
    check("sibling closed form vs oracle", sib_ok)

    # regression guard: the spec's broken position formula must stay broken
    spec_wrong = sum(1 for i in range(n) if (2 * (i + 1) - (i + 1).bit_length()) != o.leaf_positions[i])
    check("spec formula confirmed wrong (regression guard)", spec_wrong > 0)

    # two independent root computations agree (full MMR vs streaming) for 1..400
    m = MMR()
    stream = stream_roots(set(range(1, 401)), 400)
    roots_agree = True
    for c in range(1, 401):
        m.append(canonical_payload(c - 1))
        roots_agree = roots_agree and m.bagged_root().hex() == stream[c]["root"]
    check("full-MMR root == streaming root (1..400)", roots_agree)

    # inclusion proofs verify for every leaf of an 11-leaf tree; tamper fails
    m2 = MMR()
    for i in range(11):
        m2.append(canonical_payload(i))
    incl_ok = all(verify_inclusion(m2.inclusion_proof(i)) for i in range(11))
    tamper_fails = not verify_inclusion(m2.inclusion_proof(3), payload=b"WRONG")
    check("inclusion proofs verify (11-leaf tree)", incl_ok)
    check("tampered payload fails verification", tamper_fails)

    print()
    print(f"hash algorithm: {HASH_NAME}")
    print("SELFTEST COMPLETE" if ok else "SELFTEST FAILED")
    return 0 if ok else 1


# ───────────────────────── golden vectors + genesis manifest ────────────────
def generate(max_dense: int, out_dir: str) -> int:
    checkpoints = sorted({1, 2, 3, 4, 5, 7, 8, 100, 1000,
                          1 << 13, 1 << 16, 1 << 18, 1 << 20,
                          700_000, 1_000_000})
    record = set(range(1, max_dense + 1)) | {c for c in checkpoints if c <= (1 << 20)}
    max_count = max(record)
    print(f"computing roots for {len(record):,} leaf counts up to {max_count:,} ({HASH_NAME})…")
    roots = stream_roots(record, max_count)

    vec_path = os.path.join(out_dir, "chronicle_golden_vectors.csv")
    with open(vec_path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["leaf_count", "hash_alg", "num_peaks", "peak_positions", "root_hex"])
        for c in sorted(roots):
            r = roots[c]
            w.writerow([c, HASH_NAME, len(r["peaks"]),
                        ";".join(map(str, r["peaks"])), r["root"]])

    # inclusion fixtures (full proofs) for a small, fully-reviewable tree + a mid tree
    fixtures = {"hash_alg": HASH_NAME, "canonical_payload": "8-byte big-endian leaf index",
                "proofs": [], "tamper_case": None}
    for L, samples in [(11, range(11)), (1000, [0, 1, 499, 998, 999])]:
        m = MMR()
        for i in range(L):
            m.append(canonical_payload(i))
        for s in samples:
            fixtures["proofs"].append(m.inclusion_proof(s))
    # an explicit negative fixture
    m = MMR()
    for i in range(11):
        m.append(canonical_payload(i))
    bad = m.inclusion_proof(3)
    fixtures["tamper_case"] = {"proof": bad, "tampered_payload": b"WRONG".hex(),
                               "expected_verify": False}
    fix_path = os.path.join(out_dir, "chronicle_inclusion_fixtures.json")
    with open(fix_path, "w") as f:
        json.dump(fixtures, f, indent=2)

    # genesis manifest: digests of the emitted corpus (the "birth certificate", 7.3)
    def digest(path):
        return {"alg": HASH_NAME, "digest": _H(open(path, "rb").read()).hex()}
    manifest = {
        "manifest_version": 1,
        "protocol_version": "chronicle/1.0.1",
        "hash_alg": HASH_NAME,
        "artifact_hashes": {
            "golden_vectors": digest(vec_path),
            "inclusion_fixtures": digest(fix_path),
            "reference_engine": digest(__file__),
        },
        "previous_manifest": None,
    }
    man_path = os.path.join(out_dir, "chronicle_genesis_manifest.json")
    with open(man_path, "w") as f:
        json.dump(manifest, f, indent=2)

    print(f"wrote {vec_path} ({len(roots):,} rows)")
    print(f"wrote {fix_path} ({len(fixtures['proofs'])} proofs + 1 tamper case)")
    print(f"wrote {man_path}")
    return 0


# ───────────────────────── chronicle-verify ─────────────────────────────────
def verify_cli(vectors: str, fixtures: str | None) -> int:
    ok = True

    def check(label, cond):
        nonlocal ok
        print(f"[{'PASS' if cond else 'FAIL'}] {label}")
        ok = ok and cond

    # 1. recompute every golden root independently and compare
    with open(vectors) as f:
        rows = list(csv.DictReader(f))
    alg = rows[0]["hash_alg"] if rows else HASH_NAME
    check(f"vector hash_alg matches engine ({HASH_NAME})", alg == HASH_NAME)
    want = {int(r["leaf_count"]): r for r in rows}
    counts = set(want)
    recomputed = stream_roots(counts, max(counts))
    mism = [c for c in counts
            if recomputed[c]["root"] != want[c]["root_hex"]
            or ";".join(map(str, recomputed[c]["peaks"])) != want[c]["peak_positions"]]
    check(f"all {len(counts):,} golden roots + peak positions reproduce", not mism)
    if mism:
        print("   first mismatches:", mism[:5])

    # 2. inclusion fixtures verify; tamper case fails
    if fixtures and os.path.exists(fixtures):
        fx = json.load(open(fixtures))
        check("fixture hash_alg matches", fx["hash_alg"] == HASH_NAME)
        check(f"all {len(fx['proofs'])} inclusion proofs verify",
              all(verify_inclusion(p) for p in fx["proofs"]))
        tc = fx["tamper_case"]
        got = verify_inclusion(tc["proof"], payload=bytes.fromhex(tc["tampered_payload"]))
        check("tamper case fails as expected", got == tc["expected_verify"])

    print()
    print("CHRONICLE-VERIFY: PASS — PR-002 (navigation) & PR-004 (bagging) reproduced"
          if ok else "CHRONICLE-VERIFY: FAIL")
    return 0 if ok else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="CHRONICLE MMR reference (v1.0.1)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("selftest")
    g = sub.add_parser("gen"); g.add_argument("--max", type=int, default=8192); g.add_argument("--out-dir", default=".")
    v = sub.add_parser("verify")
    v.add_argument("--vectors", default="chronicle_golden_vectors.csv")
    v.add_argument("--fixtures", default="chronicle_inclusion_fixtures.json")
    a = ap.parse_args(argv)
    if a.cmd == "selftest": return selftest()
    if a.cmd == "gen":      return generate(a.max, a.out_dir)
    if a.cmd == "verify":   return verify_cli(a.vectors, a.fixtures)
    return 2


if __name__ == "__main__":
    sys.exit(main())
