# Recovered statistical learning and time-series coursework

Historical executed notebook outputs recovered from the school Colab archive. These analyses are separate from the newly implemented synthetic inference simulations. No original prompts, starter notebooks, personal IDs or private Drive paths are republished.

## Regression trees and ensembles

The notebook generated synthetic regression data using make_regression (400 samples, 10 features, noise=0.1, seed 42) and split 280 training / 120 test observations. It did not actually use Carseats.csv. With model seed 42, the saved held-out MSE was 9698.788657621953 for a single regression tree, 5898.868863427924 for bagging and 4866.640683929776 for random forest. These are teaching-data results, not biological evidence. Testing several max_features values on the same test set is exploratory, not an independent tuning evaluation. The XGBoost cell is not counted as a verified benchmark.

## Polynomial regression

A synthetic cubic signal with additive normal noise (100 samples, seed 123, 80/20 split) was fitted using the normal equations. Historical test MSE values for degrees 2, 3, 4 and 10 were 231.93, 122.18, 128.57 and 157.83. Training MSE decreased from 256.22 to 76.88 as degree increased. This illustrates overfitting in this particular split. Selecting the best degree using test error would invalidate that split as an independent evaluation. Numerically stable least squares is preferable to explicit inversion of the normal equations.

## Time-series analysis

The notebook used employment series SMU36935616562440001 from a local CSV. It plotted the series, highlighted March 2020 through December 2021, examined autocorrelation and partial autocorrelation, and performed STL decomposition with period 12. The saved Augmented Dickey-Fuller (ADF) test results were:

| Transformation | ADF statistic | p-value |
|---|---:|---:|
| Original | 0.307253200581767 | 0.9776748225226093 |
| Seasonal difference (12) | -3.710121097523917 | 0.003973023269176169 |
| First difference (1) | -4.851120188216838 | 0.00004337640139941234 |

The original series did not reject the unit-root null; each separate differencing operation rejected it at 0.05. This does not prove stationarity, and the tests were performed on separate transformations, not sequential combined differencing. No forecasting accuracy was established. Data vintage and exact package versions are not recovered. The portable companion requires the original input CSV and has not been rerun on it.

## Additional regression coursework

The archive also contains OLS exercises on Auto and Carseats and Lasso/Ridge analyses on Boston data. These are non-biomedical teaching datasets. The original notebook files remain private. No results are interpreted as evidence for clinical or biological prediction.
