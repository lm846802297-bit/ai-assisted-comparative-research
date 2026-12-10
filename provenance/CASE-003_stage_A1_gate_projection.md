# CASE-003 — Stage A1 Gate-Projected Coulomb Matrix Provenance

## Run identity

- Stage: Direction A / Stage A1, electrostatic projection only.
- Run date: 2026-12-11.
- Repository: `lm846802297-bit/ai-assisted-comparative-research`
- Branch: `case-study/keldysh-gate-response`
- Reproduction command from repository root:
  `python3 code/case003/stage_a1_projected_coulomb.py`

## Exact artifacts and SHA-256

| Artifact | Repository path | SHA-256 |
|---|---|---|
| Input | `data/stage_A1_gate_projection_input.json` | `d05ab39e5943ed5b5ae3f7a03c3e5b73bbf50b78b037439bd1e9711dcf0c7e90` |
| Source | `code/case003/stage_a1_projected_coulomb.py` | `411072c1420811c55cb82912acbc037cfaf2056be704e1737acd29acb6adbc19` |
| Native output | `data/stage_A1_gate_projection_output.json` | `3c8e1ea2d176b1151fa8a2de4404db95622c1b2bac662aec2acdd7f807bb8b32` |

The output embeds the input and source hashes. The output hash is recorded here to avoid a self-referential hash field inside the output file.

## Environment and hardware

- OS: Linux 6.18.64, x86_64, glibc 2.41.
- CPU: Intel Xeon Platinum 8573C.
- Allocated logical CPUs: 5.
- Python: 3.13.5.
- NumPy: 2.3.5.
- SciPy: 1.17.0.
- Precision: IEEE-754 double precision.
- GPU: not used.
- Execution: local ChatGPT Linux environment; GitHub Actions not used.

## Physical model

- GaAs semiconductor half-space with \(\epsilon_{r,s}=12.9\).
- Two-subband, 10 nm infinite-square-well envelope basis.
- The well top is 1 nm below the semiconductor/dielectric interface; the well occupies \([-11,-1]\) nm.
- The reference electronic operating point is \(n_s=10^{12}\,\mathrm{cm}^{-2}\), \(T=300\) K, and subband masses \(m_1=0.069m_0\), \(m_2=0.078m_0\). These are recorded to match the Li–Ning 10 nm GaAs linewidth benchmark; they do not enter the electrostatic projection except the ground-subband mass used to report \(E_F\).
- Gate stacks A/B are inherited from the merged HKMG equal-EOT case:
  - A: \((0.4\,\mathrm{nm},3.9)\), \((3.0\,\mathrm{nm},20)\).
  - B: \((0.6\,\mathrm{nm},3.9)\), \((1.9743589743589742\,\mathrm{nm},20)\).
- Both have \(EOT=0.985\) nm relative to \(\epsilon_{ref}=3.9\).
- Wave-number points: \(q=(0.05,0.1,0.2,0.5,1.0)\,\mathrm{nm}^{-1}\).
- Density channels: \(11,22,12\), with \(21\) represented as the Hermitian conjugate of \(12\).
- Production quadrature: 960-point Gauss–Legendre in each transverse coordinate; convergence orders 480, 720, 960.

## Projected interaction

The gate-screened planar Green function is
\[
G_q(z,z')=
\frac{e^{-q|z-z'|}+r(q)e^{q(z+z')}}{2\epsilon_0\epsilon_{r,s}q},
\]
where
\[
r(q)=\frac{\epsilon_{r,s}q-y(q)}{\epsilon_{r,s}q+y(q)}
\]
and \(y(q)\) is the multilayer Dirichlet-to-Neumann response.

For \(\rho_{nm}(z)=\varphi_n^*(z)\varphi_m(z)\),
\[
V_{nm,n'm'}(q)=e^2\int dz\,dz'\,
\rho_{nm}^*(z)G_q(z,z')\rho_{n'm'}(z').
\]
The reported matrix has units eV nm\(^2\). A finite-area plane-wave matrix element carries the additional \(1/A\) normalization.

## Numerical results

| q (nm\(^{-1}\)) | \(\|V_B-V_A\|_F/\|V_A\|_F\) |
|---:|---:|
| 0.05 | 0.08444% |
| 0.10 | 0.22544% |
| 0.20 | 0.38924% |
| 0.50 | 0.18928% |
| 1.00 | 0.01597% |

At \(q=0.2\,\mathrm{nm}^{-1}\), the \(V_{11,12}\) matrix element changes from \(0.0315861\) to \(0.0290013\) eV nm\(^2\), a relative change of \(-8.18\%\). At \(q=0.5\,\mathrm{nm}^{-1}\), the same element is small in absolute magnitude and its relative change is ill-conditioned; it is not interpreted as a large physical effect.

Derived scales:
\[
k_F=0.250663\,\mathrm{nm}^{-1},\quad
2k_F=0.501326\,\mathrm{nm}^{-1},
\]
\[
E_F=34.694\,\mathrm{meV},\quad k_BT=25.852\,\mathrm{meV}.
\]

## Acceptance checks

- Wavefunction orthonormality maximum absolute error: \(8.30\times10^{-14}\).
- Maximum Hermiticity residual: \(2.67\times10^{-15}\).
- Minimum eigenvalue of all projected matrices: \(0.037328\,\mathrm{eV\,nm^2}>0\).
- Maximum \(|r(q)|\) on the sampled grid: 0.72105.
- Relative matrix change between quadrature orders 720 and 960:
  - \(q=0.1\): \(6.27\times10^{-7}\) (A), \(6.26\times10^{-7}\) (B).
  - \(q=0.2\): \(1.28\times10^{-6}\) (A), \(1.28\times10^{-6}\) (B).
  - \(q=0.5\): \(4.94\times10^{-6}\) (A), \(4.93\times10^{-6}\) (B).

## Interpretation and scope

The A/B gate-stack contrast in the full projected interaction matrix is below 0.4% over the sampled wave-number range. One intersubband cross-channel element has a larger relative change at \(q=0.2\), but its absolute magnitude is small compared with the diagonal density-channel matrix elements.

This is an electrostatic projection benchmark only. It does not compute the second-Born scattering kernel, in/out-scattering cancellation, polarization, linewidth, or absorption. The infinite-square-well envelopes are an illustrative basis, not the self-consistent envelopes used in the Li–Ning calculation. The result therefore establishes the gate-kernel input and its scale; it does not establish a correlation-induced linewidth effect.

## Prior-art reference conditions

Li and Ning, “Effects of electron-electron and electron-phonon scatterings on the linewidths of intersubband transitions in a quantum well,” *Phys. Rev. B* 70, 125309 (2004), DOI: https://doi.org/10.1103/PhysRevB.70.125309, studied the diagonal/non-diagonal second-Born cancellation.

The associated 10 nm GaAs, 300 K, \(10^{12}\,\mathrm{cm}^{-2}\), \(m_1=0.069m_0\), \(m_2=0.078m_0\) reference point is reported in the paper's Fig. 1 caption. The detailed microscopic correlation hierarchy and scattering-rate expressions are also documented in I. Waldmüller, *Intersubband Dynamics in Semiconductor Quantum Wells* (TU Berlin dissertation, 2005), especially Chapters III–IV and Appendix F.

The next calculation must use the complete second-Born diagonal and non-diagonal terms, with the same gate-projected interaction matrix and a clearly stated screening approximation. The Stage A1 projection does not itself justify proceeding to finite-bias or GAA calculations.
