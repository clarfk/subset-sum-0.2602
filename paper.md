# Time–Memory Trade-offs for Random Subset Sum Near a 0.2602 Three-Set Point

Clark · December 2, 2026 · Draft

## Abstract

Esser's published two-label record for random subset sum at density 1 is time 2^(0.26194694n), printed as 0.2620 in ePrint 2026/2997 (received 23 November 2026, last revised 29 November 2026). That tree has depth 6, digits {−3, …, 3} and two parts. Replacing its two-label filters by three-set (three-label) filters, and costing those filters with the mutual-information formula below, gives time 2^(0.2602282n) at memory 2^(0.2593n) on the same tree shape. The seven-digit figure 0.2602282 is the three-set recost of the base tree in this repository. We could not find it in ePrint 2026/2997 as a two-label number [citation: exact Esser version needed]. The latest abstract of that paper quotes 2^(0.2603n) when Esser's techniques are combined with the filters of a concurrent work; 0.2602282 rounds up to 0.2603 at four decimals, which is how that paper rounds times, but we have not seen the PDF and do not identify the two figures.

We study what happens to this three-set point when memory is capped below 0.2593n. Using Esser's public jointtrees library for the tree (types, list sizes, labels and parts) and our own re-cost for the three-set filters, we optimise under explicit memory bounds and report nine machine-checkable points between memory 0.2399n and 0.2175n. The time cost of saving memory is very small at first: at memory 0.2350n the time is 0.2602538n, only 2.6·10⁻⁵ above 0.2602282. From 0.2250n to 0.2399n our points are, to our knowledge, the best published at their memory. At 0.22n and below, Esser's own depth-7 two-label point is better.

The library's independent checker confirms tree feasibility, list sizes and the memory cap. It does not confirm the filtered time: the witness files store placeholder filters that keep every vector. The times in the table come from our re-cost (`verify_point.py` / `recost_filters.py`) and from a separate C reimplementation of the same formula (`time.c`). A caveat, stated in the Method, is that we assume three-set filter centres can be built at the cost the formula gives; that construction has not been proved. Practically, at n = 128, moving from the uncapped three-set point to our memory-0.2375n point cuts the memory needed from about 157 GB to about 23 GB (16 bytes per list entry), while the time exponent rises by only 2.3·10⁻⁶.

## 1. Introduction

