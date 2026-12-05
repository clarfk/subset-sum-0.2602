# Random subset sum near the 0.2602 record

The best known time for random subset sum at density 1 is 2^{0.2602282 n}: Esser's depth-6 representation tree re-costed with the three-set filters of [HG26]. Each result comes with files you can re-run. The full write-up is in [`paper.md`](paper.md) (PDF: [`paper.pdf`](paper.pdf)).

## Note on a retracted idea

An earlier commit claimed that ordinary hashing on the opposite-tilt filter improves the exponent to ≤ 0.254. That claim does not hold. The experiments tested a simpler matching problem (exact negation on short vectors) rather than the real three-set filter, which is a global condition on digit distributions and does not admit a constant-size hash key. See [`retraction.md`](retraction.md).

## 1. The bridge: what it would take to beat the record

In the record tree, the bottleneck is the checking work at one join. That join can be recast as many small **pair searches** between random buckets of size N = 2^{0.0131 n}, where valid pairs are very rare.

If those pairs can be found in time N^e, the subset-sum time becomes about **0.2407 + 0.0131·e**:

| Pair-search exponent e | Subset-sum time exponent |
|---|---|
| 1.491 | 0.2602 (ties the record) |
| 1.45 | 0.2597 |
| 1.30 | 0.2577 |
| 1.0 (floor) | 0.2538 |

So **any pair search for these buckets with e < 1.491 gives a new record.** General fast matrix multiplication cannot do it. A win needs a method that uses the special structure of these sparse random buckets. This remains open.

## 2. Memory points: nearly the same speed with far less memory

The record tree uses memory 2^{0.2593 n}. Re-optimising it under a memory cap:

| Memory cap μ | Time exponent | Extra time | Memory at n = 128 |
|---|---|---|---|
| 0.2593 (record) | 0.2602282 | — | ≈ 157 GB |
| 0.2399 | 0.2602285 | 3·10⁻⁷ | ≈ 28 GB |
| 0.2375 | 0.2602305 | 2.3·10⁻⁶ | ≈ 23 GB |
| 0.2350 | 0.2602538 | 2.6·10⁻⁵ | ≈ 18 GB |
| 0.2325 | 0.2603129 | 8.5·10⁻⁵ | ≈ 15 GB |
| 0.2300 | 0.2605350 | 3.1·10⁻⁴ | ≈ 12 GB |
| 0.2275 | 0.2608886 | 6.6·10⁻⁴ | ≈ 9.3 GB |
| 0.2250 | 0.2613045 | 1.1·10⁻³ | ≈ 7.5 GB |
| 0.2200 | 0.2623988 | 2.2·10⁻³ | ≈ 4.8 GB |
| 0.2175 | 0.2632874 | 3.1·10⁻³ | ≈ 3.8 GB |

(Memory at n = 128 assumes 16 bytes per list entry.)

## 3. A closed door: the M7 tensor

M7 border-rank lower bounds rule out one candidate route to a better matrix-multiplication exponent for the pair-search bridge. See the original paper.

## Files

- `paper.md` / `paper.pdf`: full write-up of the memory points and M7 bounds
- `retraction.md`: why the 0.254 claim does not hold
- witnesses, points, and verification scripts for the memory results

## Notes

- All results live in Esser's representation-tree model and are heuristic in the same sense as the record.
- **AI assistance:** the computations, code and much of the text were produced with the help of AI assistants (Claude and Grok), directed and checked by the author.
