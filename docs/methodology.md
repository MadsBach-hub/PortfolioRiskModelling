# Supplementary Methodology

This document provides additional details on the experimental
design, statistical methodology and numerical investigations
underlying the project.

Mathematical definitions and theoretical derivations are presented
separately in [Mathematical Derivations](mathematical_derivations.md).

## 1. Portfolio Construction and Asset Dependence

The initial investigations establish a framework for modelling
portfolio risk through progressively more complex simulations.

Starting with a single asset under normally distributed returns,
the framework is extended to a two-asset portfolio with correlated
returns generated from a multivariate normal distribution.

The empirical portfolio mean and variance obtained through
simulation are compared with their analytical counterparts,
providing a numerical consistency check of the implementation.

### Correlation and Diversification

The relationship between asset dependence and portfolio risk
is investigated by varying the correlation coefficient between
two assets while keeping their marginal distribution parameters
and portfolio weights fixed.

![Correlation and portfolio risk](../figures/correlation_risk.png)

Both Value at Risk and Expected Shortfall increase with the
correlation coefficient, illustrating the risk-reducing effect
of diversification.

Perfect negative correlation does not necessarily eliminate
portfolio risk, since the individual asset contributions to
portfolio volatility need not have equal magnitudes.

## 2. Distributional Assumptions and Tail Risk

To isolate the effect of distributional tail behaviour on risk
estimates, normal and Student's t return distributions are
constructed with identical means and variances.

The experimental parameters are:

| Parameter | Value |
| --- | ---: |
| Initial portfolio value | 10,000 monetary units |
| Expected daily return | 0.03% |
| Daily return standard deviation | 1.5% |
| Confidence level | 99% |
| Monte Carlo sample size | 100,000 |
| Student's t degrees of freedom | 3, 5, 10, 30 |
| Random seed | 42 |

The scale parameter of each Student's t distribution is adjusted
to ensure that its variance equals that of the normal distribution.

This allows differences in estimated risk to be attributed to
differences in distributional shape rather than volatility.