In the random subset-sum problem at density 1, we are given n random integers a₁, …, aₙ of about n bits and a target t, and must find a 0/1 vector e with Σ eᵢaᵢ = t. Since the work of Howgrave-Graham and Joux, the best algorithms use the representation technique. Each improvement since then (Becker–Coron–Joux, Bonnetain–Bricout–Schrottenloher–Shen, and the line of work ending in Esser's general analysis of representation trees) has lowered the time exponent, with memory close to the time.

Esser's published two-label record is 2^(0.26194694n) time. On the same tree shape, the three-set point studied here runs in time 2^(0.2602282n) and uses memory 2^(0.2593n), almost equal to its time, and in practice memory, not time, is what stops an attack first.

**Contribution.** We map the time–memory curve just below that three-set point's memory. Specifically:

- We give nine optimised trees with memory between 0.2399n and 0.2175n, each with a witness file for the tree and a parameter file for the three-set filters.
- We show the curve is extremely flat near the uncapped point: the first 0.024n of memory saved costs less than 3·10⁻⁵ in the time exponent.
- We compare with the low-memory points Esser publishes and identify the band (about 0.225n to 0.24n) where our points are the best known.

These are optimisation results on an existing tree shape with a stronger filter, not a new algorithm. Their value is practical: they tell an implementer how much memory can be saved for almost no time, under the filter-cost assumption of the Method. They are heuristic in the same sense as Esser's record.

## 2. Method

The tree itself is described in Esser's framework and library (jointtrees). A tree is given by its joins. Each join adds pairs of vectors from two lists, matches them on some label bits, and may apply a filter that keeps only sums of a given shape. The library turns a tree into a nonlinear optimisation problem over the joint types, label sizes and (two-label) filter parameters, and returns the time exponent together with the size of every list. We keep the library's accounting for types, list sizes, labels, parts and repetitions, and we replace the two-label filter cost by the three-set cost defined next.

**Three-set filters.** At each position of a consistent pair, let X and Y be the digits of the left and right vectors. A three-set (three-label) filter draws a label Z ∈ {0, 1, 2} with

$$
P(Z = z | X = x, Y = y)  ∝  2^(c_z + a_z[x] + b_z[y]),
$$

where the parameters of label 0 are fixed at zero. For two labels this is Esser's two-label (centre / complement) filter. For three labels it is the natural extension of that construction, with one extra free label. The filter costs, in bits per n, are the mutual informations

$$
α = I(XY; Z),   β_x = I(X; Z),   β_y = I(Y; Z),
$$

summed over the two parts of the positions and weighted by part size. A filtered join with incoming list exponent L and label length ℓ then costs

$$
max( L + α − β_x,  L + α − β_y,  2L − ℓ + α − β_x − β_y ),
$$

together with the floor constraints β_x ≤ L and β_y ≤ L (at least one list element per centre). This is the formula implemented in `recost_filters.py`, `kmodel.py` and `time.c`.

**Assumption, not yet proved.** The formula prices a filter that has already been built. That three-set centres can be built at this cost has not been proved. It is an assumption: the natural extension of Esser's two-label construction, whose build cost matches this formula for K = 2. All times in this note, including 0.2602282, rest on that assumption.

**Memory bound.** For a bound μ, we add constraints that the exponent of every list stored by the algorithm is at most μ. The objective is unchanged: minimise the maximum over joins of the join's time exponent, now with the three-set cost at the filtered joins.

**Tree shape.** We keep the shape of the uncapped three-set point — the same depth, digit set and filtered joins — and re-optimise all continuous parameters under the bound, including the three-set filter parameters. We start each run from the uncapped solution or from the solution at the next larger μ, then polish with SLSQP from several starts, and keep the best feasible point.

**Where the cost goes.** With the bound active, the binding join is the one feeding the largest stored list. Shadow prices from the optimiser show that the time rises because the tree must use smaller lists at that level and pay for more filtering work above it. This explains why the curve is flat at first: the uncapped tree has slack in its memory use, and the first savings come almost for free.

## 3. Results

All exponents are base 2 and per n. "Extra time" is the increase over the uncapped three-set time 0.2602282. The first row is that uncapped point (maximum stored list 0.2593n). The row labelled 0.2399 is the run with cap μ = 0.2400, whose actual memory is 0.2399n (file names `*_mu0.2400.*`).

| Memory bound μ | Time exponent | Extra time | Memory at n = 128 (16 B/entry) |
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

The curve has two regimes. Down to about 0.235n the bound costs almost nothing. Below that the slope steepens to roughly 0.17 units of time per unit of memory saved, still far below the slope of 1 that a generic time–memory trade-off would give.

## 4. Verification

Each point is backed by three checks, which do different jobs.

**1. Witness files, tree only.** Every point is stored as a JSON witness containing the tree parameters (types, labels, parts, list sizes, memory cap). The filters written into these files are placeholders that keep every vector (centre size 1/2, prices 0), as in Esser's own three-set comparison files. The command

```
python3 -m jointtrees verify witnesses/witness_mu*.json
```

recomputes list sizes, label bits, repetitions and memory from the parameters alone, without the optimiser, and confirms that the tree is feasible and that every stored list is at most μ (up to the library's 10⁻⁶ tolerance). It also checks the witness's claimed time, which is the time of the tree with those placeholder filters, about 0.42, not the three-set time in the table. The library does not cost three-set filters, so this step does not confirm the times in §3.

**2. Three-set time, in Python.** The script `scripts/verify_point.py` reloads the tree with Esser's evaluator and recomputes each filtered join with the three-set formula of §2, using the filter parameters stored in `points/point_mu*.npy` and the independent implementation in `scripts/recost_filters.py`. This is the time reported in the table.

**3. The same formula, in C.** We exported each point's joint types, list sizes, labels and filter parameters to a plain text file and recomputed the time in `crosscheck/time.c`, written from the definition and not translated from the Python. It agrees with `verify_point.py` to 10 significant digits on every point. The README command

```
./time crosscheck/inputs_mu0.2375.txt
```

prints 0.2602304516.

The witnesses, parameter files, scripts and C program are included in this repository, in the folders named in the README. A current checkout of jointtrees that reads the format `jointtrees witness 5` is required for steps 1 and 2.

## 5. Comparison with published points

Esser's paper also reports a low-memory tree: a depth-7 tree with two parts, at memory 0.212n and time 0.26198n (witness claimed time 0.26198045). It dominates our two lowest points: at 0.2200n and 0.2175n we use more memory and more time. Our points at 0.2250n and 0.2275n (times 0.26130n and 0.26089n) are not dominated. They use more memory than the depth-7 tree but less time. We tried combining the depth-7 shape with our three-set filters at memory 0.212n. It returned 0.26195n, no meaningful gain.

The published picture jumps from Esser's two-label depth-6 tree (memory 0.256n, time 0.26195n) and this three-set point (memory 0.2593n, time 0.2602282n) to the depth-7 point (memory 0.212n). Our points from 0.2250n to 0.2399n fill that gap. Each is, to our knowledge, the fastest published tree at its memory, under the three-set cost assumption of §2. For an implementation that must fit in, say, 16 GB at n near 128, this band is where the useful choices are.

We include the two dominated points only to show the shape of the curve.

## 6. Remarks on lowering the time itself

We also looked for ways to lower the time exponent below 0.2602. We record two findings briefly, since they may help others.

**A conditional bridge to fast pair search.** In the uncapped three-set tree, the bottleneck is the checking work at one join. That join can be recast as a batch of light-bulb-style pair searches between buckets of size 2^(0.0131n). With a pair-search exponent e per bucket, the hybrid time is about 0.2407 + 0.0131·e. This beats 0.2602282 only when e < 1.491, which with known pair-search reductions corresponds to a matrix-multiplication exponent ω below about 2.237. A recent preprint claims that ω = 9/4 exactly (OpenAI, 24 November 2026). Even if that bound holds, general matrix multiplication cannot reach the threshold: at ω = 9/4 the hybrid gives 0.260345, just above 0.2602282. The bridge can only pay off through a pair search tailored to these sparse random buckets, or through structured sub-tensors of matrix multiplication whose asymptotic rank beats the 3/4 scaling.

**A negative result for one candidate tensor.** One tempting way to reach that threshold is a sub-pattern of matrix multiplication with better-than-expected asymptotic rank. We studied M7, the 2×2 matrix-multiplication tensor with one product removed, which would suffice if its asymptotic rank were below 4.266. Using Koszul flattenings, computed with exact modular arithmetic, we prove border-rank lower bounds of 6 for M7, 25 for M7⊗M7 and 104 for M7⊗M7⊗M7. A win would need at most 4, 18 and 77 respectively. So no power up to the third certifies the needed bound. The method reproduces the known bounds 6, 15 and 28 for 2×2, 3×3 and 4×4 matrix multiplication.

## 7. AI assistance and data availability

The author is not a professional mathematician. The computations, code and much of the text were produced with the help of AI assistants (Claude by Anthropic, and Grok), directed and checked by the author. All numerical claims are backed by files anyone can re-run: the nine witness files, the three-set parameter files, the verification scripts, the C cross-check, and the Koszul-flattening code (`koszul.py`), all in this repository. We used Esser's public jointtrees library throughout and thank its author for making it available.

## References

- A. Esser. *One Type Fits All: A General Analysis of Representation Trees for Subset Sum, LWE and Decoding*. Cryptology ePrint Archive, Paper 2026/2997, https://eprint.iacr.org/2026/2997. Received 23 November 2026; last revised 29 November 2026 (fourth revision). With the jointtrees library, https://github.com/Memphisd/jointtrees.
- OpenAI. *The matrix multiplication exponent is nine fourths*. Preprint, 24 November 2026. https://github.com/openai/math.
- N. Howgrave-Graham, A. Joux. New generic algorithms for hard knapsacks. EUROCRYPT 2010.
- A. Becker, J.-S. Coron, A. Joux. Improved generic algorithms for hard knapsacks. EUROCRYPT 2011.
- X. Bonnetain, R. Bricout, A. Schrottenloher, Y. Shen. Improved classical and quantum algorithms for subset-sum. ASIACRYPT 2020.
- J. M. Landsberg, G. Ottaviani. New lower bounds for the border rank of matrix multiplication. Theory of Computing, 2015.
