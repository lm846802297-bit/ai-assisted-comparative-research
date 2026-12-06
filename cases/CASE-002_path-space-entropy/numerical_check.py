"""Reproducible Monte Carlo check of the constant-drift path-space KL identity.

R: dX = sqrt(2D) dW; P: dX = a dt + sqrt(2D) dW.
For each increment, log(dP/dR) = a/(2D) dX - a^2 dt/(4D).
Under P, E[log(dP/dR)] = a^2 T/(4D).
"""
from __future__ import annotations
import json
import math
import platform
import sys
import numpy as np

SEED = 20261207
D = 0.7
A = 0.8
T = 2.0
N_PATHS = 1_000_000
BATCH_SIZE = 50_000
GRIDS = (10, 100, 1000)

theory = A * A * T / (4.0 * D)
predicted_variance = A * A * T / (2.0 * D)
rng = np.random.default_rng(SEED)
results = []

for n_steps in GRIDS:
    dt = T / n_steps
    total = 0.0
    total_sq = 0.0
    count = 0
    for start in range(0, N_PATHS, BATCH_SIZE):
        batch_n = min(BATCH_SIZE, N_PATHS - start)
        increments = (
            A * dt
            + math.sqrt(2.0 * D * dt)
            * rng.standard_normal((batch_n, n_steps))
        )
        log_rn = (A / (2.0 * D)) * increments.sum(axis=1) - (
            A * A * T / (4.0 * D)
        )
        total += float(log_rn.sum())
        total_sq += float(np.dot(log_rn, log_rn))
        count += batch_n
    estimate = total / count
    sample_variance = (total_sq - count * estimate * estimate) / (count - 1)
    sample_sd = math.sqrt(sample_variance)
    standard_error = sample_sd / math.sqrt(count)
    results.append({
        "n_steps": n_steps,
        "dt": dt,
        "estimate": estimate,
        "theory": theory,
        "absolute_error": abs(estimate - theory),
        "sample_sd": sample_sd,
        "standard_error": standard_error,
        "z_score": (estimate - theory) / standard_error,
        "predicted_variance": predicted_variance,
    })

output = {
    "seed": SEED,
    "D": D,
    "a": A,
    "T": T,
    "n_paths_per_grid": N_PATHS,
    "batch_size": BATCH_SIZE,
    "theoretical_KL": theory,
    "theoretical_log_RN_variance": predicted_variance,
    "environment": {
        "python": sys.version,
        "platform": platform.platform(),
        "machine": platform.machine(),
        "numpy": np.__version__,
    },
    "results": results,
}
print(json.dumps(output, indent=2))
