# Classical Analysis Snapshot — 4 December 2026

## Headline numbers

All numbers are asymptotic time exponents log₂(T)/n for random subset sum at density 1.

| | Exponent | Status |
|---|---|---|
| Esser's published record (ePrint 2026/2997 v4) | 0.26194694 | Published |
| Esser's depth-6 tree re-scored with three-set filters (baseline) | 0.2602282365 | Reported by Esser as 0.2603 |
| Same tree with six label sets per filter | 0.2602098391 | Our verified result, not a record |

The six-label point is 1.84·10⁻⁵ below the baseline. Its arithmetic has been checked three ways, and all three agree to 10 digits: Esser's own jointtrees evaluator (tree feasible), a separate NumPy re-score of every filter cost, and a C implementation of the time formula built with six labels. The witness, scorer and C inputs are in `clarfk/Version-4/new_point`. Nobody outside the project has checked it.

## Memory-capped points

Capping memory below the record tree's 0.2593n costs very little time at first. At memory 0.2375n the time is 0.2602305, only 2.3·10⁻⁶ above the baseline 0.2602282. At n = 128 that cuts memory from about 157 GB to about 23 GB. Nine witness points between 0.2399n and 0.2175n are in `clarfk/subset-sum-0.2602`. From 0.2250n to 0.2399n they are, as far as we know, the best published. At 0.22n and below, Esser's depth-7 point is better. These points use the three-set filters, so they do not depend on the six-label question below.

## Six-label filters

We read Howgrave-Graham's Prop. 3, Prop. 5 and Lemma 6 (ePrint 2026/2802) as stated for any finite label set; this has not been confirmed by the author. Under that reading, the six-label filters are covered by those results. The status of the claim is therefore provisional pending author confirmation.

## Ruled out

**Li–Ye partial-match joins.** No gain for Esser's tree. At its slowest joins, every digit position has to match, so those joins are exact-match lookups. Sorting or hashing already runs them in time proportional to the list sizes plus the number of matches, which is as fast as possible. Li–Ye's method targets partial matching on large, dense lists, and its total worst-case saving is small (exponent 0.5 to 0.49999778). This argument holds only if no digit positions are "don't care" at those joins.

**Fast pair search bridge.** The bottleneck join can be recast as many small pair searches between buckets of size 2^(0.0131n), giving a hybrid time of about 0.2407 + 0.0131·e, where e is the pair-search exponent. This beats 0.2602282 only if e < 1.491, which would need a matrix-multiplication exponent ω below about 2.237. With ω = 9/4, general matrix multiplication gives 0.260345, just above the baseline. It could only pay off through a pair search tailored to these sparse random buckets.

Both results point the same way: a classical gain below 0.2602 has to come from smaller lists or fewer matches, not from faster matching.

## External note: matrix-multiplication exponent and element distinctness

An OpenAI result (if the claims hold) sets the matrix-multiplication exponent exactly at \(\omega = 9/4 = 2.25\). This matches the value already used in the bridge-test calculation above; with it the hybrid pair-search time is 0.260345, just above the baseline. The same work establishes a superlinear volume bound on certain tensor networks for list distinctness; translating that bound to ordinary Boolean circuits yields the first known superlinear lower bound \(\Omega(n (\log n)^\sigma)\) for element distinctness (a problem in P). The circuit-complexity consequence is independent of the matrix-multiplication goal and does not affect the subset-sum list sizes or join costs.

## Symmetric trees are forced (classical)

At every merge the combined size is the sum of the two child sizes (in exponent units) minus the constraint, and the cost is set by the larger child. For a fixed sum the larger of two numbers is minimized exactly when they are equal, so balanced children win node by node. Filtering discards a fraction that depends only on the weight pattern of the pieces, not on how the sizes are divided, so it scales both sides equally and leaves the fixed-sum argument unchanged. The same shape of argument applies to the number of representations: equal-weight splits maximize the count. Thus the classical symmetric tree is forced.

The only residual caveat is whether a globally lopsided tree could still gain through interactions across levels. That can be checked by forcing the optimizer to try unequal sizes; the local arguments make a gain unlikely. (Quantum search removes the “cost = larger child” premise, which is why the quantum code can be asymmetric.)

## Leads not yet tested

**Quantum-to-classical transfer (Dec 4, 2026).**
The hybrid QRACM construction in `adams_iglesias_reopt` (quantum search path plus classical stored lists) might contain a step that a classical tree could copy. No such step has been identified. This is a structural reading of the construction (lists built classically, then searched through QRACM), not a check against its actual parameters. Levels where lists are only prepared in superposition were not examined. Revisit if a step turns up that shrinks a list or the number of matches in a way that rewrites as a classical join or filter.

(Background: a classical gain needs smaller lists or fewer matches, since exact-match joins are already as fast as they can be; see the Li–Ye entry above.)

## Quantum hybrid template (QRACM)

The same representation tree can be traversed by a quantum search path that performs lookups into classically stored lists. For a list of size \(2^{\alpha n}\) with match probability \(2^{-\beta n}\), one quantum lookup costs
\[
O\bigl(2^{(\alpha - \beta/2)n}\bigr).
\]
The overall quantum time is dominated by the most expensive level (or the sum of sequential levels).

Published baselines in this model:
- Quantum HGJ-style (depth-first quantum search on the HGJ tree): \(\approx 2^{0.237n}\)
- Quantum-walk versions on similar trees: \(\approx 2^{0.216n}\)–\(2^{0.226n}\)

These are quantum exponents only. They do not alter the classical list sizes or the classical exponents recorded above.

---

*This note records the state of the classical analysis on 4 December 2026, together with the quantum hybrid cost template. It is intended as a self-contained snapshot and does not replace the underlying experimental or theoretical files.*
