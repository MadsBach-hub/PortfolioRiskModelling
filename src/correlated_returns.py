import numpy as np
import matplotlib.pyplot as plt
from risk_measures import empirical_risk, normal_risk

# Expected daily returns
mu = np.array([0.0003, 0.0005])

# Daily standard deviations
sigma1 = 0.015
sigma2 = 0.020

# Correlation
rho = 0.5

# Covariance matrix
Sigma = np.array([
    [sigma1**2, rho * sigma1 * sigma2],
    [rho * sigma1 * sigma2, sigma2**2]
])

# Simulate daily returns
rng = np.random.default_rng(42)
N = 10000

returns = rng.multivariate_normal(mu, Sigma, size=N)

# Visualize the relationship
plt.scatter(returns[:, 0], returns[:, 1],
            alpha=0.2, s=5)

plt.xlabel("Asset 1 daily return")
plt.ylabel("Asset 2 daily return")
plt.title("Simulated correlated asset returns")
plt.grid(True)
plt.show()

# Portfolio weights
weights = np.array([0.6, 0.4])

# Calculate simulated portfolio returns
portfolio_returns = returns @ weights

# Theoretical portfolio mean and variance
mean_theoretical = weights @ mu
variance_theoretical = weights @ Sigma @ weights

# Empirical portfolio mean and variance
mean_empirical = np.mean(portfolio_returns)
variance_empirical = np.var(portfolio_returns)

print(f"Theoretical mean:     {mean_theoretical:.6f}")
print(f"Empirical mean:       {mean_empirical:.6f}")

print(f"Theoretical variance: {variance_theoretical:.8f}")
print(f"Empirical variance:   {variance_empirical:.8f}")


# Initial portfolio value
V0 = 10000

# Confidence level
alpha = 0.99

# Simulated portfolio losses
portfolio_losses = -V0 * portfolio_returns

# Monte Carlo VaR and ES
var_mc, es_mc = empirical_risk(portfolio_losses, alpha)

# Theoretical portfolio mean and standard deviation
mu_p = weights @ mu
sigma_p = np.sqrt(weights @ Sigma @ weights)

# Analytical VaR and ES
var_analytical, es_analytical = normal_risk(
    V0, mu_p, sigma_p, alpha
)

print(f"Monte Carlo VaR: €{var_mc:.2f}")
print(f"Analytical VaR:  €{var_analytical:.2f}")

print(f"Monte Carlo ES:  €{es_mc:.2f}")
print(f"Analytical ES:   €{es_analytical:.2f}")