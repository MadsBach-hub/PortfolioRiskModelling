import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf
from scipy.stats import norm, t
from risk_measures import empirical_risk, normal_risk, student_risk
from pathlib import Path

# Project directories
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
FIGURES_DIR = PROJECT_ROOT / "figures"

# Portfolio parameters
V0 = 100_000  # Portfolio value in DKK
alpha = 0.99

tickers = [
    "NOVO-B.CO",
    "DANSKE.CO",
    "VWS.CO",
    "DSV.CO",
    "CARL-B.CO"
]

weights = np.array([0.2, 0.2, 0.2, 0.2, 0.2])

# Historical data period
start_date = "2016-01-01"
end_date = "2026-01-01"

# Download historical adjusted prices
data = yf.download(
    tickers,
    start=start_date,
    end=end_date,
    auto_adjust=True,
    threads=False
)

prices = data["Close"]

# Ensure consistent column ordering
prices = prices[tickers]

print(prices.head())
print(prices.tail())
print(prices.shape)
print("\nMissing observations per company:")
print(prices.isna().sum())

# Calculate daily asset returns
returns = prices.pct_change(fill_method=None)

#The first row will contain NaN for every
#company because there is no preceding
#price observation. We can remove this row using:

returns = returns.dropna()

print("\nDaily returns after removing missing values:")
print(returns.head())
print(returns.shape)

#Statistical properties
print("\nDescriptive statistics:")
print(returns.describe())

#Identify dates on which extreme returns occurred
print("\nDates of minimum daily returns:")
print(returns.idxmin())

print("\nDates of maximum daily returns:")
print(returns.idxmax())

# Calculate the correlation matrix
correlation_matrix = returns.corr()

print("\nCorrelation matrix:")
print(correlation_matrix.round(3))

#Correlation heatmap
company_names = [
    "Novo Nordisk",
    "Danske Bank",
    "Vestas",
    "DSV",
    "Carlsberg"
]

fig, ax = plt.subplots(figsize=(8, 6))

im = ax.imshow(
    correlation_matrix,
    cmap="Blues",
    vmin=0,
    vmax=1
)

ax.set_xticks(range(len(company_names)))
ax.set_yticks(range(len(company_names)))

ax.set_xticklabels(company_names, rotation=45, ha="right")
ax.set_yticklabels(company_names)

for i in range(len(company_names)):
    for j in range(len(company_names)):
        value = correlation_matrix.iloc[i, j]

        ax.text(
            j, i,
            f"{value:.3f}",
            ha="center",
            va="center",
            color="white" if value > 0.6 else "black"
        )

fig.colorbar(im, ax=ax, label="Correlation")

ax.set_title("Correlation of Daily Asset Returns (2016–2025)")

