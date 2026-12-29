# Certified first-passage comparisons
Albara Khaled Rashed · Research companion to *Certified First-Passage Comparisons from Partial Hazard and Survival Reports*, Section VI.

Can partial survival reports establish that one group of bearings lasted more than a million revolutions longer on average?

**Nine reports suffice.** Chronological acquisition takes 25 to establish the same decision. This is a 64% reduction in archive queries for one exploratory contrast, not a reduction in physical testing, runtime or sample size.

![Chronological bounds and a nine-report certificate](bounds.png)

## Reproduce the bearing example

Run from the repository root with Python 3.11 or later. The verifier and tests use only the standard library.

    python verify.py
    python -m unittest -v

Optional figure: install matplotlib with python -m pip install matplotlib and run python plot.py.

| Evidence | Reports | Advantage in millions of revolutions |
|---|---:|---:|
| Complete capped observations | Direct calculation | 5.219 exact |
| Chronological, A first at each threshold | 25 | At least 1.300 |
| Fixed certificate | 9 | At least 1.900 |

## What is certified?

The [NIST McCool archive](https://www.itl.nist.gov/div898/software/dataplot/data/MCCOOL82.DAT) contains five groups of ten observations. MCCOOL82.DAT is the numerical transcription from the research package. Compare column 5 (experimental alloy, A) to column 4 (VIMVAR M-50, B). Capping lives at 20 million gives means of 14.471 and 9.252 million.

One report gives the fraction of one group surviving strictly beyond one integer threshold. Survival cannot increase with time. Each observation therefore bounds earlier values from below and later values from above. Integrating right rectangles for A and subtracting left rectangles for B bounds the difference from below. The verifier uses exact rational arithmetic and requires a bound strictly above 1.

The figure shows a single unordered certificate, not its acquisition history. The verifier checks this evidence against the archive; it does not implement the adaptive selection policy. A certificate concerns these finite lists, not population significance. Failure to certify is inconclusive.

## Additional checks

comparisons.csv rebuilds chronological results for all ten higher-column versus lower-column contrasts. The tests check bound validity in both directions (20 ordered pairs), monotonicity, the primary result and equality at the strict threshold. Other manuscript datasets and theoretical results are outside this release.
