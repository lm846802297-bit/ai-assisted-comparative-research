# CASE-003 — Multi-Subband Keldysh/RPA Run Provenance

## Run identity

- Run date: 2026-12-10 UTC.
- Local execution environment: ChatGPT Linux container; no GitHub Actions.
- Research branch: `case-study/keldysh-gate-response`.
- CASE-003 baseline commit before this extension: `4d7bbc320e165c449f53a0bca5ed6eb33d2fe2fb`.
- Upstream gate-kernel source: `lm846802297-bit/hkmg-gaa-nanosheet-theory`, merged PR #2, merge commit `871506e3f08f17fd1264cec5fe740e564b37defc`.
- Upstream `src/gate_reflection.py` blob: `ab339772e20a24b816f44f924fac0cceef31607b`.
- Upstream `cases/equal_eot.json` blob: `e951a6be119b55d859b40af6c9d61bf33dee0097`.
- Upstream `docs/gate_screened_coulomb_kernel.md` blob: `e8f03e757e38e1f6c4a4cd75a09cd05220b7d2dd`.

## Environment and hardware

- OS/kernel: Linux 6.18.64, x86_64, glibc 2.41.
- CPU: AMD EPYC 9V74; 5 allocated logical CPUs.
- Python: 3.13.5.
- NumPy: 2.3.5.
- SciPy: 1.17.0.
- GPU: none used; `nvidia-smi` unavailable.
- Precision: IEEE-754 double precision for all reported numerical integrations and matrix operations.

## Exact input

Input file: `multisubband_input.json`

SHA-256:
`aee6faceba3a62145cd39ce0444b61d9a29c9ebbcf58bed35c83e692a98a6bd2`

Model parameters: \(m_x=0.19m_e\), \(m_z=0.916m_e\), vertical well width 4 nm, lateral well width 6 nm, three vertical modes, \(\mu_L=0.50\) eV, \(\mu_R=0.40\) eV, \(q=0.20\) nm\(^{-1}\), \(\Omega=0.12\) eV, and initial \(\eta=5\times10^{-4}\) eV. Gate stacks A/B and \(\epsilon_{r,s}=11.7\) are in the input JSON.

## Source hashes

| Source | SHA-256 |
|---|---|
| `validate_multisubband_keldysh.py` | `6802fbda5d8eb009c2ed16241ad515223311c8769fd569b534636e883e2b7cef` |
| `project_gate_interaction.py` | `7f1e24b9bf6cee95e296ea12b335573ab31167599cf89f29a4a737cbb02c4966` |
| `compute_rpa_modes.py` | `d8c745773488f6878e1742d9fe939b206557a344eca7638bb10b76f2c2a62b43` |
| `compute_dipole_response.py` | `0d43110cd0bee68eba01ae97f02863a99b7f21adc1fd2d42b4aa174275a866b9` |

## Native output hashes

| Output | SHA-256 |
|---|---|
| `multisubband_output.json` | `1da3d7723017becf19082de33b2c1d535468b81a0cb2f8e5cf2e845c6fc603d3` |
| `projected_interaction_output.json` | `3b35b3d0a26300f877086b95ed8577930e512106a9c1eaf830ce7775a9fa3c6f` |
| `rpa_modes_output.json` | `660da164902afb8c3be3c8c22d139e798827c4acb2c7743b0beed689471a7b7e` |
| `dipole_response_output.json` | `e5fa2d2c82f5aaf239743fe616de86d9fbfca7b615b5a87899a692396ea7834f` |

## Commands

```bash
python validate_multisubband_keldysh.py
python project_gate_interaction.py
python compute_rpa_modes.py
python compute_dipole_response.py
```

## Numerical acceptance record

- Exact relative-drift variable transformation: max absolute error \(1.43\times10^{-13}\).
- Adaptive vs composite Gauss integration: \(1.21\times10^{-13}\).
- Zero-bias Lindhard limit: \(1.15\times10^{-13}\).
- Intraband Doppler identity: max relative error \(1.14\times10^{-14}\).
- Bias reversal symmetry: \(3.97\times10^{-15}\).
- Ward identity after the finite-\(\eta\) correction: \(7.48\times10^{-16}\).
- Gate interaction low/high quadrature difference: \(8.26\times10^{-5}\) (A) and \(8.19\times10^{-5}\) (B).
- Gate interaction Hermiticity and positive-semidefinite checks passed to numerical precision.
- RPA mode frequencies extrapolated from four \(\eta\) values; the imaginary dielectric eigenvalue scales linearly with \(\eta\), and the spectral peak agrees with the real-eigenvalue crossing to about 6 μeV at \(\eta=0.5\) meV.

## Scope

All calculations are for an illustrative rectangular confinement and ideal ballistic, zero-temperature channel. The output is a reproducible mathematical pilot, not a calibrated GAA device prediction. The next run must use self-consistent subband envelopes and explicitly handle subbands whose thresholds lie inside the source-drain bias window.
