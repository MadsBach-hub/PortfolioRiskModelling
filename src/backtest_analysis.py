import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import chi2
from scipy.special import xlogy
from pathlib import Path

# Project directories
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
FIGURES_DIR = PROJECT_ROOT / "figures"

# Load previously calculated backtesting results
backtest_results = pd.read_csv(
    DATA_DIR / "backtest_results.csv",
    index_col="Date",
    parse_dates=["Date"]
)

alpha = 0.99
V0 = 100_000

# Visualize VaR forecasts and realized losses
fig, axes = plt.subplots(
    3, 1,
    figsize=(14, 10),
    sharex=True,
    sharey=True
)

models = ["Historical", "Normal", "Student"]

for ax, model in zip(axes, models):

    losses = backtest_results["Realized Loss"]
    var_forecasts = backtest_results[f"{model} VaR"]

    # Identify VaR exceedances
    exceedances = losses > var_forecasts

    # Plot realized losses
    ax.plot(
        backtest_results.index,
        losses,
        color="grey",
        alpha=0.5,
        linewidth=0.8,
        label="Realized loss"
    )

    # Plot VaR forecasts
    ax.plot(
        backtest_results.index,
        var_forecasts,
        color="blue",
        linewidth=1.5,
        label="99% VaR"
    )

    # Highlight VaR exceedances
    ax.scatter(
        backtest_results.index[exceedances],
        losses[exceedances],
        color="red",
        s=20,
        zorder=3,
        label="VaR exceedance"
    )

    ax.set_title(f"{model} Model")
    ax.set_ylabel("Loss (DKK)")
    ax.legend(loc="lower right")
    ax.grid(alpha=0.3)

axes[-1].set_xlabel("Date")

