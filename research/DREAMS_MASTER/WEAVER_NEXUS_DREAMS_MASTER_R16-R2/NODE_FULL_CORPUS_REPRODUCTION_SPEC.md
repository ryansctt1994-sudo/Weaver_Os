# Chronicle MMR — full-corpus Node reproduction specification (PREPARED, NOT EXECUTED)

## Finding

`test_results/mmr/conf_node.log` records:

```
invoking: node $SCRATCH/work/nodeimpl/impl_chronicle_mmr.cjs
feeding 8,193 leaf counts on stdin (capped at --max 131,072)
covered 8,193 of 8,193 canonical leaf counts
CONFORMANCE: PASS
```

The canonical golden set `chronicle_golden_vectors.csv` has 8,197 rows. In `chronicle_conformance.py`, `cmd_run` filters out every count above `--max` before it feeds the implementation, and it reports coverage against that filtered subset.

**The four counts never fed are 262144, 700000, 1000000 and 1048576.** The log therefore shows nothing about Node on those counts, either way.

There is also a weakness in the harness: the line "covered N of N" uses its own filtered denominator. A future run should print the filtered count against the full count (for example "8,193 of 8,197").

## Pinned inputs (as committed on `ccr-b6e6f462-qgsw9r`, first added in `fd54b2c`)

| File (in `witness_packages/chronicle_mmr_w1/canonical/`) | sha256 |
|---|---|
| `impl_chronicle_mmr.cjs` | `9e3ffeabf3d3700a97a5b22dd718126dc2299bbdf12ddb80e5104f6e978279a6` |
| `chronicle_conformance.py` | `b49a535247c426507ee2000a44c4263bb39264975ad98c6b68317eca13f883cf` |
| `chronicle_golden_vectors.csv` | `131936da97ed039d96138727f18e062d27ff91037a1d286a6f323255b6131608` |
| `chronicle_mmr_reference.py` | `f7e400d164d72ab3ca834eba67237cd7b57958b1073f1c5ed6395cbfbce4ebb2` |

Environment available here: Node v22.23.5. Python 3 needs `blake3`.

Open point: the R1 log ran `$SCRATCH/work/nodeimpl/impl_chronicle_mmr.cjs`, a scratch copy. Its byte identity with the committed file was not recorded. Step 1 below records it for the new run. The historical run stays scope-limited either way.

## Procedure

1. `cd witness_packages/chronicle_mmr_w1/canonical && sha256sum -c MANIFEST.sha256`, and record `sha256sum impl_chronicle_mmr.cjs`.
2. Run without any cap: `python3 chronicle_conformance.py run --impl "node impl_chronicle_mmr.cjs" --timeout 3600; echo "rc=$?"`. Use `set -o pipefail` and never take the exit code from `tail`.
3. Run the four counts alone, so a failure is easy to attribute. Use a filtered CSV of the 4 rows, with an identical header: `python3 chronicle_conformance.py --canonical four.csv run --impl "node impl_chronicle_mmr.cjs" --timeout 3600`. `--canonical` is a top-level option and goes before `run`. `--timeout` defaults to 600 s.
4. Negative control (it must FAIL): run the same command against a copy of the golden CSV in which the root of count 1048576 has one hex digit flipped, passed through `--canonical`. If this passes, the harness is not checking that row, and the whole run is void.
5. Zero-check: the output must show 8,197 fed counts. If it shows 0 or any other number, the run is void.
6. Record the start and end time, the Node version, the machine, and the stdout and stderr in full. Add a SHA256SUMS over all the outputs.

## Acceptance

- **PASS:** steps 2 and 3 exit 0 with 8,197 and 4 counts fed, the negative control exits non-zero, and the input hashes match the table above. C-018 then moves from CONTRADICTED to VERIFIED_LOCAL (self-run, W0). C-017's scope note is replaced.
- **FAIL:** any root or peak mismatch. That failure is preserved as a counterexample, and C-018 stays CONTRADICTED with a concrete divergence.
- **Resource failure:** timeout or out of memory is recorded as INCONCLUSIVE, never as PASS or FAIL.
- In every case, a same-session run is not independent witnessing. W0 stands.

Execution is requested as part of R16-R3 and needs explicit approval.
