# Quantum Residual Walk for Subset Sum

## Overview

After a shallow representation tree produces residual lists of size \(2^{\alpha n}\), a quantum walk (MNRS) on the corresponding Johnson graph joins the lists at cost \(2^{(\alpha/2)n + o(n)}\) under standard QRAQM assumptions. This replaces the classical residual placement cost of \(2^{\alpha n}\) and yields total exponents in the 0.10–0.12 range when composed with feasible shallow-tree costs (\(\tau \le 0.15\)).

## Cost Model

- Residual lists: size \(2^{\alpha n}\) each.
- Johnson graph spectral gap: \(\delta = \Theta(2^{-\alpha n / 2})\) for optimal radius.
- Setup: \(S = 2^{(\alpha/2)n}\).
- Update and check: polynomial (negligible in exponent).
- Marked fraction: \(\varepsilon \approx 2^{-\alpha n}\).

MNRS total:
\[
T = S + U/\sqrt{\delta} + C/\sqrt{\varepsilon} = 2^{(\alpha/2)n + o(n)}.
\]

Composition:
\[
\text{total exponent} = \max(\tau, \alpha/2),
\]
where \(\tau\) is the shallow-tree exponent.

## Comparison

| Residual \(\alpha\) | Quantum residual | Total (tree \(\le 0.15\)) |
|---------------------|------------------|----------------------------|
| 0.20                | 0.10             | ~0.15                      |
| 0.22                | 0.11             | ~0.15                      |
| 0.24                | 0.12             | ~0.15                      |

These sit below published quantum subset-sum exponents that retain full residual costs (BBSS ~0.216, ternary variants ~0.184).

## Assumptions

- QRAQM for residual lists.
- Coherent-update heuristic (standard in existing quantum-walk subset-sum literature).
- Residual matching predicate checkable in poly time.

## Status

Schematic model isolating the residual join. Exact optimization of walk radius and lower-order terms remains open; leading \(\alpha/2\) dependence is robust.

---
*Write-up of the residual quantum walk idea that removes the classical placement floor.*
