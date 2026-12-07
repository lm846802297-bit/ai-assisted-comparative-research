# CASE-003 — Ballistic Lindhard Calibration Provenance

**Run date:** 2026-12-08  
**Status:** Passed for the single-subband analytical calibration.

## Exact artifacts

| Artifact | SHA-256 |
|---|---|
| Input data: data/CASE-003_lindhard_input.json | 50b0ea7da44027261b85740fda293cc65c019e69122fdc386b5d276df66b9ece |
| Executed source: code/case003/validate_ballistic_lindhard.py | 2e6b4426405dcc0845aaa14b208aa370fdf4921864ab68180f90b1d2f9384784 |
| Native output: data/CASE-003_lindhard_output.json | 5f12304ed05c41b218316a930a1e55411da137303348b41ac6a7b4d28daacc53 |

The analytic formulas tested are recorded in cases/CASE-003_keldysh-gate-response/formal_model.md. The single-subband Lindhard/Doppler formulas tested in this run were taken from the formal-model snapshot with Git blob SHA 02a9cf4b72aa55068ea0cc20a54bb96224261d35. The later refinement of the transverse electrostatic kernel does not change these one-dimensional calibration formulas.

## Model and inputs

Dimensionless one-dimensional parabolic-band benchmark:

- \(\hbar=1\)
- \(m_x=1\)
- spin degeneracy \(g_s=2\)
- band edge \(E_0=0\)
- \(\mu_L=0.8\), \(\mu_R=0.2\)
- external \(q=0.2\), \(\omega=0.5\)
- broadening \(\eta=10^{-4}\)
- equilibrium closed-form comparison: \(k_F=1\), \(q=0.3\), \(\omega=0.5\), \(\eta=10^{-5}\)

These are dimensionless mathematical test parameters, not a calibrated semiconductor material parameter set.

## Environment

- OS: Linux
- Kernel: 6.18.64
- Architecture: x86_64
- CPU: AMD EPYC 9V74
- Allocated logical CPUs: 5
- Python: 3.13.5
- NumPy: 2.3.5
- SciPy: 1.17.0
- GPU: not used
- Execution: local ChatGPT Linux container
- GitHub Actions: not used

## Independent checks

The code evaluates the finite-bias Lindhard integral directly by numerical quadrature and compares it with the equilibrium integral shifted by the drift velocity. It separately compares the equilibrium numerical integral with the closed-form one-dimensional Lindhard logarithm.

Results:

\[
|\Pi_{\rm direct}(V_b)-\Pi_{\rm eq}(\omega-v_dq)|=1.6653\times10^{-16}.
\]

\[
|\Pi_{\rm eq,direct}-\Pi_{\rm eq,closed}|=1.1102\times10^{-16}.
\]

The static long-wavelength response approaches the one-dimensional compressibility limit. Its absolute error decreases from \(5.3052\times10^{-6}\) at \(q=10^{-2}\) to \(5.3016\times10^{-10}\) at \(q=10^{-4}\).

## Interpretation

The numerical test independently validates:

1. the closed-form equilibrium 1D Lindhard expression;
2. the exact shifted-Fermi-sea Doppler identity for an ideal two-reservoir ballistic channel;
3. the static compressibility limit.

It does not yet validate the full matrix Keldysh polarization bubble, the subband-projected gate interaction, or the RPA collective-mode computation. Those remain the next research tasks.

## Reproduction

Run from the repository root:

    python3 code/case003/validate_ballistic_lindhard.py

The script reads the archived JSON input, writes the native JSON output, and uses NumPy and SciPy.