fig.suptitle("Rolling-Window VaR Backtesting (2020–2025)")

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig(
    FIGURES_DIR / "var_backtesting.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

# VaR exceedance analysis
expected_rate = 1 - alpha
n_forecasts = len(backtest_results)
expected_exceedances = n_forecasts * expected_rate

coverage_results = []

for model in models:

    losses = backtest_results["Realized Loss"]
    var_forecasts = backtest_results[f"{model} VaR"]

    exceedances = losses > var_forecasts

    n_exceedances = exceedances.sum()
    exceedance_rate = exceedances.mean()

    coverage_results.append({
        "Model": model,
        "Expected exceedances": expected_exceedances,
        "Observed exceedances": n_exceedances,
        "Expected rate (%)": expected_rate * 100,
        "Observed rate (%)": exceedance_rate * 100
    })

coverage_table = pd.DataFrame(coverage_results)
coverage_table = coverage_table.set_index("Model")

print("\nVaR coverage comparison:")
print(coverage_table.round(3).to_string())

# Kupiec unconditional coverage test
def kupiec_test(n, x, p):

    p_hat = x / n

    loglik_null = (
        xlogy(x, p)
        + xlogy(n - x, 1 - p)
    )

    loglik_alternative = (
        xlogy(x, p_hat)
        + xlogy(n - x, 1 - p_hat)
    )

    lr_uc = 2 * (
        loglik_alternative - loglik_null
    )

    p_value = chi2.sf(lr_uc, df=1)

    return lr_uc, p_value

# Apply Kupiec test to all models
significance_level = 0.05

kupiec_results = []

for model in models:

    x = coverage_table.loc[
        model, "Observed exceedances"
    ]

    lr_uc, p_value = kupiec_test(
        n_forecasts,
        x,
        expected_rate
    )

    kupiec_results.append({
        "Model": model,
        "LR statistic": lr_uc,
        "p-value": p_value,
        "Reject H0": p_value < significance_level
    })

kupiec_table = pd.DataFrame(kupiec_results)
kupiec_table = kupiec_table.set_index("Model")

print("\nKupiec unconditional coverage test:")
print(kupiec_table.round(4).to_string())

# Independence test of consecutive days
# Calculate exceedance transition counts
def transition_counts(exceedances):

    indicators = np.asarray(exceedances, dtype=int)

    previous = indicators[:-1]
    current = indicators[1:]

    n00 = np.sum((previous == 0) & (current == 0))
    n01 = np.sum((previous == 0) & (current == 1))
    n10 = np.sum((previous == 1) & (current == 0))
    n11 = np.sum((previous == 1) & (current == 1))

    return n00, n01, n10, n11

# Compare exceedance transitions
transition_results = []

for model in models:

    exceedances = (
        backtest_results["Realized Loss"]
        > backtest_results[f"{model} VaR"]
    )

    n00, n01, n10, n11 = transition_counts(exceedances)

    pi01 = (
        n01 / (n00 + n01)
        if n00 + n01 > 0
        else np.nan
    )

    pi11 = (
        n11 / (n10 + n11)
        if n10 + n11 > 0
        else np.nan
    )

    transition_results.append({
        "Model": model,
        "n00": n00,
        "n01": n01,
        "n10": n10,
        "n11": n11,
        "pi01 (%)": pi01 * 100,
        "pi11 (%)": pi11 * 100
    })

transition_table = pd.DataFrame(transition_results)
transition_table = transition_table.set_index("Model")

print("\nExceedance transition analysis:")
print(transition_table.round(4).to_string())

# Christoffersen independence test
def christoffersen_test(n00, n01, n10, n11):

    # Check that both transition probabilities can be estimated
    if n00 + n01 == 0 or n10 + n11 == 0:
        raise ValueError(
            "Insufficient transitions for the independence test."
        )

    # Maximum likelihood estimates
    pi = (n01 + n11) / (n00 + n01 + n10 + n11)

    pi01 = n01 / (n00 + n01)
    pi11 = n11 / (n10 + n11)

    # Log-likelihood under the null hypothesis
    loglik_null = (
        xlogy(n00 + n10, 1 - pi)
        + xlogy(n01 + n11, pi)
    )

    # Log-likelihood under the alternative hypothesis
    loglik_alternative = (
        xlogy(n00, 1 - pi01)
        + xlogy(n01, pi01)
        + xlogy(n10, 1 - pi11)
        + xlogy(n11, pi11)
    )

    lr_ind = 2 * (
        loglik_alternative - loglik_null
    )

    p_value = chi2.sf(lr_ind, df=1)

    return lr_ind, p_value

# Apply Christoffersen independence test
independence_results = []

for model in models:

    n00 = transition_table.loc[model, "n00"]
    n01 = transition_table.loc[model, "n01"]
    n10 = transition_table.loc[model, "n10"]
    n11 = transition_table.loc[model, "n11"]

    lr_ind, p_value = christoffersen_test(
        n00, n01, n10, n11
    )

    independence_results.append({
        "Model": model,
        "LR statistic": lr_ind,
        "p-value": p_value,
        "Reject H0": p_value < significance_level
    })

independence_table = pd.DataFrame(independence_results)
independence_table = independence_table.set_index("Model")

print("\nChristoffersen independence test:")
print(independence_table.round(4).to_string())

# Christoffersen conditional coverage test
conditional_coverage_results = []

for model in models:

    n00 = transition_table.loc[model, "n00"]
    n01 = transition_table.loc[model, "n01"]
    n10 = transition_table.loc[model, "n10"]
    n11 = transition_table.loc[model, "n11"]

    # Number of transitions and exceedances
    n = n00 + n01 + n10 + n11
    x = n01 + n11

    # Coverage statistic conditional on first observation
    lr_uc, _ = kupiec_test(n, x, expected_rate)

    # Independence statistic
    lr_ind = independence_table.loc[
        model, "LR statistic"
    ]

    # Combined test statistic
    lr_cc = lr_uc + lr_ind

    p_value = chi2.sf(lr_cc, df=2)

    conditional_coverage_results.append({
        "Model": model,
        "LR statistic": lr_cc,
        "p-value": p_value,
        "Reject H0": p_value < significance_level
    })

conditional_coverage_table = pd.DataFrame(
    conditional_coverage_results
)

conditional_coverage_table = (
    conditional_coverage_table.set_index("Model")
)

print("\nChristoffersen conditional coverage test:")
print(conditional_coverage_table.round(4).to_string())

# Expected Shortfall evaluation
es_results = []

for model in models:

    losses = backtest_results["Realized Loss"]
    var_forecasts = backtest_results[f"{model} VaR"]
    es_forecasts = backtest_results[f"{model} ES"]

    # Identify VaR exceedances
    exceedances = losses > var_forecasts

    # Select realized and predicted tail losses
    tail_losses = losses[exceedances]
    tail_es = es_forecasts[exceedances]

    # Calculate average tail severity
    mean_tail_loss = tail_losses.mean()
    mean_predicted_es = tail_es.mean()

    # Calculate tail residuals
    mean_residual = (tail_losses - tail_es).mean()

    es_results.append({
        "Model": model,
        "Exceedances": exceedances.sum(),
        "Mean tail loss": mean_tail_loss,
        "Mean predicted ES": mean_predicted_es,
        "Mean residual": mean_residual,
        "Realized / Predicted": (
            mean_tail_loss / mean_predicted_es
        )
    })

es_table = pd.DataFrame(es_results)
es_table = es_table.set_index("Model")

print("\nExpected Shortfall evaluation:")
print(es_table.round(4).to_string())

# Visualize Expected Shortfall evaluation
x = np.arange(len(es_table))
width = 0.35

fig, ax = plt.subplots(figsize=(10, 6))

ax.bar(
    x - width / 2,
    es_table["Mean predicted ES"],
    width,
    label="Mean predicted ES"
)

ax.bar(
    x + width / 2,
    es_table["Mean tail loss"],
    width,
    label="Mean realized tail loss"
)

ax.set_xticks(x)
ax.set_xticklabels(["Historical", "Normal", "Student's t"])

ax.set_ylabel("Loss (DKK)")
ax.set_title("Out-of-Sample Expected Shortfall Evaluation")

ax.legend()
ax.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig(
    FIGURES_DIR / "es_evaluation.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()