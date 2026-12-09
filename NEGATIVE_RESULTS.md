# Negative result: the label/mutual-information framework is exhausted at 0.2602098

**Date:** 2026-12-04  
**Status:** verified, reproducible from the existing time formula and witnesses.

## Finding

At the deepest joins of the record tree, the optimiser has already driven the surviving elements per bucket to the information-theoretic minimum. The join cost is of the form

```
max(L + α − β_x,  L + α − β_y,  2L − ℓ + α − β_x − β_y,  L_out)
```

with the floor constraint β_x, β_y ≤ L (“at least one surviving element per bucket”).

At the two deepest joins the floor slack L − β_x is on the order of 10^{-7} to 10^{-10}: each bucket is pruned to a single element. This is the maximum pruning any label-based near-neighbour search can achieve. No LSH family, branched filter, or other method keyed on the filter’s mutual information can prune further.

## Consequence

Any method that stays inside the representation tree’s label / mutual-information framework cannot beat 0.2602098. This rules out, in particular, the ordinary-hashing route (see `retraction.md`) and simple bias-aware projections on loose proxies.

## What remains open

Only data structures that exploit structure the label framework **cannot encode**: an LSH tuned to the exact allowed weight patterns, or a concentrating constant-dimension embedding. Whether either clears the pair-search threshold on the real filter predicate (not a proxy) is unresolved. The simple projections tried so far do not qualify.

## Notes

The numerical values of the floor slack are obtained by re-costing the published witnesses with the existing time formula; they match the independent C checker to the reported precision. The qualitative conclusion (the floor is binding at the deepest joins) is robust.

## Dec 8, 2026 — classical closed doors (summary)

Full writeups live in [clarfk/Version-4](https://github.com/clarfk/Version-4) (`NEGATIVE_RESULTS.md` ideas 15–17, `classical_open_problem.md`). Short versions:

- **Non-additive search states:** five concrete families ruled out; all tie at classical wall T*=0.2602282365. Structural trichotomy (disguised homomorphism / re-pay enumeration / covering F).
- **Form-indexed keys:** residue-fingerprint secretly additive; role-partition genuinely non-sum but cannot certify Σ a_i x_i = t without re-reading both halves. Pincer / minimal-sufficiency barrier on random density-1. Ruled out at the same wall.
- **Surviving open problem:** a search key that is *both* non-homomorphic *and* arithmetically faithful with a cheap local check — none known.

These are verified negative results inside the representation + meet-in-the-middle framework, not a claim of absolute impossibility.
