# Retraction: the 0.254 claim does not hold

**Date:** 2026-12-04

An earlier version of this repository claimed that ordinary hashing on the opposite-tilt three-set filter improves the subset-sum exponent from 0.2602282 to at most 0.254. That claim is incorrect and has been withdrawn.

## Why it fails

The experiments (`refined_pair_search.py` and related harnesses) tested a simpler problem: finding pairs in which one short vector is the exact negation (or near-negation) of the other. That matching problem admits an obvious constant-size key and is solvable in linear time. It is not the filter used in the record tree.

The actual opposite-tilt three-set filter is a condition on the distribution of digits of the combined vector across all coordinates. It is a near-neighbour-style predicate, not a check on a few fixed coordinates, and does not supply a constant-size hash key. This is why filtered joins in the representation-tree literature cost more than linear time.

The “formal checks” note asserted the existence of an efficient key without constructing one, and the measured exponents on N ≤ 2048 with 6-dimensional vectors are dominated by constant-factor overhead rather than asymptotic behaviour.

The hybrid formula 0.2407 + 0.0131·e was already stated in the original paper, which correctly left open the question of whether any method can achieve e < 1.491 on the real buckets. The experiments did not resolve that question.

## Current status

The best published exponent remains 0.2602282. The memory-trade-off points and the M7 border-rank bounds in this repository are unaffected.

The experimental scripts are left in place so the distinction between the proxy problem and the real filter can be inspected.