![Normal and Student's t loss densities](../figures/normal_vs_student_t.png)

### Analytical and Monte Carlo Risk Estimates

| Distribution | Analytical VaR | Monte Carlo VaR | Analytical ES | Monte Carlo ES |
| --- | ---: | ---: | ---: | ---: |
| Normal | 345.95 | 348.53 | 396.78 | 400.13 |
| Student's t (df = 3) | 390.24 | 386.26 | 603.48 | 605.69 |
| Student's t (df = 5) | 387.97 | 390.31 | 514.33 | 519.18 |
| Student's t (df = 10) | 367.80 | 364.37 | 448.23 | 439.96 |
| Student's t (df = 30) | 353.09 | 349.38 | 412.27 | 409.63 |

The Monte Carlo estimates are consistent with the corresponding
analytical risk measures.

The differences between the distributions are particularly
pronounced for Expected Shortfall, which accounts for the
severity of losses beyond the VaR threshold.

As the degrees of freedom increase, the Student's t distribution
approaches the normal distribution, and the corresponding
risk measures converge towards those of the normal model.


3. Monte Carlo Experimental Design and Estimator Uncertainty
This section provides the experimental details behind one of our more mathematically interesting investigations.
## 3. Monte Carlo Experimental Design and Estimator Uncertainty

Individual Monte Carlo estimates are subject to sampling
variability. To investigate this uncertainty, independent
Monte Carlo experiments are repeated under both normal and
variance-normalized Student's t return distributions.

The initial repeated-simulation experiment uses:

| Parameter | Value |
| --- | ---: |
| Number of independent experiments (M) | 500 |
| Observations per experiment (N) | 10,000 |
| Student's t degrees of freedom | 3 |
| Confidence level | 99% |

The remaining distributional and portfolio parameters are
unchanged from the preceding investigation.

For each experiment, empirical VaR and ES estimates are
calculated. The resulting samples of risk estimates are
used to investigate estimator bias, variance and sampling
distributions.

### Estimator Properties

| Estimator | Analytical value | Empirical mean | Estimated bias | Empirical SD |
| --- | ---: | ---: | ---: | ---: |
| Normal VaR | 345.95 | 345.83 | -0.12 | 5.47 |
| Normal ES | 396.78 | 396.44 | -0.34 | 6.95 |
| Student's t VaR | 390.24 | 389.91 | -0.32 | 13.96 |
| Student's t ES | 603.48 | 602.78 | -0.70 | 41.87 |

The estimated biases are small relative to the Monte Carlo
standard errors of the estimated means and do not provide
strong evidence of systematic estimator bias.

The differences in estimator variability are considerably
more pronounced. Despite identical underlying return
variances, the heavy-tailed distribution produces substantially
greater uncertainty in both risk estimators.

### Sampling Distributions and Theoretical Validation

![VaR sampling distributions](../figures/var_sampling_distributions.png)

The empirical sampling distributions of the VaR estimators
are compared with normal approximations derived from the
asymptotic distribution of sample quantiles.

| Return distribution | Empirical VaR SD | Theoretical VaR SD |
| --- | ---: | ---: |
| Normal | 5.47 | 5.60 |
| Student's t | 13.96 | 14.53 |

The agreement between theoretical and empirical standard
deviations provides numerical support for the asymptotic
variance formula.

The mathematical justification is presented in
[Mathematical Derivations](mathematical_derivations.md).

### Dependence on Sample Size

The repeated-simulation experiment is extended to sample sizes
of 100, 500, 1,000, 5,000, 10,000 and 50,000 observations.

![Estimator variability](../figures/estimator_variability.png)

The empirical VaR standard deviations approach the theoretical
predictions as sample size increases. The empirical ES standard
deviations also exhibit approximately inverse-square-root
scaling with sample size.

Based on the observed estimator variability and this scaling
relationship, achieving the same absolute estimation precision
under Student's t returns as under normal returns requires
approximately:

- 6.5 times as many observations for VaR estimation.
- 36.3 times as many observations for ES estimation.

These ratios are specific to the distributions and parameters
considered in this experiment and should not be interpreted
as universal properties of heavy-tailed distributions.

## 4. Historical Data and Distribution Fitting

### Data and Portfolio Construction

Historical adjusted daily closing prices are retrieved through
yfinance for five Danish equities:

| Company | Ticker | Portfolio weight |
| --- | --- | ---: |
| Novo Nordisk | NOVO-B.CO | 20% |
| Danske Bank | DANSKE.CO | 20% |
| Vestas | VWS.CO | 20% |
| DSV | DSV.CO | 20% |
| Carlsberg | CARL-B.CO | 20% |

The historical analysis covers the period 2016–2025 and
contains 2,501 price observations, yielding 2,500 daily
return observations.

Simple daily returns are calculated from consecutive adjusted
closing prices. Portfolio returns are constructed as weighted
sums of individual asset returns, assuming constant portfolio
weights.

The initial portfolio value is DKK 100,000, and all subsequent
risk estimates are calculated at the 99% confidence level.

### Empirical Asset Dependence

![Correlation heatmap](../figures/correlation_heatmap.png)

All pairwise empirical asset correlations are positive,
ranging approximately from 0.156 to 0.341.

The portfolio variance calculated directly from the portfolio
return series is compared with the variance obtained through
the empirical covariance matrix, providing a consistency
check of the portfolio construction.

### Empirical Distribution Properties

| Statistic | Value |
| --- | ---: |
| Mean daily return | 0.0575% |
| Daily standard deviation | 1.2257% |
| Minimum daily return | -7.9734% |
| Maximum daily return | 5.8648% |
| Skewness | -0.4589 |
| Excess kurtosis | 3.6340 |

The negative skewness and positive excess kurtosis motivate
the investigation of alternatives to the normal distribution.

### Maximum Likelihood Estimation and Model Selection

Normal and Student's t distributions are fitted to the
historical portfolio returns using maximum likelihood
estimation.

| Parameter | Normal | Student's t |
| --- | ---: | ---: |
| Location | 0.000575 | 0.000721 |
| Scale | 0.012255 | 0.009460 |
| Degrees of freedom | — | 4.9214 |
| Maximized log-likelihood | 7457.1967 | 7574.2338 |
| AIC | -14910.3934 | -15142.4676 |

The Akaike Information Criterion accounts for differences
in model complexity by penalizing the number of estimated
parameters.

Despite having an additional parameter, the Student's t
distribution achieves a substantially lower AIC, indicating
a better relative fit to the historical return data.

The scale parameter of the Student's t distribution should
not be interpreted directly as its standard deviation.

### Quantile Diagnostics

![Q-Q plots](../figures/qq_plots.png)

The Q-Q plots provide a complementary assessment of model
fit by comparing theoretical and observed quantiles.

The Student's t distribution captures the empirical
distribution more accurately overall than the normal
distribution.

However, deviations remain in the extreme tails. In
particular, the fitted Student's t distribution
underestimates the magnitude of the most extreme negative
returns while overestimating the magnitude of the most
extreme positive returns.

This illustrates a limitation of symmetric distributions
when modelling negatively skewed financial returns.

## 5. Rolling-Window Risk Forecasting

The empirical risk models are evaluated through a
rolling-window forecasting procedure.

### Forecasting Configuration

| Parameter | Value |
| --- | ---: |
| Total return observations | 2,500 |
| Estimation window | 1,000 observations |
| Out-of-sample forecasts | 1,500 |
| Forecast horizon | One trading day |
| Confidence level | 99% |
| Portfolio value | DKK 100,000 |
| Evaluation period | 2020–2025 |

For each forecast date, only the preceding 1,000 return
observations are used for estimation.

Three approaches to risk forecasting are considered:

- **Historical simulation:** VaR and ES are estimated directly
  from the empirical loss distribution within the estimation
  window.
- **Normal model:** Distribution parameters are re-estimated
  through maximum likelihood, and analytical risk measures
  are calculated.
- **Student's t model:** Location, scale and degrees of freedom
  are re-estimated through maximum likelihood, and analytical
  risk measures are calculated.

Each forecast is subsequently compared with the realized
portfolio loss on the following trading day.

The estimation window is then advanced by one observation,
and the procedure is repeated.

### Avoiding Look-Ahead Bias

The realized return associated with each forecast is excluded
from its corresponding estimation window.

Consequently, model parameters and risk forecasts are based
exclusively on information available before the realization
of the forecasted loss.

### Implementation and Consistency Checks

The generated forecasts and realized losses are stored in
a pandas DataFrame and exported to
[data/backtest_results.csv](../data/backtest_results.csv).

The implementation verifies that:

- The expected number of forecasts is generated.
- No forecast values are missing.
- All forecast values are finite.
- Expected Shortfall is greater than or equal to Value at Risk
  for every model and forecast date.

Separating forecast generation from statistical backtesting
allows the validation procedures to be executed independently,
without repeating the computationally more expensive
rolling-window parameter estimation.

## 6. Statistical Backtesting and Expected Shortfall Evaluation

### VaR Exceedance Analysis

A VaR exceedance occurs when the realized portfolio loss
is greater than the corresponding VaR forecast.

Under a correctly calibrated 99% VaR model, the expected
exceedance probability is 1%.

| Model | Expected exceedances | Observed exceedances | Observed rate |
| --- | ---: | ---: | ---: |
| Historical simulation | 15 | 21 | 1.400% |
| Normal | 15 | 29 | 1.933% |
| Student's t | 15 | 21 | 1.400% |

The normal model exhibits the largest discrepancy between
the expected and observed exceedance frequencies.

### Kupiec Unconditional Coverage Test

The Kupiec test evaluates whether the observed exceedance
frequency is consistent with the nominal exceedance
probability.

The test is implemented as a likelihood ratio test,
comparing the likelihood under the specified exceedance
probability with the maximized likelihood obtained using
the empirical exceedance frequency.

| Model | LR statistic | p-value | Reject at 5% |
| --- | ---: | ---: | --- |
| Historical simulation | 2.1561 | 0.1420 | No |
| Normal | 10.3686 | 0.0013 | Yes |
| Student's t | 2.1561 | 0.1420 | No |

The normal model is rejected, providing statistical evidence
of inadequate unconditional coverage.

### Christoffersen Independence Test

Correct unconditional coverage does not guarantee that
exceedances occur independently over time.

The Christoffersen independence test investigates whether
the probability of an exceedance depends on whether an
exceedance occurred on the preceding trading day.

The test compares an independent Bernoulli model with a
first-order Markov model for the exceedance indicators.

| Model | P(Exceedance given no previous exceedance) | P(Exceedance given previous exceedance) |
| --- | ---: | ---: |
| Historical simulation | 1.2855% | 9.5238% |
| Normal | 1.7007% | 13.7931% |
| Student's t | 1.2855% | 9.5238% |

For all three models, the estimated probability of an
exceedance is substantially higher immediately following
another exceedance.

| Model | LR statistic | p-value | Reject at 5% |
| --- | ---: | ---: | --- |
| Historical simulation | 4.5461 | 0.0330 | Yes |
| Normal | 9.7117 | 0.0018 | Yes |
| Student's t | 4.5461 | 0.0330 | Yes |

The results provide evidence of temporal dependence in
the exceedance indicators, consistent with the clustering
observed in the rolling-window backtesting figure.

### Christoffersen Conditional Coverage Test

The conditional coverage test jointly evaluates
unconditional coverage and first-order independence.

Its likelihood ratio statistic is obtained by adding
the unconditional coverage and independence statistics.

| Model | LR statistic | p-value | Reject at 5% |
| --- | ---: | ---: | --- |
| Historical simulation | 6.7103 | 0.0349 | Yes |
| Normal | 20.0994 | < 0.0001 | Yes |
| Student's t | 6.7103 | 0.0349 | Yes |

All three models are rejected at the 5% significance level.

Although incorporating heavier tails improves unconditional
coverage relative to the normal model, it does not resolve
the temporal dependence of exceedances.

The reported likelihood ratio test p-values rely on
asymptotic chi-squared approximations. The relatively small
number of observed exceedances should be considered when
interpreting the results.

### Expected Shortfall Evaluation

Expected Shortfall forecasts are evaluated descriptively
by comparing predicted and realized loss severity on days
when the corresponding VaR threshold is exceeded.

![Expected Shortfall evaluation](../figures/es_evaluation.png)

| Model | Mean predicted ES (DKK) | Mean realized tail loss (DKK) | Mean residual (DKK) | Realized / Predicted |
| --- | ---: | ---: | ---: | ---: |
| Historical simulation | 4124.97 | 4573.50 | 448.54 | 1.109 |
| Normal | 3008.31 | 4099.29 | 1090.99 | 1.363 |
| Student's t | 3830.87 | 4543.12 | 712.25 | 1.186 |

All three models underestimate average realized tail
severity on their respective exceedance days.

The discrepancy is most pronounced for the normal model,
for which the average realized tail loss is approximately
36% higher than the average predicted Expected Shortfall.

These comparisons are conditional on model-specific VaR
exceedances. Different models may therefore be evaluated
on different sets of observations.

The results constitute a descriptive assessment of tail
severity rather than a formal statistical test of
Expected Shortfall calibration.