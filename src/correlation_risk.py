import numpy as np
import matplotlib.pyplot as plt
from risk_measures import normal_risk
from pathlib import Path

# Project directories
PROJECT_ROOT = Path(__file__).resolve().parent.parent
FIGURES_DIR = PROJECT_ROOT / "figures"

#This time, we're not using Monte Carlo simulation.
# We're calculating the exact theoretical risk measures
# under our normal model, which lets us isolate the effect
# of correlation without sampling noise.

V0 = 10000
alpha = 0.99

mu = np.array([0.0003, 0.0005])
weights = np.array([0.6, 0.4])

sigma1 = 0.015
sigma2 = 0.020

mu_p = weights @ mu

correlations = np.linspace(-1, 1, 101)

var_values = []
es_values = []

for rho in correlations:
    Sigma = np.array([
        [sigma1**2, rho * sigma1 * sigma2],
        [rho * sigma1 * sigma2, sigma2**2]
    ])

    sigma_p = np.sqrt(weights @ Sigma @ weights)

    var_value, es_value = normal_risk(
        V0, mu_p, sigma_p, alpha
    )

    var_values.append(var_value)
    es_values.append(es_value)

plt.plot(correlations, var_values, label="99% VaR")
plt.plot(correlations, es_values, label="99% ES")

plt.xlabel("Correlation")
plt.ylabel("Portfolio risk (€)")
plt.title("Effect of correlation on portfolio risk")
plt.legend()
plt.grid(True)
plt.savefig(
    FIGURES_DIR / "correlation_risk.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()