# Statistical Modeling

**Tasnim Ansari | M.S. Bioinformatics & Computational Biology, University of Maryland**

New educational portfolio implementations of statistical inference and regression-tree concepts. 

## Experiment 1: Confidence interval calibration

Compare nominal 95% normal-approximation and percentile-bootstrap intervals for a population mean of 1, using normal (mean 1, SD 1) and exponential (rate 1) samples of size 15 and 60. Each condition uses 200 Monte Carlo datasets, with 500 resamples per bootstrap interval. Outputs include empirical coverage, mean interval width and estimated Monte Carlo standard error of coverage.

The normal interval uses sample SD and the 1.96 multiplier, not a Student-t critical value. The small-sample and skewed-distribution settings illustrate why nominal coverage may differ from actual coverage.

## Experiment 2: Permutation testing

A two-sided difference-in-means permutation test, with 199 random permutations and a plus-one p-value correction, is applied to two independent groups of 20 observations. Both groups have normal errors with SD 1; mean shifts are 0, 0.5 and 1.0. Across 200 simulated datasets per condition, report rejection rates at alpha 0.05 and their Monte Carlo standard errors. The null simulation checks calibration, while alternatives illustrate power. Validity depends on exchangeability under the null.

## Experiment 3: Regression-tree split

A one-dimensional, squared-error-minimizing split is implemented from scratch. On an artificial six-point step-function fixture, the analytical optimum has threshold 0, node means 0 and 5, residual SSE 0 and SSE reduction 37.5. This is a single split, not a full regression tree or a recovered assignment.

## Reproduce

Python 3.12; standard library only.

```bash
python -m unittest discover -s tests -v
python src/inference.py --reps 200 --out results
python src/tree_split.py
```

The workflow runs eight tests and both demonstrations. Outputs are interval_coverage.csv and permutation_rejection.csv. All eight tests and both demonstrations passed in [run 47259795445](https://github.com/VenusQueen/Statistical-Modeling/actions/runs/47259795445).

## Verified simulation results

| Distribution | n | Normal interval coverage | Bootstrap coverage |
|---|---:|---:|---:|
| Normal | 15 | 0.955 | 0.950 |
| Normal | 60 | 0.950 | 0.940 |
| Exponential | 15 | 0.890 | 0.895 |
| Exponential | 60 | 0.955 | 0.945 |

| Mean shift | Permutation rejection rate |
|---|---:|
| 0 | 0.030 |
| 0.5 | 0.310 |
| 1.0 | 0.825 |

The small skewed-sample condition undercovered the nominal 95% target in this simulation. The rejection rate rose with effect size. Monte Carlo uncertainty limits fine comparisons. The regression split returned threshold 0, means 0 and 5, SSE 0 and gain 37.5, matching the analytical fixture. Values are transcribed from the 200-replicate execution, not the three-replicate smoke test.

## Limitations

These are controlled synthetic demonstrations, not biological findings. A fixed seed makes execution reproducible, not definitive. With 200 replicates, Monte Carlo uncertainty can be substantial. Percentile-bootstrap intervals are not universally calibrated; the permutation test requires appropriate exchangeability. 

[Academic portfolio](https://venusqueen.github.io/projects.html#academic-projects)

## Recovered original coursework

[Historical statistical learning and time-series results](docs/recovered_coursework.md) and [saved metrics](reports/historical_coursework_metrics.csv) document original executed coursework. The newly written [portable time-series adaptation](src/course_time_series.py) accepts the original monthly CSV. Install `requirements-time-series.txt` and run `python src/course_time_series.py SMU36935616562440001.csv`. The original input and a fresh execution remain outstanding. The historical results and new inference simulations are distinct.
