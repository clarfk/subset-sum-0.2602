#!/usr/bin/env python3
"""
Synthetic harness for the bottleneck pair-search in the subset-sum record tree.

Buckets of size N ≈ 2^{0.0131 n}. Valid pairs are extremely rare.
This script generates random bucket pairs, plants a few valid matches,
and times simple pair-finding methods to estimate effective exponents
on small N (so we can see trends).
"""

import time
import random
import math
from collections import defaultdict

def generate_instance(N, density=1e-6, dim=32):
    """Generate two buckets of N random items and a few planted valid pairs.
    Items are random integers (or tuples) for matching.
    density = expected number of valid pairs / N^2.
    """
    # For simplicity: items are random 64-bit ints; valid pair means exact match on a hash or sum condition.
    # Plant a few matches by copying values.
    A = [random.getrandbits(64) for _ in range(N)]
    B = [random.getrandbits(64) for _ in range(N)]
    planted = []
    num_planted = max(1, int(density * N * N))
    for _ in range(num_planted):
        i = random.randrange(N)
        j = random.randrange(N)
        B[j] = A[i]  # force a match
        planted.append((i, j))
    return A, B, planted

def naive_search(A, B):
    """O(N^2) baseline."""
    matches = []
    sB = set(B)
    for a in A:
        if a in sB:
            matches.append(a)
    return len(matches)

def hash_search(A, B):
    """Hash-based, expected O(N) if density low, but worst O(N^2)."""
    from collections import Counter
    cnt = Counter(B)
    matches = 0
    for a in A:
        matches += cnt[a]
    return matches

def sorted_search(A, B):
    """Sort + two-pointer or binary search for matches."""
    A_sorted = sorted(A)
    B_sorted = sorted(B)
    matches = 0
    i = j = 0
    while i < len(A_sorted) and j < len(B_sorted):
        if A_sorted[i] == B_sorted[j]:
            matches += 1
            i += 1
            j += 1
        elif A_sorted[i] < B_sorted[j]:
            i += 1
        else:
            j += 1
    return matches

def time_method(method, A, B, trials=3):
    times = []
    for _ in range(trials):
        start = time.perf_counter()
        method(A, B)
        times.append(time.perf_counter() - start)
    return min(times)  # best of trials

def estimate_exponent(N_values, times):
    """Rough exponent from log(time) / log(N)."""
    if len(N_values) < 2:
        return None
    # Use last two points
    n1, n2 = N_values[-2], N_values[-1]
    t1, t2 = times[-2], times[-1]
    if t1 <= 0 or t2 <= 0:
        return None
    exp = math.log(t2 / t1) / math.log(n2 / n1)
    return exp

def main():
    print("Pair-search synthetic harness (bottleneck buckets from subset-sum-0.2602)")
    print("Target: effective e < 1.491 to beat the record\n")

    N_values = [64, 128, 256, 512, 1024]
    results = {"naive": [], "hash": [], "sorted": []}

    for N in N_values:
        print(f"N = {N}")
        A, B, planted = generate_instance(N, density=1e-5)
        # Time methods
        t_naive = time_method(naive_search, A, B)
        t_hash = time_method(hash_search, A, B)
        t_sorted = time_method(sorted_search, A, B)
        results["naive"].append(t_naive)
        results["hash"].append(t_hash)
        results["sorted"].append(t_sorted)
        print(f"  naive: {t_naive:.6f}s  hash: {t_hash:.6f}s  sorted: {t_sorted:.6f}s")

    print("\nRough exponents (from largest N):")
    for name, times in results.items():
        exp = estimate_exponent(N_values, times)
        print(f"  {name}: ~{exp:.3f}" if exp else f"  {name}: insufficient data")

    print("\nNotes:")
    print("- These are tiny N; real buckets are 2^{0.0131 n} which is small for practical n but the exponent matters asymptotically.")
    print("- Hash and sorted are near-linear when matches are rare (as they are).")
    print("- To beat 1.491 we need something that stays sub-quadratic even in the worst case for this structured distribution.")
    print("- Next: plug in the actual digit/filter constraints from the witness JSON.")

if __name__ == "__main__":
    main()
