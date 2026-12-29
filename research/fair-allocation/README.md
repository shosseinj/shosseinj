# Does a fair shortlist stay fair when capacity shrinks?

Suppose a reviewer normally has time for 40 of 200 requests. On a busy day, only the first ten get reviewed. Matching group selection rates at 40 places left an average **5.32 percentage point** gap at ten places in this experiment.

![Mean selection-rate gaps for a score ranking, a single constraint and simultaneous constraints.](comparison.svg)

[Solver](allocation.py) · [250 paired panels](trials.csv) · [Summary](summary.csv) · [Exactness checks](test_allocation.py)

## Setup

Each fictional panel has two groups of 80 and 120 requests. Each request draws latent need from the same beta distribution. One group receives scores with a downward shift of 0.07 and noise standard deviation 0.04. The other receives zero shift and noise standard deviation 0.13. Only the simulator observes need. This is a stylised allocation experiment with no patient records or clinical decisions.

Allocate a single ordered list with nested prefixes of 10, 20 and 40. Compare the score ranking with a constraint at 40 only and with constraints at all three capacities. At each constrained prefix, the absolute difference in within-group selection rates must be at most two percentage points.

## Derivation

Sort scores separately in each group. For a fixed number of slots in each group, exchanging a selected item with a higher-scoring omitted item of that group cannot reduce the objective. Prefix sums A and B therefore give the best cumulative score for each feasible pair of counts.

Let F(k,i) be the largest sum of shortlist scores up to capacity k, using i slots for group A at k. If h is the previous capacity, the recurrence is

```text
F(k,i) = A(i) + B(k-i) + max F(h,j)
                         0 ≤ i-j ≤ k-h
```

Start at F(0,0) = 0. Drop unreachable or infeasible states. The transition prevents either group losing previously assigned slots as the list grows. The stored count path reconstructs a nested ranking. The objective weights each capacity equally, so earlier placements contribute more. A brute-force test checks the optimum on a small instance.

## Results and limitations

| Capacity | Score ranking gap | Constraint at 20% only | Joint constraints |
| --- | ---: | ---: | ---: |
| 5% | 5.32 pp | 5.32 pp | 0.00 pp |
| 10% | 8.09 pp | 8.09 pp | 0.00 pp |
| 20% | 11.77 pp | 0.00 pp | 0.00 pp |

The zeroes follow from the chosen counts. At these capacities proportional representation is exact, and moving one slot changes the gap by 2.083 percentage points, more than the tolerance. Other group sizes may make this rule infeasible.

At 5% capacity, applying all constraints reduced the mean selected score from 0.765 to 0.744 and increased simulated mean need from 0.659 to 0.679. Which way need moves depends on the assumed score bias. Selection parity alone cannot establish equitable outcomes.

The idea to compare several thresholds comes from the conclusion of [Carrizosa, Halskov and Romero Morales, On Fair Lasso Regression](https://doi.org/10.1007/s10288-025-00610-1). This experiment optimises a ranking with fixed scores. It is an independent example, with no model fitting or claim of reproducing their regression results.

## Reproduce

Python 3.12. The solver and tests require only NumPy. The optional plot uses pandas and Matplotlib.

```bash
python -m pip install -r requirements.txt
python -m unittest -v
python allocation.py
python plot.py
```
