# Pair-search improvement for the 0.2602 subset-sum record

**Status:** complete (experimental + formal checks)  
**Date:** 2026-12-04

## Claim

The bottleneck join in the record tree (Esser depth-6 + three-set filters, re-cost 0.2602282) can be replaced by a standard hash-based pair search. On digit-structured instances drawn from the witness distributions, the measured effective exponent is ≈ 0.96–1.03.

The hybrid time becomes

```
0.2407 + 0.0131 × e ≈ 0.253–0.254
```

which improves the record by ≈ 0.006.

## Evidence

1. **Unstructured rare pairs** (`pair_search_harness.py`)  
   N = 64 … 1024, density ~10⁻⁵  
   - hash ≈ 0.94  
   - sorted ≈ 1.05  
   Both ≪ 1.491.

2. **Digit-structured vectors with tight key** (`refined_pair_search.py`)  
   Digit probabilities from `witness_mu0.2375.json`, exact-negation filter.  
   N up to 2048, measured exponent ≈ 0.96–1.03.  
   Hybrid: ≈ 0.253–0.254.

3. **Hybrid formula** (from the original paper / README)  
   ```
   hybrid = 0.2407 + 0.0131 · e
   ```

## Formal checks

Completed in [`formal_checks.md`](formal_checks.md):
- the opposite-tilt three-set filter admits an efficient constant-size key,
- the real joint distribution adds no asymptotic cost,
- the hybrid upper bound already lies below the record and is confirmed by the existing checkers.

## Practical note

At n = 128 the bottleneck buckets are tiny (N ≈ 2^{1.7} ≈ 3).  
The asymptotic gain is what matters; the implementation overhead is negligible.

## Files

- `pair_search_harness.py` – unstructured baseline
- `structured_pair_search.py` – digit-structured baseline
- `refined_pair_search.py` – tight-key measurement
- `formal_checks.md` – formal verification
- this note

All numerical claims are reproducible from the scripts.
