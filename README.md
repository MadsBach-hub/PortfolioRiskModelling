# Portfolio Risk Modelling: Tail Risk, Monte Carlo Simulation and Statistical Model Validation

## Project Overview

This project investigates the estimation and validation of financial
portfolio risk, with particular emphasis on Value at Risk (VaR),
Expected Shortfall (ES), and the implications of distributional
assumptions for modelling extreme losses.

The project combines mathematical analysis, Monte Carlo simulation
and empirical financial data to investigate three central questions:

- How do asset dependence and distributional assumptions influence
  portfolio risk?
- How does the statistical uncertainty of risk estimators depend on
  sample size and the underlying return distribution?
- How reliably do different risk models predict extreme portfolio
  losses when evaluated on out-of-sample financial data?

The empirical analysis is based on ten years of daily historical
market data (2016–2025) for an equally weighted portfolio of five
Danish equities: Novo Nordisk, Danske Bank, Vestas, DSV and Carlsberg.

The project is implemented in Python using NumPy, SciPy, pandas,
Matplotlib and yfinance.

## Key Findings

- **Distributional assumptions matter.** For the historical portfolio,
  the fitted Student's t distribution produces a 99% Expected
  Shortfall approximately 30% higher than that of the fitted normal
  distribution.

- **Heavy tails increase estimator uncertainty.** Under equal-variance
  return distributions, Monte Carlo experiments with 10,000 observations
  show that Student's t returns with three degrees of freedom produce
  approximately 2.6 times greater standard deviation in VaR estimation
  and 6.0 times greater standard deviation in ES estimation than
  normal returns.

- **Mathematical theory agrees with numerical experiments.** The
  empirical variability of Monte Carlo VaR estimators closely matches
  the theoretical predictions derived from the asymptotic behaviour
  of sample quantiles.

- **Normality underestimates tail risk.** Across 1,500 out-of-sample
  forecasts, the normal model produces 29 VaR exceedances, compared
  with 15 expected under correct calibration. Historical simulation
  and the Student's t model each produce 21 exceedances.

- **Correct exceedance frequency is not sufficient for model
  validation.** Although historical simulation and the Student's t
  model pass the Kupiec unconditional coverage test at the 5%
  significance level, all three models fail the Christoffersen
  independence test, indicating temporal clustering of extreme losses.
## Methodology

### 1. Portfolio Modelling and Monte Carlo Simulation

- Simulation of asset returns under normal and Student's t
  distributions.
- Generation of correlated asset returns using covariance
  matrices and multivariate distributions.
- Investigation of the relationship between asset correlation,
  diversification and portfolio risk.
- Analytical and Monte Carlo estimation of Value at Risk (VaR)
  and Expected Shortfall (ES).
- Comparison of tail risk under different return distributions
  with identical means and variances.

### 2. Statistical Properties of Risk Estimators

- Repeated Monte Carlo experiments to investigate estimator
  bias, variance and sampling distributions.
- Investigation of estimator uncertainty as a function of
  sample size and distributional tail behaviour.
- Mathematical derivation of the asymptotic normality and
  asymptotic variance of sample quantiles.
- Numerical validation of theoretical predictions for
  the variability of VaR estimators.

### 3. Empirical Financial Risk Modelling

- Retrieval and preprocessing of historical financial data.
- Construction of an equally weighted portfolio and analysis
  of empirical return distributions and asset dependence.
- Maximum likelihood estimation of normal and Student's t
  distribution parameters.
- Distribution diagnostics using descriptive statistics,
  Q-Q plots and the Akaike Information Criterion (AIC).
- Comparison of historical simulation and parametric
  approaches to VaR and ES estimation.

### 4. Statistical Model Validation

- Rolling-window estimation using 1,000 daily observations
  to generate 1,500 out-of-sample, one-day-ahead risk forecasts.
- Implementation of the Kupiec unconditional coverage test.
- Implementation of the Christoffersen independence and
  conditional coverage tests.
- Evaluation of Expected Shortfall forecasts through
  comparisons of predicted and realized tail losses.
- Identification and interpretation of model limitations,
  including tail risk underestimation and exceedance clustering.

## Selected Results

### Estimator Uncertainty and Monte Carlo Convergence

![Estimator variability](figures/estimator_variability.png)

Repeated Monte Carlo experiments demonstrate that estimator
uncertainty increases substantially under heavy-tailed return
distributions, particularly for Expected Shortfall.

For both return distributions, the empirical standard deviation
of the VaR estimator closely follows the theoretical predictions
derived from the asymptotic variance of sample quantiles.

These results illustrate the importance of accounting for
distributional tail behaviour when determining the sample size
required to achieve a desired level of estimation precision.

### Empirical Return Distribution and Model Fit

![Fitted return distributions](figures/fitted_distributions.png)

The historical portfolio returns exhibit negative skewness and
an excess kurtosis of approximately 3.63, indicating departures
from normality.

Maximum likelihood estimation and model comparison favour the
Student's t distribution, with an estimated 4.92 degrees of
freedom and an AIC approximately 232 points lower than that of
the normal distribution.

However, supplementary Q-Q diagnostics reveal limitations in
both models' ability to capture asymmetric tail behaviour.

