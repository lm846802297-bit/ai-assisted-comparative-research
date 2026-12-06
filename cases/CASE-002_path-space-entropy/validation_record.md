# CASE-002 — Validation Record

**Date:** 2026-12-07  
**Status:** Core derivations checked; selected source metadata verified against Crossref/DataCite; empirical simulation not run.

## Mathematical validation

| ID | Claim | Validation | Status |
|---|---|---|---|
| P1 | Girsanov drift-change KL equals half expected squared normalized drift change. | Derived from RN derivative and expectation under changed measure. | Proved under stated absolute-continuity and integrability assumptions. |
| P2 | For \(\sigma=\sqrt{2D}I\), path KL equals \((4D)^{-1}\mathbb E_P\int\|v\|^2dt\). | Substitute constant diffusion matrix in P1. | Proved. |
| P3 | Gibbs tilt minimizes potential expectation plus KL to reference path measure. | Substitute tilted density into KL. | Proved. |
| P4 | Euclidean Schrödinger semigroup has Wiener-measure Feynman–Kac representation. | Matched diffusion generator and potential exponent to \(H/\hbar\). | Standard theorem; source-grounded. |
| P5 | OM functional equals Girsanov log RN derivative. | Compare mathematical objects and formulas. | Rejected; they are related but distinct. |
| P6 | Real-time Feynman weight is a probability density. | Check complex oscillatory weight \(e^{iS/\hbar}\). | Rejected; requires a separate probability construction. |

## Bibliographic verification

DOI records checked through Crossref/DataCite on 2026-12-07; all listed DOI records returned verified.

| Work | DOI | Full text status | Role |
|---|---|---|---|
| Boué & Dupuis (1998), *A variational representation for certain functionals of Brownian motion*, Annals of Probability | 10.1214/aop/1022855876 | Abstract only via CoChat | Brownian log-Laplace variational representation and control-energy cost. |
| Chen, Georgiou & Pavon (2016), *On the Relation Between Optimal Transport and Schrödinger Bridges: A Stochastic Control Viewpoint*, JOTA | 10.1007/s10957-015-0803-z | Full text retrieved | Stochastic control, Schrödinger bridge, and optimal transport connection. |
| Malsom & Pinski (2015), *Rare Events, the Thermodynamic Action and the Continuous-Time Limit* | 10.48550/arXiv.1506.05089 | Full arXiv text retrieved | Critical discussion of a thermodynamic interpretation of a particular Ito–Girsanov pinned-path measure. |
| Galley (2013), *Classical Mechanics of Nonconservative Systems*, PRL | 10.1103/PhysRevLett.110.174301 | Full text retrieved | Hamilton stationary-action principle and boundary/initial-data structure. |
| Datta (2026), *A review on Feynman–Kac path integrals and their connection to various stochastic processes*, Monte Carlo Methods and Applications | 10.1515/mcma-2026-3019 | Abstract only via CoChat | Review of Wiener-measure/Feynman–Kac path-integral connections. |
| Gasteratos & Selk (2026), *On the Onsager-Machlup Functional of the Phi4 Measure*, Journal of Statistical Physics | 10.1007/s10955-026-03602-5 | Full text retrieved | Rigorous small-ball definition of OM functional and its relation to \(\Phi^4\) actions. |
| Huang, Zhou & Duan (2024), *Probability Flow Approach to the Onsager–Machlup Functional for Jump-Diffusion Processes* | 10.48550/arXiv.2409.01340 | Full arXiv text retrieved | OM functional for jump-diffusions; states diffusion OM formula and small-tube interpretation. |
| Zlotchevski & Chen (2025), *Schrödinger Bridge Problem for Jump Diffusions* | 10.48550/arXiv.2411.13765 | Full arXiv text retrieved | Path-space KL bridge extended to jump diffusions. |

## Source-specific findings

- **Huang, Zhou & Duan (2024):** gives the constant-diffusion OM expression with both squared drift mismatch and divergence term; describes OM through small-tube probabilities. This directly supports the distinction from the bare Girsanov RN derivative.
- **Gasteratos & Selk (2026):** defines OM functionals through limiting ratios of small-ball probabilities on metric spaces. For \(\Phi^4_1\), the standard OM functional agrees with the action; the paper also establishes dimension-dependent results for \(\Phi^4\) measures. This is a rigorous modern example of action/measure comparison.
- **Malsom & Pinski (2015):** argues that an Ito–Girsanov expression relative to a free Brownian bridge should not be treated as a thermodynamic path ensemble in their pinned-path setting. This is recorded as a scoped critique, not as a refutation of Girsanov's theorem or the Schrödinger bridge KL formulation.
- **Chen, Georgiou & Pavon (2016):** full text describes the Schrödinger bridge as a stochastic-control formulation and relates it to optimal transport, including zero-noise limits for a Markov prior.
- **Zlotchevski & Chen (2025):** explicitly defines the Schrödinger bridge as minimizing path-space KL relative to a reference path measure with fixed endpoint marginals, and extends the formulation to jump diffusions.

## Reproducibility note

No numerical simulation or empirical benchmark was performed in this case. The constant-drift example is an analytic closed-form check. A future numerical validation should simulate paths under reference and controlled drifts, estimate the log RN derivative, and compare Monte Carlo estimates with \(a^2T/(4D)\), with timestep and sampling-error analysis.

## References

1. Boué, M., & Dupuis, P. (1998). A variational representation for certain functionals of Brownian motion. *The Annals of Probability*, 26(4), 1641–1659. https://doi.org/10.1214/aop/1022855876
2. Chen, Y., Georgiou, T. T., & Pavon, M. (2016). On the relation between optimal transport and Schrödinger bridges: A stochastic control viewpoint. *Journal of Optimization Theory and Applications*, 169, 671–691. https://doi.org/10.1007/s10957-015-0803-z
3. Malsom, P., & Pinski, F. (2015). Rare events, the thermodynamic action and the continuous-time limit. arXiv:1506.05089. https://doi.org/10.48550/arXiv.1506.05089
4. Galley, C. R. (2013). Classical mechanics of nonconservative systems. *Physical Review Letters*, 110, 174301. https://doi.org/10.1103/PhysRevLett.110.174301
5. Datta, S. (2026). A review on Feynman–Kac path integrals and their connection to various stochastic processes. *Monte Carlo Methods and Applications*. https://doi.org/10.1515/mcma-2026-3019
6. Gasteratos, I., & Selk, Z. (2026). On the Onsager-Machlup functional of the Phi4 measure. *Journal of Statistical Physics*, 193, 45. https://doi.org/10.1007/s10955-026-03602-5
7. Huang, Y.-F., Zhou, X., & Duan, J. (2024). Probability flow approach to the Onsager–Machlup functional for jump-diffusion processes. arXiv:2409.01340. https://doi.org/10.48550/arXiv.2409.01340
8. Zlotchevski, A., & Chen, L. (2025). Schrödinger bridge problem for jump diffusions. arXiv:2411.13765. https://doi.org/10.48550/arXiv.2411.13765
