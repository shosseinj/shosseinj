"""Nested review lists at multiple capacities, using fictional scores only."""
from pathlib import Path
import csv
import numpy as np

HERE = Path(__file__).resolve().parent
LIMITS = (10, 20, 40)


def panel(seed, n=200):
    rng = np.random.default_rng(seed)
    group = rng.permutation(np.arange(n) < int(n * 0.4))
    need = rng.beta(2, 4, n)
    # A shift and different measurement noise, independent of latent need.
    score = need - 0.07 * group + rng.normal(0, np.where(group, .04, .13))
    return group, need, score


def rank(group, scores, limits=LIMITS, constrained=(), tolerance=.02):
    """Maximise the sum of prefix scores subject to selection-rate gaps."""
    n = len(group)
    if (len(scores) != n or not np.isfinite(scores).all() or group.dtype != bool
            or not 0 < group.sum() < n or not limits or min(limits) < 1
            or max(limits) > n or sorted(set(limits)) != list(limits)
            or not set(constrained).issubset(limits) or tolerance < 0):
        raise ValueError("Check population, cutoffs and tolerance")
    order = np.argsort(-scores, kind="stable")
    a, b = order[group[order]], order[~group[order]]
    sa, sb = [np.r_[0., scores[ids].cumsum()] for ids in (a, b)]
    # Key = count of A at this capacity. Value = objective and optimal path.
    states = {0: (0., ())}
    prev = 0
    for k in limits:
        next_states = {}
        for i in range(max(0, k-len(b)), min(k, len(a))+1):
            if k in constrained and abs(i/len(a)-(k-i)/len(b)) > tolerance+1e-12:
                continue
            feasible = [v for j, v in states.items() if 0 <= i-j <= k-prev]
            if feasible:
                total, path = max(feasible)
                next_states[i] = total + sa[i] + sb[k-i], path + (i,)
        if not next_states:
            raise ValueError(f"No feasible nested list at {k}")
        states, prev = next_states, k
    path = max(states.values())[1]
    result = []
    ia = ib = 0
    for k, i in zip(limits, path):
        block = np.r_[a[ia:i], b[ib:k-i]]
        result.extend(block[np.argsort(-scores[block], kind="stable")])
        ia, ib = i, k-i
    return np.array(result)


def evaluate(seed):
    group, need, scores = panel(seed)
    for policy, cuts in [("Score", ()), ("At 20% only", (40,)), ("All cutoffs", LIMITS)]:
        order = rank(group, scores, constrained=cuts)
        for k in LIMITS:
            ids = order[:k]
            count = group[ids].sum()
            gap = abs(count/group.sum() - (k-count)/(~group).sum())
            # Latent need is available to the simulator alone.
            yield [seed, policy, k//2, 100*gap, need[ids].mean(), scores[ids].mean()]


def run():
    rows = [r for seed in range(250) for r in evaluate(seed)]
    fields = ['seed', 'policy', 'capacity_pct', 'gap_pp', 'mean_need', 'mean_score']
    with (HERE/'trials.csv').open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(fields)
        writer.writerows([*r[:3], *[round(v, 7) for v in r[3:]]] for r in rows)
    with (HERE/'summary.csv').open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(fields[1:]+['over_2pp_rate'])
        for policy in dict.fromkeys(r[1] for r in rows):
            for cut in LIMITS:
                a = np.array([r[3:] for r in rows if r[1:3] == [policy,cut//2]])
                writer.writerow([policy, cut//2, *a.mean(0).round(5),
                                 (a[:,0] > 2 + 1e-8).mean()])


if __name__ == '__main__':
    run()
