# Hospital bed flow | Capacity versus turnover

**Would two extra beds change the tail of the waiting-time distribution more than a faster turnaround?** Across 100 paired simulations, mean trial P90 wait fell from 18.72 to 8.66 hours with two more beds. Shortening turnaround from three hours to one gave 13.29 hours.

![Results](results.svg)

Each trial uses identical arrivals and stays across scenarios. A min-heap tracks when each bed becomes free. The model starts empty, excludes the first seven days from measurement and follows 30 days of arrivals through admission. The [trial log](trials.csv) includes the share waiting over four hours. The P05 and P95 savings are empirical percentiles of paired differences.

**Synthetic scenario.** A Poisson arrival process at 0.43 per hour, gamma stays with shape 2 and scale 24 hours, 24 beds and a first-come queue. This deliberately omits urgency, staffing constraints and transfers. Validate against local timestamps and cost both options before considering any operational change. No patient recommendations.

## Reproduce

Use Python 3.12 in a clean virtual environment. Run from the repository root.

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python report.py
```

Fixtures are generated locally from fixed random seeds. [Full results](scores.csv) and the chart are regenerated on each run. Run on a clean checkout to preserve previous results.
