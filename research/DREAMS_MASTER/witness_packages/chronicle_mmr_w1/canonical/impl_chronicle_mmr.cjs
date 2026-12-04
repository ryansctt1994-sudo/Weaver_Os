#!/usr/bin/env node
/*
 * impl_chronicle_mmr.cjs — a SECOND-LANGUAGE implementation of the CHRONICLE MMR
 * CLI contract, written in Node.js from CONFORMANCE_SPEC.md (not transliterated
 * from the Python). Purpose: prove the spec is portable and unambiguous — a
 * different language + runtime reaches byte-identical BLAKE3 roots.
 *
 * NOT independent evidence: same author as the reference. A third party must
 * write this for cross-language conformance to count as E4.
 *
 * Contract: read leaf counts (one per line) on stdin; write canonical CSV on
 * stdout. Requires:  npm install @noble/hashes
 */
"use strict";
const { blake3 } = require("@noble/hashes/blake3.js");

const DOM_LEAF = 0x00, DOM_INTERNAL = 0x01, DOM_ROOT = 0x03;
const H = (bytes) => blake3(bytes);

function concat(...arrs) {
  let n = 0;
  for (const a of arrs) n += a.length;
  const out = new Uint8Array(n);
  let o = 0;
  for (const a of arrs) { out.set(a, o); o += a.length; }
  return out;
}
const hLeaf = (payload) => H(concat(Uint8Array.of(DOM_LEAF), payload));
const hInternal = (l, r) => H(concat(Uint8Array.of(DOM_INTERNAL), l, r));
const hBag = (acc, peak) => H(concat(Uint8Array.of(DOM_ROOT), acc, peak));

// canonical leaf payload: 8-byte big-endian leaf index
function payload(i) {
  const b = new Uint8Array(8);
  let v = BigInt(i);
  for (let k = 7; k >= 0; k--) { b[k] = Number(v & 0xffn); v >>= 8n; }
  return b;
}

function popcount(x) { let c = 0; while (x) { x &= x - 1; c++; } return c; }

// peak positions (1-indexed), left-to-right, from the spec's set-bit accumulation
function peaksFor(leafCount) {
  const res = [];
  if (leafCount <= 0) return res;
  let cum = 0;
  let bit = 1 << (31 - Math.clz32(leafCount));
  while (bit) {
    if (leafCount & bit) { cum += 2 * bit - 1; res.push(cum); }
    bit >>= 1;
  }
  return res;
}

const toHex = (u8) => Buffer.from(u8).toString("hex");

function main() {
  const data = require("fs").readFileSync(0, "utf8");
  const counts = [...new Set(data.split(/\s+/).filter(Boolean).map(Number))]
    .sort((a, b) => a - b);
  if (counts.length === 0) return 0;
  const want = new Set(counts);
  const maxCount = counts[counts.length - 1];

  const out = ["leaf_count,hash_alg,num_peaks,peak_positions,root_hex"];
  // streaming MMR: peak stack of {h, hash}
  const stack = [];
  for (let i = 0; i < maxCount; i++) {
    stack.push({ h: 0, hash: hLeaf(payload(i)) });
    while (stack.length >= 2 && stack[stack.length - 1].h === stack[stack.length - 2].h) {
      const r = stack.pop(), l = stack.pop();
      stack.push({ h: l.h + 1, hash: hInternal(l.hash, r.hash) });
    }
    const c = i + 1;
    if (want.has(c)) {
      let root = stack[0].hash;
      for (let m = 1; m < stack.length; m++) root = hBag(root, stack[m].hash);
      const peaks = peaksFor(c);
      out.push(`${c},BLAKE3,${peaks.length},${peaks.join(";")},${toHex(root)}`);
    }
  }
  process.stdout.write(out.join("\n") + "\n");
  return 0;
}

// NB: do NOT call process.exit() here — exiting before stdout drains to a pipe
// truncates large output (Node footgun). Set exitCode and let the loop flush.
process.exitCode = main();
