# Changes

## 2026-12-08
- Logged Dec-8 classical closed doors (non-additive, form-indexed pincer) in `NEGATIVE_RESULTS.md`; pointer to Version-4 for full writeups. in this correction

A short list of what was changed in `paper.md`, `paper.pdf` and `README.md`, and why. Source: Clark's 2 December 2026, 8:34 PM (America/New_York) release (`release2.zip`), whose paper and README match the public GitHub text. The zip already uses the folder layout the README describes; the GitHub `main` listing at the time of the check was flat.

## 1. Verification honesty

The points use three-set (3-label) filters, which jointtrees does not cost. The witness files store placeholder filters that keep every vector (centre size 1/2, prices 0). `jointtrees verify` therefore checks tree feasibility, list sizes and memory, and compares against a claimed *unfiltered* time of about 0.42, not the 0.2602-range times in the table. Those times come from `verify_point.py` / `recost_filters.py` and from `time.c`, which do include the three-set filters.

The Abstract, Method, Verification and README were rewritten to say this. A Method paragraph now defines the filter: P(z | x, y) ∝ 2^(c_z + a_z[x] + b_z[y]), with costs α = I(XY; Z) and β_x = I(X; Z), β_y = I(Y; Z). A clearly labelled caveat states that the claim that three-set centres can be built at this cost is not yet proved; it is the natural extension of Esser's two-label construction, taken as an assumption.

## 2. The number 0.2602282 is a three-set time, not Esser's two-label record

This is a mislabel in the original text. Independent recost of `base/subsetsum_digits-3to3_d6_parts2.json` with the three-set formula gives time 0.2602282365 and maximum stored list 0.2593155, which are the paper's 0.2602282 and 0.2593. Esser's published two-label record for the same shape (depth 6, digits −3..3, two parts) is 0.26194694, printed as 0.2620, with memory 0.25599. That is the number earlier work cited, and it is the claimed time of Esser's witness `subsetsum_digits-3to3_d6_filter_parts2.json`.

ePrint 2026/2997 could be fetched only as the official abstract, not the PDF (the site returned 403). The abstract of the fourth revision (received 23 November 2026, last revised 29 November 2026) states time 2^(0.2620n) and memory 2^(0.2120n), and that combining Esser's techniques with the filters of a concurrent work reduces the time to 2^(0.2603n). We kept 0.2602282, labelled it as the three-set recost of the base tree, and marked the Esser attribution `[citation: exact Esser version needed]`. The 0.2603n remark is noted; 0.2602282 rounds up to 0.2603 at four decimals (Esser's rounding rule for times), but without the PDF we do not identify the two figures. Esser's depth-7 point (memory 0.212, time 0.26198) is confirmed from his witness (claimed time 0.26198045).

## 3. The ω = 9/4 claim is softened

The original line "ω = 9/4 is now known exactly (OpenAI, 2026)" overstates a very recent preprint: OpenAI, *The matrix multiplication exponent is nine fourths*, 24 November 2026, https://github.com/openai/math. The formal statement has a Lean proof, but it is not a settled, refereed fact. Both the paper and the README now use conditional language ("even if ω were 9/4…" / "even if that bound holds") and cite the preprint.

## 4. Consistency

- One AI credit in both files: "AI assistants (Claude by Anthropic, and Grok)". The markdown already named both; the old PDF named only Claude.
- "IPOPT-type interior-point solvers" is now "SLSQP from several starts". The shipped optimiser in `recost_filters.py` is SLSQP; an IPOPT run was not verifiable from the release.
- File paths follow the folder layout of the 8:34 PM release (`witnesses/`, `points/`, `base/`, `scripts/`, `crosscheck/`, `tensor/`). `tensor/koszul.py` in the data-availability sentence is now `koszul.py`, and the README says a flat checkout should be arranged into those folders or have the prefixes dropped. The Koszul commands are given in a form that works from the release root; the original `cd tensor` form is also noted as correct.
- The first memory-table row is labelled "uncapped three-set", not "record tree". The 0.2399 row is explained as the μ = 0.2400 run.

## Check of the release (2 December 2026, evening, America/New_York)

Commands were run from a copy of `release2.zip` with jointtrees from github.com/Memphisd/jointtrees (format 5, clone of 29 November 2026) and JAX 0.12.1. The existing `/workspace/subsetsum/venv` install only reads format 3 and rejects these witnesses.

| Check | Result |
|---|---|
| `python3 -m jointtrees verify witnesses/` (all 9) | PASS, all 9. Confirms feasibility and memory against claimed *unfiltered* times ≈ 0.42–0.44, not the table times. A few memories slightly exceed μ (e.g. 0.21750078 vs 0.2175) but stay within the library's 10⁻⁶ tolerance. |
| `python3 -m jointtrees verify witnesses/witness_mu0.2375.json` as written | PASS (same as above, one file). |
| `scripts/verify_point.py` for each μ | Independent three-set times match the table and `time.c` to 10 digits. The script exits 0 but, as shipped, is truncated: it prints `compiled model said` and no compiled-model number. It also overwrites the named witness file. |
| `gcc -O2 -o time crosscheck/time.c -lm` and `./time` on every `inputs_mu*.txt` | PASS. The README example prints `0.2602304516` exactly. |
| Independent entropy-form recost (klabel_bound-style I(XY;Z), I(X;Z), I(Y;Z)) of all 9 input files | Agrees with `time.c` / `verify_point.py` to 10 digits. |
| `python3 koszul.py MM333 3:1,5:2` | PASS, border rank ≥ 15, 0.7 s. |
| `python3 koszul.py M7sq 7:3` | PASS, ≥ 25, 1.7 s. |
| `python3 koszul.py M7cube 7:3 1` | PASS, ≥ 104, 11 s. |

Exact three-set times (C, `verify_point.py`, and the independent recost all agree):

| μ (file) | Table time | Exact time | jointtrees memory (placeholders) |
|---|---|---|---|
| 0.2593 (base, uncapped) | 0.2602282 | 0.2602282365 | max L = 0.2593155 |
| 0.2400 (table 0.2399) | 0.2602285 | 0.2602285298 | 0.2398838423 |
| 0.2375 | 0.2602305 | 0.2602304516 | 0.2374992538 |
| 0.2350 | 0.2602538 | 0.2602537837 | 0.2349998264 |
| 0.2325 | 0.2603129 | 0.2603129253 | 0.2324999387 |
| 0.2300 | 0.2605350 | 0.2605349837 | 0.2300003342 |
| 0.2275 | 0.2608886 | 0.2608886412 | 0.2275004275 |
| 0.2250 | 0.2613045 | 0.2613045039 | 0.2250007501 |
| 0.2200 | 0.2623988 | 0.2623988309 | 0.2200008793 |
| 0.2175 | 0.2632874 | 0.2632873758 | 0.2175007757 |

No new numerical claims were invented. The depth-7 three-set experiment (0.26195n) was left as the author stated it; it was not re-run here.
