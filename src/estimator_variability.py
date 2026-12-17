import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm, t
from risk_measures import empirical_risk, normal_risk, student_risk
from pathlib import Path

# Project directories
PROJECT_ROOT = Path(__file__).resolve().parent.parent
FIGURES_DIR = PROJECT_ROOT / "figures"

# Model parameters
V0 = 10000
mu = 0.0003
sigma = 0.015
alpha = 0.99
nu = 3

# Simulation parameters
M = 500
N = 10_000

# Random number generator
rng = np.random.default_rng(42)

# Arrays for storing risk estimates
VaR_normal = np.empty(M)
ES_normal = np.empty(M)

VaR_student = np.empty(M)
ES_student = np.empty(M)

# Repeated Monte Carlo simulations
scaling = np.sqrt((nu - 2) / nu)

for m in range(M):

    # Normal returns and losses
    normal_returns = rng.normal(mu, sigma, size=N)
    normal_losses = -V0 * normal_returns

    # Student's t returns and losses
    student_returns = (
        mu + sigma * scaling
        * rng.standard_t(nu, size=N)
    )
    student_losses = -V0 * student_returns

    # Store risk estimates
    VaR_normal[m], ES_normal[m] = empirical_risk(
        normal_losses, alpha
    )

    VaR_student[m], ES_student[m] = empirical_risk(
        student_losses, alpha
    )

# Analytical risk measures
true_VaR_normal, true_ES_normal = normal_risk(
    V0, mu, sigma, alpha
)

true_VaR_student, true_ES_student = student_risk(
    V0, nu, mu, sigma * scaling, alpha
)

def estimator_statistics(estimates, true_value):
    mean = np.mean(estimates)
    bias = mean - true_value
    variance = np.var(estimates, ddof=1)
    std = np.std(estimates, ddof=1)

    return mean, bias, variance, std

# Estimators and corresponding true values
estimators = {
    "Normal VaR": (VaR_normal, true_VaR_normal),
    "Normal ES": (ES_normal, true_ES_normal),
    "Student VaR": (VaR_student, true_VaR_student),
    "Student ES": (ES_student, true_ES_student)
}

# Display estimator statistics
print(f"{'Estimator':<15} {'True value':>12} "
      f"{'Mean':>12} {'Bias':>12} "
      f"{'Variance':>12} {'Std':>12}")

for name, (estimates, true_value) in estimators.items():

    mean, bias, variance, std = estimator_statistics(
        estimates, true_value
    )

    print(f"{name:<15} {true_value:>12.2f} "
          f"{mean:>12.2f} {bias:>12.2f} "
          f"{variance:>12.2f} {std:>12.2f}")

# Density evaluated at the true VaR
f_normal = norm.pdf(
    true_VaR_normal,
    loc=-V0 * mu,
    scale=V0 * sigma
)

f_student = t.pdf(
    true_VaR_student,
    df=nu,
    loc=-V0 * mu,
    scale=V0 * sigma * scaling
)

# Theoretical asymptotic standard deviations
theoretical_std_normal = np.sqrt(
    alpha * (1 - alpha) / (N * f_normal**2)
)

theoretical_std_student = np.sqrt(
    alpha * (1 - alpha) / (N * f_student**2)
)

# Compare empirical and theoretical standard deviations
print("\nVaR estimator variability:")

print(f"{'Model':<15} {'Empirical SD':>15} "
      f"{'Theoretical SD':>15}")

print(f"{'Normal':<15} "
      f"{np.std(VaR_normal, ddof=1):>15.2f} "
      f"{theoretical_std_normal:>15.2f}")

print(f"{'Student':<15} "
      f"{np.std(VaR_student, ddof=1):>15.2f} "
      f"{theoretical_std_student:>15.2f}")

# Sampling distributions of VaR estimators
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

models = [
    (
        "Normal",
        VaR_normal,
        true_VaR_normal,
        theoretical_std_normal
    ),
    (
        f"Student's t ({nu})",
        VaR_student,
        true_VaR_student,
        theoretical_std_student
    )
]

