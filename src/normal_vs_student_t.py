import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm, t
from risk_measures import empirical_risk, normal_risk, student_risk
from pathlib import Path

# Project directories
PROJECT_ROOT = Path(__file__).resolve().parent.parent
FIGURES_DIR = PROJECT_ROOT / "figures"

#We'll compare the normal distribution with
# Student's t-distributions having \(\nu=3,5,10,30\)
# degrees of freedom.

# Model parameters
V0 = 10000
mu = 0.0003
sigma = 0.015
alpha = 0.99

# Simulation parameters
N = 100_000
degrees_of_freedom = [3, 5, 10, 30]

rng = np.random.default_rng(42)

# Normal returns and losses
normal_returns = rng.normal(mu, sigma, size=N)
normal_losses = -V0 * normal_returns

# Student's t returns and losses
t_losses = {}

for nu in degrees_of_freedom:
    scaling = np.sqrt((nu - 2) / nu)

    returns = mu + sigma * scaling * rng.standard_t(nu, size=N)
    t_losses[nu] = -V0 * returns

# Compare results
print(f"{'Model':<12} {'MC VaR':>10} {'True VaR':>10} "
      f"{'MC ES':>10} {'True ES':>10}")

mc_var, mc_es = empirical_risk(normal_losses, alpha)
true_var, true_es = normal_risk(V0, mu, sigma, alpha)

print(f"{'Normal':<12} {mc_var:>10.2f} {true_var:>10.2f} "
      f"{mc_es:>10.2f} {true_es:>10.2f}")

for nu in degrees_of_freedom:
    scale = sigma * np.sqrt((nu - 2) / nu)

    mc_var, mc_es = empirical_risk(t_losses[nu], alpha)
    true_var, true_es = student_risk(V0, nu, mu, scale, alpha)

    print(f"{'t(' + str(nu) + ')':<12} "
          f"{mc_var:>10.2f} {true_var:>10.2f} "
          f"{mc_es:>10.2f} {true_es:>10.2f}")

#Finally, let's compare their shapes.

plt.figure(figsize=(10, 6))

# Plot densities for easier comparison
x = np.linspace(-1000, 1000, 2000)

normal_density = norm.pdf(
    x,
    loc=-V0 * mu,
    scale=V0 * sigma
)

plt.plot(x, normal_density, label="Normal", linewidth=2)

for nu in degrees_of_freedom:
    scaling = np.sqrt((nu - 2) / nu)

    density = t.pdf(
        x,
        df=nu,
        loc=-V0 * mu,
        scale=V0 * sigma * scaling
    )

    plt.plot(x, density, label=f"t({nu})")

plt.xlabel("Daily portfolio loss (€)")
plt.ylabel("Probability density")
plt.title("Normal vs Student's t: Equal-variance loss distributions")
plt.legend()
plt.grid(True)
plt.savefig(
    FIGURES_DIR / "normal_vs_student_t.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()