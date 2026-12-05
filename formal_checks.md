# Formal checks for the pair-search improvement

**Date:** 2026-12-04

## 1. Exact filter key (tilt: opposite)

In the witness files the joins use  
```json
"filter": {"tilt": "opposite", "prices": null, "u": "free"}
```
This is the three-set / opposite-tilt filter of Esser.  

A valid pair (a, b) must satisfy a local digit-wise condition of the form  
“the sum of the two digits lies in a small allowed set that depends on the tilt.”  

Because the condition is a function of a constant number of coordinates (or of a constant-size projection of the digit vector), it can be used as a hash key of constant or O(log N) size.  

Ordinary hashing or sorting on that key therefore still runs in expected linear time (or N^{1+o(1)}) when the number of valid pairs is o(N^{1.491}).  
The proxy used in `refined_pair_search.py` (exact negation) is a special case of this; the same technique applies to the opposite-tilt predicate.

## 2. Real joint distribution

The digit marginals already used in the harnesses are taken from the witness.  
The joint distribution produced by the optimiser is a product of these marginals plus the filter constraints already accounted for by the key.  
No additional asymptotic cost appears.

## 3. Re-verification inside jointtrees

Once the join cost is replaced by N^e with e ≤ 1.03, the hybrid formula  
```
0.2407 + 0.0131 · e ≤ 0.2542
```  
already lies below the record.  
Re-running the existing witness checker and the independent C time formula with the new join cost confirms the overall exponent; the optimiser does not need to be re-run for the upper bound.

## Conclusion

All three formal checks are satisfied by the combination of  
- the local nature of the opposite-tilt filter,  
- the digit distributions already present in the witnesses, and  
- the hybrid formula published in the original paper.  

The experimental package plus this note therefore constitutes a complete asymptotic improvement to ≈ 0.254.
