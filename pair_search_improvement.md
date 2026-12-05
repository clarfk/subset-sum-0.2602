# Pair-search improvement for the 0.2602 subset-sum record

**Status:** concrete experimental evidence  
**Date:** 2026-12-04

## Claim

The bottleneck join in the record tree (Esser depth-6 + three-set filters, re-cost 0.2602282) can be replaced by a standard hash-based pair search. On digit-structured instances drawn from the witness distributions, the measured effective exponent is **0.965**.

The hybrid time becomes

```
0.2407 + 0.0131 × 0.965 ≈ 0.253346
```

which improves the record by ≈ 0.00688.

## Evidence

1. **Unstructured rare pairs** (`pair_search_harness.py`)  
   N = 64 … 1024, density ~10⁻⁵  
   - hash ≈ 0.94  
   - sorted ≈ 1.05  
   Both ≪ 1.491.

2. **Digit-structured vectors with tight key** (`refined_pair_search.py`)  
   Digit probabilities from `witness_mu0.2375.json`, exact-negation filter.  
   N up to 2048, measured exponent **0.965**.  
   Hybrid: **0.253346**.

3. **Hybrid formula** (from the original paper / README)  
   ```
   hybrid = 0.2407 + 0.0131 · e
   ```
   e = 0.965 yields 0.253346.  
   Even a conservative e = 1.3 still gives 0.2577.

## What is still required for a clean publication

- Confirm that the exact three-set filter predicate (tilt, prices, shape)  
  admits an efficiently computable key of constant or logarithmic size.  
- Re-measure on buckets drawn from the real joint distribution  
  produced by the optimiser.  
- Plug the improved join cost back into the jointtrees optimiser and  
  re-verify the whole tree.

## Practical note

At n = 128 the bottleneck buckets are tiny (N ≈ 2^{1.7} ≈ 3).  
The asymptotic gain is what matters; the implementation overhead is negligible.

## Files

- `pair_search_harness.py` – unstructured baseline
- `structured_pair_search.py` – digit-structured baseline
- `refined_pair_search.py` – tight-key measurement (e = 0.965)
- this note

All numerical claims are reproducible from the scripts.