plt.tight_layout()
plt.savefig(
    FIGURES_DIR / "correlation_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

# Calculate daily portfolio returns
portfolio_returns = returns @ weights

print("\nDaily portfolio returns:")
print(portfolio_returns.head())

print("\nPortfolio descriptive statistics:")
print(portfolio_returns.describe())

# Calculate the empirical covariance matrix
covariance_matrix = returns.cov()

# Calculate portfolio variance in two ways (sanity check)
portfolio_variance_direct = portfolio_returns.var()

portfolio_variance_cov = weights @ covariance_matrix @ weights

print("\nPortfolio variance comparison:")
print(f"Direct calculation:    {portfolio_variance_direct:.10f}")
print(f"Covariance calculation: {portfolio_variance_cov:.10f}")

print("\nVariance calculations agree:")
print(np.isclose(portfolio_variance_direct, portfolio_variance_cov))

#Investigating the empirical distribution
# Estimate portfolio return parameters
mu_empirical = portfolio_returns.mean()
sigma_empirical = portfolio_returns.std()

# Construct the normal density
x = np.linspace(
    portfolio_returns.min(),
    portfolio_returns.max(),
    1000
)

normal_density = norm.pdf(
    x,
    loc=mu_empirical,
    scale=sigma_empirical
)

# Plot empirical and normal distributions
fig, ax = plt.subplots(figsize=(10, 6))

ax.hist(
    portfolio_returns,
    bins=60,
    density=True,
    alpha=0.6,
    label="Historical returns"
)

ax.plot(
    x,
    normal_density,
    linewidth=2,
    label="Normal distribution"
)

ax.set_xlabel("Daily portfolio return")
ax.set_ylabel("Probability density")
ax.set_title("Empirical Distribution of Daily Portfolio Returns")

ax.legend()
ax.grid(alpha=0.3)

plt.tight_layout()
plt.show()

# Higher-order descriptive statistics
skewness = portfolio_returns.skew()
excess_kurtosis = portfolio_returns.kurt()

print("\nPortfolio distribution statistics:")
print(f"Skewness:        {skewness:.4f}")
print(f"Excess kurtosis: {excess_kurtosis:.4f}")

# Maximum likelihood estimation
mu_normal, sigma_normal = norm.fit(portfolio_returns)

nu_student, loc_student, scale_student = t.fit(
    portfolio_returns
)

print("\nFitted normal distribution:")
print(f"Mean:               {mu_normal:.6f}")
print(f"Standard deviation: {sigma_normal:.6f}")

print("\nFitted Student's t distribution:")
print(f"Degrees of freedom: {nu_student:.4f}")
print(f"Location:           {loc_student:.6f}")
print(f"Scale:              {scale_student:.6f}")

# Calculate fitted probability densities
normal_density = norm.pdf(
    x,
    loc=mu_normal,
    scale=sigma_normal
)

student_density = t.pdf(
    x,
    df=nu_student,
    loc=loc_student,
    scale=scale_student
)

# Compare fitted distributions
fig, ax = plt.subplots(figsize=(10, 6))

ax.hist(
    portfolio_returns,
    bins=60,
    density=True,
    alpha=0.6,
    label="Historical returns"
)

ax.plot(
    x,
    normal_density,
    linewidth=2,
    label="Fitted normal distribution"
)

ax.plot(
    x,
    student_density,
    linewidth=2,
    label="Fitted Student's t distribution"
)

ax.set_xlabel("Daily portfolio return")
ax.set_ylabel("Probability density")
ax.set_title("Comparison of Fitted Return Distributions")

ax.legend()
ax.grid(alpha=0.3)

plt.tight_layout()
plt.savefig(
    FIGURES_DIR / "fitted_distributions.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

# Calculate maximized log-likelihoods
loglik_normal = np.sum(
    norm.logpdf(
        portfolio_returns,
        loc=mu_normal,
        scale=sigma_normal
    )
)

loglik_student = np.sum(
    t.logpdf(
        portfolio_returns,
        df=nu_student,
        loc=loc_student,
        scale=scale_student
    )
)

print("\nLog-likelihood comparison:")
print(f"Normal:      {loglik_normal:.4f}")
print(f"Student's t: {loglik_student:.4f}")

# Akaike Information Criterion
k_normal = 2
k_student = 3

aic_normal = 2 * k_normal - 2 * loglik_normal
aic_student = 2 * k_student - 2 * loglik_student

print("\nAIC comparison:")
print(f"Normal:      {aic_normal:.4f}")
print(f"Student's t: {aic_student:.4f}")

print(f"\nAIC difference: {aic_normal - aic_student:.4f}")

#Our final distribution diagnostic: Q-Q plots
# Construct empirical quantiles
sorted_returns = np.sort(portfolio_returns)
n = len(sorted_returns)

probabilities = (np.arange(1, n + 1) - 0.5) / n

# Calculate theoretical quantiles
normal_quantiles = norm.ppf(
    probabilities,
    loc=mu_normal,
    scale=sigma_normal
)

student_quantiles = t.ppf(
    probabilities,
    df=nu_student,
    loc=loc_student,
    scale=scale_student
)

#Constructing figures
# Construct Q-Q plots
fig, axes = plt.subplots(1, 2, figsize=(12, 6))

models = [
    ("Normal", normal_quantiles),
    ("Student's t", student_quantiles)
]

lower = min(
    sorted_returns.min(),
    normal_quantiles.min(),
    student_quantiles.min()
)

upper = max(
    sorted_returns.max(),
    normal_quantiles.max(),
    student_quantiles.max()
)

for ax, (name, theoretical_quantiles) in zip(axes, models):

    ax.scatter(
        theoretical_quantiles,
        sorted_returns,
        s=10,
        alpha=0.6
    )

    ax.plot(
        [lower, upper],
        [lower, upper],
        linestyle="--",
        color="black",
        label="Identity line"
    )

    ax.set_xlim(lower, upper)
    ax.set_ylim(lower, upper)
    ax.set_aspect("equal")

    ax.set_xlabel("Theoretical quantiles")
    ax.set_ylabel("Observed quantiles")
    ax.set_title(f"Q-Q Plot: {name}")

    ax.legend()
    ax.grid(alpha=0.3)

plt.tight_layout()
plt.savefig(
    FIGURES_DIR / "qq_plots.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

# Financial risk estimation - VaR and ES
# Convert historical portfolio returns into monetary losses
historical_losses = -V0 * portfolio_returns

# Historical Value at Risk and Expected Shortfall
var_historical, es_historical = empirical_risk(
    historical_losses, alpha
)

print("\nHistorical risk estimates:")
print(f"VaR: {var_historical:.2f} DKK")
print(f"ES:  {es_historical:.2f} DKK")


var_normal, es_normal = normal_risk(
    V0, mu_normal, sigma_normal, alpha
)

var_student, es_student = student_risk(
    V0,
    nu_student,
    loc_student,
    scale_student,
    alpha
)

# Compare the three risk models
risk_comparison = pd.DataFrame({
    "Model": [
        "Historical",
        "Normal",
        "Student's t"
    ],
    "VaR (DKK)": [
        var_historical,
        var_normal,
        var_student
    ],
    "ES (DKK)": [
        es_historical,
        es_normal,
        es_student
    ]
})

risk_comparison = risk_comparison.set_index("Model")

print("\nRisk model comparison:")
print(risk_comparison.round(2))

# Visualize risk model comparison
ax = risk_comparison.plot(
    kind="bar",
    figsize=(9, 6),
    width=0.7,
    rot=0
)

ax.set_title("Comparison of 99% Daily Risk Estimates")
ax.set_xlabel("Risk model")
ax.set_ylabel("Loss (DKK)")

for container in ax.containers:
    ax.bar_label(
        container,
        fmt="%.0f",
        padding=3
    )

ax.set_ylim(
    0,
    risk_comparison.to_numpy().max() * 1.15
)

ax.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig(
    FIGURES_DIR / "risk_model_comparison.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

# Backtesting configuration
window_size = 1000
n_observations = len(portfolio_returns)
n_forecasts = n_observations - window_size

print("\nBacktesting configuration:")
print(f"Estimation window: {window_size}")
print(f"Number of forecasts: {n_forecasts}")
print(f"Confidence level: {alpha}")

# Initialize arrays for risk forecasts
backtest_var_historical = np.empty(n_forecasts)
backtest_es_historical = np.empty(n_forecasts)

backtest_var_normal = np.empty(n_forecasts)
backtest_es_normal = np.empty(n_forecasts)

backtest_var_student = np.empty(n_forecasts)
backtest_es_student = np.empty(n_forecasts)

# Rolling-window backtesting
for i in range(n_forecasts):

    # Construct estimation window
    estimation_returns = portfolio_returns.iloc[
        i:i + window_size
    ]

    # Historical simulation
    estimation_losses = -V0 * estimation_returns

    backtest_var_historical[i], backtest_es_historical[i] = (
        empirical_risk(estimation_losses, alpha)
    )

    # Fit normal distribution
    mu_fit, sigma_fit = norm.fit(estimation_returns)

    backtest_var_normal[i], backtest_es_normal[i] = (
        normal_risk(V0, mu_fit, sigma_fit, alpha)
    )

    # Fit Student's t distribution
    nu_fit, loc_fit, scale_fit = t.fit(estimation_returns)

    # Check that Expected Shortfall is finite
    if nu_fit <= 1:
        raise ValueError(
            f"Expected Shortfall is not finite in window {i}"
        )

    backtest_var_student[i], backtest_es_student[i] = (
        student_risk(
            V0, nu_fit, loc_fit, scale_fit, alpha
        )
    )

    # Print progress
    if (i + 1) % 100 == 0:
        print(f"Completed {i + 1}/{n_forecasts} forecasts")

# Extract forecast dates and realized losses
forecast_dates = portfolio_returns.index[window_size:]

realized_losses = -V0 * portfolio_returns.iloc[window_size:]

# Construct backtesting DataFrame
backtest_results = pd.DataFrame({
    "Realized Loss": realized_losses.to_numpy(),
    "Historical VaR": backtest_var_historical,
    "Historical ES": backtest_es_historical,
    "Normal VaR": backtest_var_normal,
    "Normal ES": backtest_es_normal,
    "Student VaR": backtest_var_student,
    "Student ES": backtest_es_student
}, index=forecast_dates)

print("\nBacktesting results:")
print(backtest_results.head().round(2))

print("\nBacktesting dimensions:")
print(backtest_results.shape)

#Consistency check
print("\nMissing backtesting values:")
print(backtest_results.isna().sum())

print("\nAll forecasts are finite:")
print(np.isfinite(backtest_results.to_numpy()).all())

print("\nES is greater than or equal to VaR:")

for model in ["Historical", "Normal", "Student"]:
    valid = (
        backtest_results[f"{model} ES"]
        >= backtest_results[f"{model} VaR"]
    ).all()

    print(f"{model}: {valid}")

# Save backtesting results
backtest_results.to_csv(DATA_DIR / "backtest_results.csv")

print("\nBacktesting results saved successfully.")