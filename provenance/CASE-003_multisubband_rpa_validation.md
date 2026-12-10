# CASE-003 — Multi-Subband Keldysh/RPA Run Provenance

## Run identity

- Run date: 2026-12-10 UTC.
- Local execution environment: ChatGPT Linux container; GitHub Actions not used.
- Research repository: lm846802297-bit/ai-assisted-comparative-research.
- Branch: case-study/keldysh-gate-response.
- Repository head before this executable extension: 1ca7d52dbdc6f553917ea9f357c729dc6e3c76c7.
- Upstream gate-kernel source: lm846802297-bit/hkmg-gaa-nanosheet-theory, merged PR #2, merge commit 871506e3f08f17fd1264cec5fe740e564b37defc.
- Upstream source blob for gate reflection: ab339772e20a24b816f44f924fac0cceef31607b.
- Upstream equal-EOT input blob: e951a6be119b55d859b40af6c9d61bf33dee0097.
- Upstream gate-kernel derivation blob: e8f03e757e38e1f6c4a4cd75a09cd05220b7d2dd.

## Environment and hardware

- OS/kernel: Linux 6.18.64, x86_64.
- CPU: AMD EPYC 9V74; 5 allocated logical CPUs.
- Python: 3.13.5.
- NumPy: 2.3.5.
- SciPy: 1.17.0.
- GPU: none used.
- Precision: IEEE-754 double precision.

## Source and input hashes

| Artifact | SHA-256 |
|---|---|
| run_case003.py | 2761340022002c1c6a95f60af5590c9b3aad5e5ed7a70a9a80c4fd82ec7307e0 |
| Baseline input.json | bf96218cb87b9799be950b8ca3faf61401b3d602187511dd133bdbd0e87a8246 |
| Threshold-crossing input_threshold.json | 002356076ea26bc58377349aa7d327682ac79c686fabfdeb87414c091ae14b79 |

## Native output hashes

| Artifact | SHA-256 |
|---|---|
| Baseline output.json | 020d3f2efc7ecde812ac43924ed4946f7ff44f6df1bb7b7ff0aa543300110e3b |
| Threshold-crossing output_threshold.json | 0f68135b178f3445fdeaedfc3ffa223270ea9427cf009f52cd35d7582569e9c9 |

The JSON outputs retain the full complex 9×9 polarization matrices (real/imaginary pairs), the projected interaction matrices, and the RPA/dipole diagnostics. Compressed NPZ copies were also generated locally as convenience artifacts.

## Model and numerical method

- Three vertical infinite-well modes in a 4 nm well, with a common lateral ground-state envelope in a 6 nm well.
- Parabolic longitudinal dispersion with \(m_x=0.19m_e\); vertical mass \(m_z=0.916m_e\).
- Two ideal ballistic reservoirs, zero temperature, spin degeneracy 2.
- The retarded polarization is evaluated from the energy-integrated Keldysh bubble. For a parabolic band and piecewise-constant zero-temperature occupations, the momentum integral is reduced exactly to complex logarithms over the occupation intervals.
- Independent numerical checks use adaptive quadrature and composite Gauss–Legendre integration, with the real-denominator-zero point included as an integration breakpoint.
- The gate-projected interaction is obtained by integrating the planar DtN Green function over the transverse Fourier wave number and projecting onto the subband-pair densities.
- RPA features are located from the minimum singular value of \(I-V\Pi^R\) on the real-frequency axis. The feature energies are extrapolated linearly in \(\eta^2\) from three broadenings.

## Commands

From the case working directory:

    python3 run_case003.py input.json
    python3 run_case003.py threshold/input.json

## Validation record

Baseline maximum errors:
- Relative-drift transformation: 2.18e-13.
- Adaptive vs Gauss: 2.21e-12.
- Analytic log vs Gauss: 2.12e-12.
- Intraband Doppler identity: 2.15e-13.
- Generalized Ward identity: 8.88e-16.
- Bias reversal: 1.83e-15.
- Gate-kernel cutoff convergence, relative Frobenius norm: below 7.0e-12 between 20 and 40 nm^-1.

Threshold-crossing maximum errors:
- Relative-drift transformation: 1.25e-14.
- Adaptive vs Gauss: 4.36e-12.
- Analytic log vs Gauss: 4.36e-12.
- Generalized Ward identity: 2.22e-16.
- Bias reversal: 3.79e-15.

## Scope

The run validates the stated zero-temperature, parabolic, ballistic model and its RPA response. It is not a self-consistent device simulation and does not include finite-temperature broadening, phonons, disorder, vertex corrections, or inelastic self-energies.
