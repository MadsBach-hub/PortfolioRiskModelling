import numpy as np
import matplotlib.pyplot as plt
from risk_measures import empirical_risk, normal_risk

# Model parameters
mu = 0.0003
sigma = 0.015

# Number of simulations
N = 10000

# Generate daily returns
rng = np.random.default_rng(42)
returns = rng.normal(mu, sigma, N)

# Calculate empirical statistics
print("Mean return:", np.mean(returns))
print("Volatility:", np.std(returns))

# Visualize the distribution
plt.hist(returns * 100, bins=50, density=True)

plt.xlabel("Daily return (%)")
plt.ylabel("Density")
plt.title("Simulated daily stock returns")

plt.show()

# Initial investment
V0 = 10000

# Calculate losses
losses = -V0 * returns

print("Average loss:", np.mean(losses))
print("Largest simulated loss:", np.max(losses))

# Visualize losses
plt.hist(losses, bins=50)

plt.xlabel("Loss (€)")
plt.ylabel("Frequency")
plt.title("Simulated one-day investment losses")

plt.show()

# Confidence level
alpha = 0.95

# Monte Carlo estimate
var_mc, _ = empirical_risk(losses, alpha)

# Analytical calculation
var_analytical, _ = normal_risk(V0, mu, sigma, alpha)

print(f"Monte Carlo VaR: €{var_mc:.2f}")
print(f"Analytical VaR: €{var_analytical:.2f}")