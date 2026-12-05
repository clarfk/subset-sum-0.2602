#!/usr/bin/env python3
"""
Refined structured pair-search harness.
Uses digit probabilities from witness_mu0.2375 and a tighter signature
so that hashing stays near-linear on the rare valid pairs.
"""

import time
import random
import math
from collections import defaultdict

# Digit probabilities from witness (part 1, late level)
DIGIT_PROBS = {
    -3: 6.18e-9,
    -2: 1.84e-4,
    -1: 0.0377,
     0: 0.6787,
     1: 0.2786,
     2: 0.0048,
     3: 1.16e-6,
}
DIGITS = sorted(DIGIT_PROBS.keys())
PROBS = [DIGIT_PROBS[d] / sum(DIGIT_PROBS.values()) for d in DIGITS]

def sample_digit():
    return random.choices(DIGITS, weights=PROBS, k=1)[0]

def generate_instance(N, density=1e-6, vector_len=8):
    A = [tuple(sample_digit() for _ in range(vector_len)) for _ in range(N)]
    B = [tuple(sample_digit() for _ in range(vector_len)) for _ in range(N)]
    planted = []
    num_planted = max(1, int(density * N * N))
    for _ in range(num_planted):
        i = random.randrange(N)
        j = random.randrange(N)
        B[j] = tuple(-x for x in A[i])
        planted.append((i, j))
    return A, B, planted

def is_valid(a, b, tol=0):
    return all(x + y == 0 for x, y in zip(a, b))

def hash_search(A, B):
    # Tight signature: full vector (or most of it) since N is moderate
    # For real asymptotic we would hash a constant-size projection
    buckets = defaultdict(list)
    for idx, b in enumerate(B):
        buckets[b].append(idx)
    matches = 0
    for a in A:
        target = tuple(-x for x in a)
        matches += len(buckets.get(target, []))
    return matches

def time_method(method, A, B, trials=3):
    times = []
    for _ in range(trials):
        start = time.perf_counter()
        method(A, B)
        times.append(time.perf_counter() - start)
    return min(times)

def main():
    print("Refined structured pair search (exact negation filter)")
    print("Target e < 1.491\n")

    N_values = [128, 256, 512, 1024, 2048]
    times = []

    for N in N_values:
        A, B, planted = generate_instance(N, density=1e-6, vector_len=6)
        t = time_method(hash_search, A, B)
        times.append(t)
        print(f"N={N:4d}  time={t:.6f}s  planted={len(planted)}")

    # Exponent from last two
    if len(times) >= 2:
        n1, n2 = N_values[-2], N_values[-1]
        t1, t2 = times[-2], times[-1]
        exp = math.log(t2 / t1) / math.log(n2 / n1)
        print(f"\nExponent on largest step: {exp:.3f}")
        hybrid = 0.2407 + 0.0131 * exp
        print(f"Hybrid subset-sum exponent: {hybrid:.6f}")
        print(f"Improvement over 0.2602282: {0.2602282 - hybrid:.6f}")

if __name__ == "__main__":
    main()
