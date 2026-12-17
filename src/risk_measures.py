import numpy as np
from scipy.stats import norm, t


def empirical_risk(losses, alpha):
    """Estimate VaR and ES from a sample of monetary losses."""
    var = np.quantile(losses, alpha)
    es = np.mean(losses[losses >= var])

    return var, es


def normal_risk(V0, mu, sigma, alpha):
    """Calculate analytical VaR and ES under normal returns."""
    z = norm.ppf(alpha)

    var = -V0 * mu + V0 * sigma * z

    es = (
        -V0 * mu
        + V0 * sigma * norm.pdf(z) / (1 - alpha)
    )

    return var, es


def student_risk(V0, nu, loc, scale, alpha):
    """Calculate analytical VaR and ES under Student's t returns."""
    if nu <= 1:
        raise ValueError(
            "Expected Shortfall requires degrees of freedom > 1."
        )

    q = t.ppf(alpha, df=nu)

    var = -V0 * loc + V0 * scale * q

    es = (
        -V0 * loc
        + V0 * scale
        * (nu + q**2)
        * t.pdf(q, df=nu)
        / ((nu - 1) * (1 - alpha))
    )

    return var, es