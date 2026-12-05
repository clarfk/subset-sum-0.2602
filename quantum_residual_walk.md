# Quantum residual walk for subset sum — corrected

**Status: the earlier 0.10–0.12 claim is withdrawn.** It came from a mis-stated MNRS
cost. With the correct formula the residual walk costs 2^{(3α/4)n}, not 2^{(α/2)n}, and
the composed exponents land at ~0.15–0.18 — in line with existing quantum subset-sum
results, not below them.

## Overview

A shallow representation tree produces residual lists of size 2^{αn}. One then wants a
quantum walk (MNRS) on the Johnson graph to join them. The question is whether that join
costs less than the classical placement cost 2^{αn}. It does — but not by as much as a
naive sqrt; the spectral-gap penalty brings most of it back.

## Cost model (corrected)

Stated quantities (unchanged):
- residual lists: size 2^{αn} each
- Johnson-graph spectral gap: δ = Θ(2^{−αn/2})
- setup: S = 2^{(α/2)n}
- update U, check C: polynomial
- marked fraction: ε ≈ 2^{−αn}

The MNRS search cost is **not** a sum of independent terms. The search factor 1/√ε
multiplies the update term, which already carries the spectral-gap factor 1/√δ:

    T = S + (1/√ε) · ( U/√δ + C )

Substituting:
- 1/√ε = 2^{(α/2)n}
- 1/√δ = 2^{(α/4)n}
- dominant term: (1/√ε)·(1/√δ)·U = 2^{(α/2)n} · 2^{(α/4)n} · poly = 2^{(3α/4)n}
- setup S = 2^{(α/2)n} is lower-order

So

    T = 2^{(3α/4)n + o(n)}.

The earlier write-up wrote `T = S + U/√δ + C/√ε`, which drops the 1/√ε factor on the
update term and gives the incorrect 2^{(α/2)n}. The 1/√δ spectral-gap penalty is exactly
the residual placement cost; it is not removed by the walk.

## Composition

    total exponent = max(τ, 3α/4),

with τ the shallow-tree exponent.

| residual α | residual walk (3α/4) | total (tree ≤ 0.15) |
|---|---|---|
| 0.20 | 0.15 | ~0.15 |
| 0.22 | 0.165 | ~0.165 |
| 0.24 | 0.18 | ~0.18 |

## Comparison

These sit in the range of published quantum subset-sum exponents (ternary ~0.184,
BBSS ~0.216), not below them. The residual quantum walk matches the existing approaches;
it does not remove the placement floor and is not a record. This is consistent
with the fact that quantum subset-sum walks have long landed near 0.2: if a plain MNRS
walk gave α/2, a sub-0.12 exponent would already be known.

## Assumptions (unchanged, and they do not rescue the number)

- QRAQM for residual lists.
- Coherent-update heuristic (as in the existing quantum-walk literature).
- Residual matching predicate checkable in poly time.

None of these change the 3α/4 leading behaviour; the correction is in the cost formula,
not the assumptions.

## Status

Schematic model of the residual join, corrected. The leading dependence is 3α/4, robust
to walk-radius optimization at this level of accuracy. No improvement over existing
quantum subset-sum exponents. The published QRAQM point (Adams–Iglesias, 0.198) was
separately found effectively optimal by a 1,267-point search; this residual-walk sketch
does not beat it.
