"""Monte Carlo check of the constant-drift path-space KL identity.

Model:
  R: dX = sqrt(2D) dW
  P: dX = a dt + sqrt(2D) dW
The exact log RN increment over a time step is
  log(dP/dR) = a/(2D) * dX - a^2/(4D) * dt.
Under P, its expectation over [0,T] is a^2 T/(4D).

This script checks several time grids with a fixed random seed.
"""
from __future__ import annotations

import json
import math
import numpy as np

SEED = 20261207
D = 0.7
A = 0.8
T = 2.0
N_PATHS = 300_000
GRIDS = (10, 100, 1000)

theory = A * A * T / (4.0 * D)
variance = A * A * T / (2.0 * D)
rng = np.random.default_rng(SEED)
results = []

for n_steps in GRIDS:
    dt = T / n_steps
    # Under P, each increment is Normal(a*dt, 2D*dt).
    increments = (
        A * dt
        + math.sqrt(2.0 * D * dt)
        * rng.standard_normal((N_PATHS, n_steps))
    )
    log_rn = (A / (2.0 * D)) * increments.sum(axis=1) - (
        A * A * T / (4.0 * D)
    )
    estimate = float(log_rn.mean())
    sample_sd = float(log_rn.std(ddof=1))
    se = sample_sd / math.sqrt(N_PATHS)
    results.append(
        {
            "n_steps": n_steps,
            "dt": dt,
            "estimate": estimate,
            "theory": theory,
            "absolute_error": abs(estimate - theory),
            "sample_sd": sample_sd,
            "standard_error": se,
            "z_score": (estimate - theory) / se,
            "predicted_variance": variance,
        }
    )

print(json.dumps({
    "seed": SEED,
    "D": D,
    "a": A,
    "T": T,
    "n_paths": N_PATHS,
    "theoretical_KL": theory,
    "theoretical_log_RN_variance": variance,
    "results": results,
}, indent=2))
