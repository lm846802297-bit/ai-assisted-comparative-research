# CASE-002 — Numerical Validation Record

**Run date:** 2026-12-07  
**Status:** Passed statistical consistency check.

## Objective

Independently check the constant-drift Girsanov path-space KL identity:
\[
D_{KL}(P^a\Vert R)=\frac{a^2T}{4D}.
\]

## Locked parameters

- Diffusion parameter: \(D=0.7\)
- Constant drift: \(a=0.8\)
- Duration: \(T=2.0\)
- Random seed: 20261207
- Samples per grid: 1,000,000
- Time steps per path: 10, 100, 1000
- Batch size: 50,000

Theoretical mean:
\[
\frac{a^2T}{4D}=0.45714285714285724.
\]
Theoretical variance of the log Radon–Nikodym derivative:
\[
\operatorname{Var}_P\left(\log\frac{dP^a}{dR}\right)
=\frac{a^2T}{2D}=0.9142857142857145.
\]

## Results

| Steps | dt | Monte Carlo KL | Standard error | z-score | Absolute error |
|---:|---:|---:|---:|---:|---:|
| 10 | 0.2 | 0.4569612213 | 0.0009556057 | -0.190 | 0.0001816359 |
| 100 | 0.02 | 0.4566858726 | 0.0009564471 | -0.478 | 0.0004569845 |
| 1000 | 0.002 | 0.4557469282 | 0.0009562982 | -1.460 | 0.0013959289 |

All three estimates lie within 1.5 estimated standard errors of the theoretical value. The sample standard deviations (approximately 0.956) are consistent with the theoretical standard deviation \(\sqrt{0.9142857}\).

## Interpretation

The Monte Carlo estimates are statistically consistent with the exact Girsanov path-KL identity. There is no visible timestep bias in this constant-drift test: the discretized log likelihood telescopes to a function of the total displacement, whose law is exact for every grid. The variation across grids is sampling noise, not a convergence trend.

This check validates the implemented constant-drift likelihood-ratio formula. It does not test nonlinear drift, state-dependent diffusion, the Onsager–Machlup small-tube limit, or Feynman–Kac operator convergence.

## Environment

- Python: 3.13.5
- Platform: Linux 6.18.64 x86_64, glibc 2.41
- NumPy: 2.3.5
- Machine architecture: x86_64
- CPU count reported by runtime: 5

## Provenance

- Script: `numerical_check.py`
- Script SHA-256: `931d104f6a7785db0c18caf0a11693809dd25951a63df8201aa5818e7bbe41be`
- Native JSON output SHA-256: `fea5f3c3b3617dad6a76469f0e502577e516e4954e10353f6dfa1d7fd1f3e595`
- Native output: `numerical_results.json`
- Source code and output are archived alongside this record.

The run used ChatGPT Linux, not GitHub Actions.
\n## Relative OM contrast check\n\nFor the constant-drift pair, the OM contrast is exactly the negative Girsanov log-density:\n\\[\\Delta OM_{P^a|R}=-\\log(dP^a/dR).\\]\nTherefore the same Monte Carlo estimate of the mean log RN derivative also estimates the negative mean relative OM contrast. The three grid estimates in the table are consequently a numerical check of both representations. This is a single shared sample calculation, not an independent second simulation.\n
## Exact-source reproduction check

On 2026-12-07, the numerical script was fetched from the current PR branch and re-executed in ChatGPT Linux.

- Re-executed script SHA-256: `931d104f6a7785db0c18caf0a11693809dd25951a63df8201aa5818e7bbe41be`
- Re-executed native JSON SHA-256: `fea5f3c3b3617dad6a76469f0e502577e516e4954e10353f6dfa1d7fd1f3e595`
- Both hashes match the archived source and output exactly.
- Runtime check: Python 3.13.5, NumPy 2.3.5, Linux 6.18.64, x86_64, 5 available CPUs.

This verifies exact reproduction of the archived Monte Carlo record from the PR branch. It is a provenance/re-execution check using the same algorithm and fixed seed; the mathematical Girsanov identity remains the independent analytic validation.
