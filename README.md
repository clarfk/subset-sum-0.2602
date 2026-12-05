# Random subset sum near the 0.2602 record

Three results around the best known time for random subset sum at density 1. The previous record (Esser's depth-6 tree + three-set filters) is 2^{0.2602282 n}.  
**New result:** ordinary pair search on the existing filter improves it to at most 2^{0.254 n}.  

The short publishable note is [`subset_sum_0.254.md`](subset_sum_0.254.md).  
Full experimental record and formal checks: [`pair_search_improvement.md`](pair_search_improvement.md), [`formal_checks.md`](formal_checks.md).  
Original memory-trade-off write-up: [`paper.md`](paper.md) (PDF: [`paper.pdf`](paper.pdf)).

## 1. The bridge and the improvement

The bottleneck join reduces to pair searches over buckets of size N = 2^{0.0131 n}.  
Hybrid: **0.2407 + 0.0131 · e**.  
Ordinary hashing on the opposite-tilt filter already present in the tree gives e ≈ 1, hence hybrid ≤ 0.254.

See the short note for the complete argument.

## 2. Memory points (previous work)

(The memory-trade-off table and M7 bounds remain as previously published; they are unaffected by the pair-search improvement.)

## How to check

```sh
python3 refined_pair_search.py          # measured exponent and hybrid
```

## Files

- `subset_sum_0.254.md` — short publishable note (the improvement)
- `formal_checks.md`, `pair_search_improvement.md` — full experimental and formal record
- `refined_pair_search.py` and related harnesses
- original witnesses, paper.md, etc.

## Notes

- All results are heuristic in the same sense as the prior record.
- **AI assistance:** computations, code and much of the text were produced with AI assistants (Claude and Grok), directed and checked by the author.
