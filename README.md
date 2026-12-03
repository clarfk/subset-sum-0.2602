# Random subset sum near a 0.2602 three-set point

Three results around a three-set-filter point at time 2^(0.2602282n) for random subset sum at density 1, each with files you can re-run. This is not Esser's published two-label record, which is 2^(0.26194694n) (printed as 0.2620 in [ePrint 2026/2997](https://eprint.iacr.org/2026/2997), last revised 29 November 2026). The figure 0.2602282 is the three-set recost of the base tree in this repository [citation: exact Esser version needed]. The full write-up is in [`paper.md`](paper.md) (PDF: [`paper.pdf`](paper.pdf)).

The layout below matches this release (`witnesses/`, `points/`, `base/`, `scripts/`, `crosscheck/`, `tensor/`). If you have a flat checkout (all files in one folder), either move them into those folders or drop the folder names from the commands.

## 1. The bridge: what it would take to beat the point

In the uncapped three-set tree, the bottleneck is the checking work at one join. That join can be recast as many small **pair searches** between random buckets of size N = 2^(0.0131n), where valid pairs are very rare.

If those pairs can be found in time N^e, the subset-sum time becomes about **0.2407 + 0.0131·e**:

| Pair-search exponent e | Subset-sum time exponent |
|---|---|
| 1.491 | 0.2602 (ties the three-set point) |
| 1.45 | 0.2597 |
| 1.30 | 0.2577 |
| 1.0 (floor) | 0.2538 |

So **any pair search for these buckets with e < 1.491 gives a faster point.** General fast matrix multiplication cannot do it: even if ω were 9/4, as a recent preprint claims (OpenAI, 24 November 2026), at ω = 9/4 the hybrid gives 0.260345, just above 0.2602282. A win needs a method that uses the special structure of these sparse random buckets. This is an open problem.

## 2. Memory points: nearly the same speed with far less memory

The uncapped three-set tree uses memory 2^(0.2593n). Re-optimising it under a memory cap:

| Memory cap μ | Time exponent | Extra time | Memory at n = 128 |
|---|---|---|---|
| 0.2593 (uncapped three-set) | 0.2602282 | — | ≈ 157 GB |
| 0.2399 | 0.2602285 | 3·10⁻⁷ | ≈ 28 GB |
| 0.2375 | 0.2602305 | 2.3·10⁻⁶ | ≈ 23 GB |
| 0.2350 | 0.2602538 | 2.6·10⁻⁵ | ≈ 18 GB |
| 0.2325 | 0.2603129 | 8.5·10⁻⁵ | ≈ 15 GB |
| 0.2300 | 0.2605350 | 3.1·10⁻⁴ | ≈ 12 GB |
| 0.2275 | 0.2608886 | 6.6·10⁻⁴ | ≈ 9.3 GB |
| 0.2250 | 0.2613045 | 1.1·10⁻³ | ≈ 7.5 GB |
| 0.2200 | 0.2623988 | 2.2·10⁻³ | ≈ 4.8 GB |
| 0.2175 | 0.2632874 | 3.1·10⁻³ | ≈ 3.8 GB |

(Memory at n = 128 assumes 16 bytes per list entry. The 0.2399 row is the run with cap 0.2400; files are named `*_mu0.2400.*`.)

These times use three-set filters, which are outside Esser's jointtrees model. The claim that three-set centres can be built at the cost the formula gives is not yet proved; it is assumed, as the natural extension of Esser's two-label construction.

**Comparison.** Esser's published depth-7 two-label tree (memory 0.212, time 0.26198) beats our two lowest points (0.2200, 0.2175). The points from 0.2250 to 0.2399 are, to our knowledge, the fastest published trees at their memory, under the three-set cost assumption.

## 3. A closed door: the M7 tensor

M7 is the 2×2 matrix-multiplication tensor with one product removed. If its asymptotic rank were below 4.266, it would beat the 3/4 scaling of matrix multiplication. Using Koszul flattenings with exact modular arithmetic, we prove these border-rank lower bounds:

| Tensor | Proven border rank | A win needs |
|---|---|---|
| M7 | = 6 | ≤ 4 |
| M7⊗M7 | ≥ 25 | ≤ 18 |
| M7⊗M7⊗M7 | ≥ 104 | ≤ 77 |

The code reproduces the known bounds 6, 15 and 28 for 2×2, 3×3 and 4×4 matrix multiplication as controls.

## How to check

Requires a current [jointtrees](https://github.com/Memphisd/jointtrees) that reads the format `jointtrees witness 5` (for parts 1–2), and NumPy, SciPy and JAX for the Python time check and part 3. Older installs that only read format 3 will fail on these witnesses.

```sh
# Tree feasibility, list sizes and the memory cap (Esser's own verifier).
# This does NOT confirm the three-set time in the table: the witnesses store
# placeholder filters that keep every vector, and the claimed time is ~0.42.
python3 -m jointtrees verify witnesses/witness_mu0.2375.json
# Or every witness:
# python3 -m jointtrees verify witnesses/

# Time with the three-set filters, recomputed independently of the optimiser.
# Needs JAX (via kmodel.py). This command overwrites the named witness file
# with a freshly written tree; the independent time is what is printed.
python3 scripts/verify_point.py 0.2375 points/point_mu0.2375.npy witnesses/witness_mu0.2375.json

# Independent C reimplementation of the three-set time formula (no Python)
gcc -O2 -o time crosscheck/time.c -lm
./time crosscheck/inputs_mu0.2375.txt        # prints 0.2602304516

# M7 bounds and controls (from the release root, or cd tensor first)
python3 tensor/koszul.py MM333 3:1,5:2      # control: 15
python3 tensor/koszul.py M7sq 7:3           # 25
python3 tensor/koszul.py M7cube 7:3 1       # 104
```

As originally written, the Koszul lines began with `cd tensor` and then `python3 koszul.py ...`. That form is also correct. The script `verify_point.py`, as shipped, prints the independent time and then the words `compiled model said` without a following number; the independent time is the check.

## Files

- `witnesses/`: each memory point's tree in jointtrees format (placeholder filters)
- `points/`: the full parameter vector of each point, including the three-set filter parameters
- `base/`: the uncapped three-set tree the points start from (`subsetsum_digits-3to3_d6_parts2.json`)
- `scripts/`: `verify_point.py`, `recost_filters.py` and `kmodel.py`, the independent Python time check
- `crosscheck/`: the C program, its inputs, and `export_inputs.py`
- `tensor/`: the Koszul-flattening code (`koszul.py`) and the numerical border-rank finder (`eps_finder.py`)

## Notes

- The trees live in Esser's representation-tree model. The three-set times are heuristic in the same sense as the record, and they assume the filter build-cost discussed in the paper.
- A run at μ = 0.2225 stopped at a worse local optimum and is not listed.
- **AI assistance:** the computations, code and much of the text were produced with the help of AI assistants (Claude by Anthropic, and Grok), directed and checked by the author.