for ax, (name, estimates, true_var, theoretical_std) in zip(axes, models):

    # Empirical sampling distribution
    ax.hist(
        estimates,
        bins=30,
        density=True,
        alpha=0.6,
        label="Empirical distribution"
    )

    # Theoretical sampling distribution
    x = np.linspace(
        true_var - 4 * theoretical_std,
        true_var + 4 * theoretical_std,
        500
    )

    density = norm.pdf(
        x,
        loc=true_var,
        scale=theoretical_std
    )

    ax.plot(
        x,
        density,
        linewidth=2,
        label="Asymptotic normal distribution"
    )

    ax.set_title(name)
    ax.set_xlabel("Estimated VaR (€)")
    ax.set_ylabel("Probability density")
    ax.legend()
    ax.grid(True)

plt.tight_layout()
plt.savefig(
    FIGURES_DIR / "var_sampling_distributions.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

# Investigate the effect of sample size
sample_sizes = np.array([100, 500, 1000, 5000, 10_000, 50_000])

# Arrays for empirical standard deviations
std_VaR_normal = np.empty(len(sample_sizes))
std_ES_normal = np.empty(len(sample_sizes))

std_VaR_student = np.empty(len(sample_sizes))
std_ES_student = np.empty(len(sample_sizes))

for i, n in enumerate(sample_sizes):

    # Arrays for individual risk estimates
    var_normal = np.empty(M)
    es_normal = np.empty(M)

    var_student = np.empty(M)
    es_student = np.empty(M)

    for m in range(M):

        # Normal returns and losses
        normal_returns = rng.normal(mu, sigma, size=n)
        normal_losses = -V0 * normal_returns

        # Student's t returns and losses
        student_returns = (
            mu + sigma * scaling
            * rng.standard_t(nu, size=n)
        )
        student_losses = -V0 * student_returns

        # Store risk estimates
        var_normal[m], es_normal[m] = empirical_risk(
            normal_losses, alpha
        )

        var_student[m], es_student[m] = empirical_risk(
            student_losses, alpha
        )

    # Calculate standard deviations for this sample size
    std_VaR_normal[i] = np.std(var_normal, ddof=1)
    std_ES_normal[i] = np.std(es_normal, ddof=1)

    std_VaR_student[i] = np.std(var_student, ddof=1)
    std_ES_student[i] = np.std(es_student, ddof=1)

    print(f"Completed simulations for N = {n}")

# Theoretical VaR standard deviations
theoretical_std_VaR_normal = np.sqrt(
    alpha * (1 - alpha) / (sample_sizes * f_normal**2)
)

theoretical_std_VaR_student = np.sqrt(
    alpha * (1 - alpha) / (sample_sizes * f_student**2)
)

fig, axes = plt.subplots(1, 2, figsize=(13, 5))

# VaR estimator variability
axes[0].loglog(
    sample_sizes, std_VaR_normal,
    "o-", label="Normal (empirical)"
)

axes[0].loglog(
    sample_sizes, theoretical_std_VaR_normal,
    "--", label="Normal (theoretical)"
)

axes[0].loglog(
    sample_sizes, std_VaR_student,
    "o-", label="Student's t (empirical)"
)

axes[0].loglog(
    sample_sizes, theoretical_std_VaR_student,
    "--", label="Student's t (theoretical)"
)

axes[0].set_title("VaR estimator variability")

# ES estimator variability
axes[1].loglog(
    sample_sizes, std_ES_normal,
    "o-", label="Normal (empirical)"
)

axes[1].loglog(
    sample_sizes, std_ES_student,
    "o-", label="Student's t (empirical)"
)

axes[1].set_title("ES estimator variability")

# Format both plots
for ax in axes:
    ax.set_xlabel("Sample size")
    ax.set_ylabel("Standard deviation (€)")
    ax.legend()
    ax.grid(True, which="both")

plt.tight_layout()
plt.savefig(
    FIGURES_DIR / "estimator_variability.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()