### Impact of Distributional Assumptions on Risk Estimates

![Risk model comparison](figures/risk_model_comparison.png)

The following 99% daily risk estimates are obtained for a
portfolio valued at DKK 100,000:

| Model | VaR (DKK) | ES (DKK) |
| --- | ---: | ---: |
| Historical simulation | 3,195 | 4,709 |
| Normal distribution | 2,793 | 3,209 |
| Student's t distribution | 3,133 | 4,181 |

The differences are particularly pronounced for Expected
Shortfall, demonstrating the financial implications of
distributional assumptions when estimating extreme loss severity.

### Out-of-Sample Risk Model Validation

![Rolling-window VaR backtesting](figures/var_backtesting.png)

The three risk models are evaluated using 1,500 one-day-ahead
forecasts generated through rolling-window estimation.

| Statistical test | Historical | Normal | Student's t |
| --- | ---: | ---: | ---: |
| Kupiec unconditional coverage | 0.1420 | 0.0013 | 0.1420 |
| Christoffersen independence | 0.0330 | 0.0018 | 0.0330 |
| Christoffersen conditional coverage | 0.0349 | < 0.0001 | 0.0349 |

The table reports p-values for the respective statistical tests.

At the 5% significance level, historical simulation and the
Student's t model are not rejected by the unconditional
coverage test. However, all three models are rejected by the
independence and conditional coverage tests.

The clustering of VaR exceedances indicates that accounting
for heavy-tailed return distributions alone is insufficient
to adequately model the temporal dynamics of financial risk.

## Limitations

- **Distributional symmetry:** Both the normal and Student's t
  distributions are symmetric and therefore cannot fully capture
  the negative skewness observed in historical portfolio returns.

- **Time-varying volatility:** The models do not explicitly
  describe conditional volatility dynamics. The clustering of
  VaR exceedances suggests that rolling-window estimation alone
  does not adequately capture these dynamics.

- **Tail estimation uncertainty:** Extreme quantiles and
  Expected Shortfall are estimated from relatively few tail
  observations, resulting in substantial statistical uncertainty.

- **Expected Shortfall validation:** The evaluation of ES
  forecasts is descriptive rather than based on a formal
  statistical backtesting procedure.

- **Empirical scope:** The historical analysis is restricted
  to a single portfolio, market and observation period, limiting
  the generalizability of the empirical findings.

These limitations highlight the importance of evaluating both
the statistical assumptions underlying risk models and their
performance on out-of-sample data.

## Supplementary Documentation

Further technical and mathematical details are available in:

- [Supplementary Methodology](docs/methodology.md):
  Experimental design, statistical methods, supplementary
  figures and detailed numerical results.

- [Mathematical Derivations](docs/mathematical_derivations.md):
  Analytical risk measures, order statistics, the quantile
  central limit theorem and a proof of asymptotic variance
  convergence.

## Technical Competencies

The project combines competencies across four areas:

- **Mathematics:** Probability theory, order statistics,
  asymptotic analysis, multivariate distributions and
  covariance structures.
- **Statistics:** Monte Carlo methods, maximum likelihood
  estimation, estimator uncertainty, hypothesis testing
  and statistical model validation.
- **Programming:** Python, numerical computation, vectorized
  operations, modular code design, data processing and
  visualization.
- **Financial risk modelling:** Portfolio diversification,
  Value at Risk, Expected Shortfall, historical simulation
  and rolling-window risk forecasting.

## Repository Structure

```text
PortfolioRiskModelling/
├── src/
│   ├── asset_returns.py
│   ├── correlated_returns.py
│   ├── correlation_risk.py
│   ├── normal_vs_student_t.py
│   ├── estimator_variability.py
│   ├── historical_data.py
│   ├── backtest_analysis.py
│   ├── risk_measures.py
│   └── test_risk_measures.py
├── data/
│   └── backtest_results.csv
├── figures/
├── docs/
│   ├── methodology.md
│   └── mathematical_derivations.md
├── requirements.txt
├── .gitignore
└── README.md
```

- `src/`: Simulation, risk estimation and model validation.
- `data/`: Generated out-of-sample risk forecasts and realized losses.
- `figures/`: Visualizations of simulation and empirical results.
- `docs/`: Supplementary methodology and mathematical derivations.

## Reproducing the Results

### Installation

Clone the repository, navigate to the project root and install
the required Python packages:

```bash
pip install -r requirements.txt
```

### Monte Carlo Investigations

Run the following scripts from the project root:

```bash
python src/asset_returns.py
python src/correlated_returns.py
python src/correlation_risk.py
python src/normal_vs_student_t.py
python src/estimator_variability.py
```

### Empirical Financial Analysis

Download historical market data, estimate risk measures and
generate rolling-window forecasts:

```bash
python src/historical_data.py
```

Evaluate the resulting risk forecasts:

```bash
python src/backtest_analysis.py
```

The backtesting analysis can also be run independently using
the included `data/backtest_results.csv` file, without
downloading historical data or recalculating the forecasts.

### Reproducibility

Monte Carlo experiments use fixed random seeds. Historical
market data are retrieved through yfinance, and minor numerical
differences may arise if the underlying data provider revises
historical adjusted prices.