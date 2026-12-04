# Statistical Modeling

**Tasnim Ansari | M.S. Bioinformatics & Computational Biology, University of Maryland**

New educational portfolio implementations of statistical inference and regression-tree concepts. The tree example is inspired by graduate machine learning training (BIOI603); original graded coursework was not available for verification. All datasets here are synthetic. No unpublished laboratory data are included.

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

The workflow runs eight tests and both demonstrations. Outputs are interval_coverage.csv and permutation_rejection.csv. Numerical simulation results remain unverified until execution is checked.

## Limitations

These are controlled synthetic demonstrations, not biological findings. A fixed seed makes execution reproducible, not definitive. With 200 replicates, Monte Carlo uncertainty can be substantial. Percentile-bootstrap intervals are not universally calibrated; the permutation test requires appropriate exchangeability. No original coursework answers or instructor-provided materials are redistributed.

[Academic portfolio](https://venusqueen.github.io/projects.html#academic-projects)
