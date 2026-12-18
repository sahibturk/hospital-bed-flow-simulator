"""Paired discrete event simulation. Times in hours, FIFO admissions."""
import heapq
import random
import pandas as pd


def stream(seed):
    rng = random.Random(seed)
    t = 0
    while True:
        t += rng.expovariate(0.43)
        if t >= 37 * 24:
            return
        yield t, rng.gammavariate(2, 24)


def replay(events, beds, turnaround):
    if beds < 1 or turnaround < 0:
        raise ValueError('Invalid capacity')
    free = [0.] * beds
    previous = 0
    for arrival, stay in events:
        if arrival < previous or stay <= 0:
            raise ValueError('Invalid event order or stay')
        previous = arrival
        start = max(arrival, heapq.heappop(free))
        heapq.heappush(free, start + stay + turnaround)
        yield arrival, start - arrival


def run():
    rows = []
    for seed in range(100):
        events = list(stream(seed))
        for scenario, beds, turnaround in [('Current', 24, 3), ('Two extra beds', 26, 3),
                                            ('Faster turnover', 24, 1)]:
            waits = pd.Series([w for t, w in replay(events, beds, turnaround) if t >= 168])
            rows.append([seed, scenario, len(waits), waits.quantile(.9), (waits > 4).mean()])
    trials = pd.DataFrame(rows, columns=['seed','scenario','arrivals','p90_hours','over_four'])
    trials.to_csv('trials.csv', index=False, float_format='%.5f')
    wide = trials.pivot(index='seed', columns='scenario', values='p90_hours')
    delta = wide.rsub(wide.Current, axis=0)
    return pd.DataFrame({'mean_p90_hours':wide.mean(), 'mean_hours_saved':delta.mean(),
                         'p05_saving':delta.quantile(.05), 'p95_saving':delta.quantile(.95),
                         'mean_share_over_4h':trials.groupby('scenario').over_four.mean()})
