//! Independent CHRONICLE MMR implementation, written from CONFORMANCE_SPEC.md v1.0.1 only
//! (the reference Python/Node code was not read). Reads leaf counts on stdin, writes
//! `leaf_count,hash_alg,num_peaks,peak_positions,root_hex` rows on stdout.
//!
//! Construction is *operational*: leaves are appended one by one and equal-height subtrees
//! merged (post-order). Peak positions are taken from the actual node counter and then
//! asserted equal to the spec's closed-form `peaks()` — a cross-check of §3 against §2/§4.
use std::io::{self, BufRead, Write};

fn h(parts: &[&[u8]]) -> [u8; 32] {
    let mut hs = blake3::Hasher::new();
    for p in parts { hs.update(p); }
    *hs.finalize().as_bytes()
}
fn hex(b: &[u8; 32]) -> String { b.iter().map(|x| format!("{:02x}", x)).collect() }

/// §3 closed form: running totals of (2*2^b - 1) over set bits, high to low.
fn spec_peaks(n: u64) -> Vec<u64> {
    let mut out = vec![]; let mut acc = 0u64;
    for b in (0..64).rev() { if n >> b & 1 == 1 { acc += 2 * (1u64 << b) - 1; out.push(acc); } }
    out
}
/// §3 closed form leaf position, used only as a self-check.
fn spec_leaf_pos(i: u64) -> u64 { let j = i + 1; 2 * j - 1 - (j - 1).count_ones() as u64 }

struct Node { hash: [u8; 32], height: u32, pos: u64 }

fn main() {
    let stdin = io::stdin();
    let mut counts: Vec<u64> = stdin.lock().lines()
        .filter_map(|l| l.ok()).map(|l| l.trim().to_string())
        .filter(|l| !l.is_empty() && l.chars().all(|c| c.is_ascii_digit()))
        .map(|l| l.parse().unwrap()).collect();
    counts.sort_unstable(); counts.dedup();
    let out = io::stdout(); let mut w = io::BufWriter::new(out.lock());
    writeln!(w, "leaf_count,hash_alg,num_peaks,peak_positions,root_hex").unwrap();
    let mut stack: Vec<Node> = Vec::new();
    let mut size: u64 = 0; // total MMR nodes so far == position of last created node (1-indexed)
    let mut leaves: u64 = 0; let mut ci = 0;
    while ci < counts.len() && counts[ci] == 0 { ci += 1; } // empty MMR has no root; skip
    while ci < counts.len() {
        let i = leaves;
        size += 1;
        assert_eq!(size, spec_leaf_pos(i), "leaf_position formula disagrees at leaf {}", i);
        stack.push(Node { hash: h(&[&[0x00], &i.to_be_bytes()]), height: 0, pos: size });
        leaves += 1;
        while stack.len() >= 2 && stack[stack.len() - 1].height == stack[stack.len() - 2].height {
            let r = stack.pop().unwrap(); let l = stack.pop().unwrap();
            size += 1;
            stack.push(Node { hash: h(&[&[0x01], &l.hash, &r.hash]), height: l.height + 1, pos: size });
        }
        while ci < counts.len() && counts[ci] == leaves {
            let positions: Vec<u64> = stack.iter().map(|n| n.pos).collect();
            assert_eq!(positions, spec_peaks(leaves), "peaks formula disagrees at n={}", leaves);
            let mut root = stack[0].hash;
            for p in &stack[1..] { root = h(&[&[0x03], &root, &p.hash]); }
            let ps: Vec<String> = positions.iter().map(|p| p.to_string()).collect();
            writeln!(w, "{},BLAKE3,{},{},{}", leaves, stack.len(), ps.join(";"), hex(&root)).unwrap();
            ci += 1;
        }
    }
    w.flush().unwrap();
}
