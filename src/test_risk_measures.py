import numpy as np
from src.risk_measures import normal_risk, student_risk

V0 = 10_000
mu = 0.0003
sigma = 0.015
alpha = 0.99
nu = 3

scale = sigma * np.sqrt((nu - 2) / nu)

var_normal, es_normal = normal_risk(
    V0, mu, sigma, alpha
)

var_student, es_student = student_risk(
    V0, nu, mu, scale, alpha
)

print(f"Normal VaR:  {var_normal:.2f}")
print(f"Normal ES:   {es_normal:.2f}")

print(f"Student VaR: {var_student:.2f}")
print(f"Student ES:  {es_student:.2f}")