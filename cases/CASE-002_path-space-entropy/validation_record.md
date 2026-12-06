# CASE-002 — Validation Record

**Date:** 2026-12-07  
**Status:** Core derivations checked; selected source metadata verified against Crossref/DataCite; constant-drift Monte Carlo check completed; rough-path theorem verified analytically.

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

## 6. Relative OM / path-KL bridge

A further literature comparison was completed after the initial case draft.

- **Selk (2025), *Reweighting Metric Measure Spaces and Onsager–Machlup*, arXiv:2510.10591:** full text inspected. Theorem 1.2 states that if a measure is reweighted as \(\mu=e^{-V}\mu_0\) with locally uniformly continuous \(V\), then its OM functional shifts by \(+V\). Theorem 1.3 extends this to joint metric and measure reweighting under small-ball assumptions. DOI metadata verified through DataCite.
- **Grong & Sommer (2024), *Most Probable Paths for Anisotropic Brownian Motions on Manifolds*, Foundations of Computational Mathematics:** full text inspected. Their framework measures path probability on the driving Euclidean process and studies curvature/covariance effects; their later developed-process work explicitly distinguishes anti-development path probability from volume distortion of the development map. DOI metadata verified through Crossref.
- **Yasuda et al. (2026), *Covariant Onsager and Onsager–Machlup Principles for Active and Inertial Dynamics*:** full text inspected. The preprint develops coordinate-covariant OP/OMP for active and inertial dynamics and imposes the detailed fluctuation theorem. The text does not formulate the path-space KL identity or Girsanov relative-entropy bridge developed here. DOI metadata verified through Crossref.
- **Kappler & Adhikari (2020), *Stochastic Action for Tubes: Connecting Path Probabilities to Measurement*, Physical Review Research:** bibliographic metadata verified. This work connects small-tube path probabilities to experimentally measurable exit rates.
- **Kappler, Cates & Adhikari (2020), *Sojourn Probabilities in Tubes and Pathwise Irreversibility for Itô Processes*:** bibliographic metadata verified. This work derives small finite-tube sojourn probabilities for state-dependent full-rank diffusion tensors.

### Derived corollary status

The general OM measure-reweighting formula is an established result (Selk, 2025). Applying it to a pair of equivalent path measures gives the relative OM contrast as the negative log Radon–Nikodym derivative, up to the additive OM normalization. When that contrast has an integrable extension to the full path space, its negative expectation under the changed law equals path-space KL.

The constant-drift Brownian example satisfies the required continuity condition because the Girsanov density depends only on endpoint displacement. The Monte Carlo run in `numerical_validation.md` therefore also checks the expectation of the relative OM contrast.

This is a derived application of established results, not a claim of a new general OM transformation theorem.

## 7. Scope of the next theorem problem

The next open mathematical problem is to identify useful, verifiable conditions for state-dependent Girsanov densities under which the relative OM contrast admits an integrable extension in the path topology used for small-tube probabilities. The answer must account for stochastic-integral regularity, diffusion geometry, and possible singularity of path measures.

## 8. Candidate exactness criterion and rough-path extension

- **Salkeld (2022), *Small Ball Probabilities, Metric Entropy and Gaussian Rough Paths*, Journal of Mathematical Analysis and Applications:** full text inspected. It develops small-ball probability bounds for Gaussian rough paths in rough-path metrics. DOI metadata verified through Crossref.
- **Nilssen (2018), *Weak Solutions of Rough Path SDE's via Girsanov*, arXiv:1805.01243:** full text inspected. It proves a Girsanov-type result for SDEs with Brownian and rough-path drivers. DOI metadata verified through DataCite.

The candidate criterion in `regularity_criterion.md` combines the Girsanov log-density, Itô–Stratonovich conversion, exactness of a differential one-form, and Stokes' theorem. The gradient-drift sufficient condition and the nonzero-curl obstruction are derived in the note. This is a mathematical derivation from established ingredients; originality remains unassessed.

The rough-path extension is motivated by the fact that the Stratonovich line integral depends on iterated-integral/area information. Salkeld supplies small-ball foundations for Gaussian rough paths, and Nilssen supplies a Girsanov framework for rough SDEs. Neither source, as inspected here, establishes the proposed OM/KL identity on enhanced rough-path space.


## 9. Enhanced rough-path OM/KL theorem

The new file rough_path_om_kl_theorem.md establishes the following under bounded \(C^3\) drift, constant isotropic nondegenerate diffusion, and step-2 Stratonovich rough-path topology:

1. **Exact reference OM ratio:** for every smooth Cameron–Martin center \(h\in C^2\), the shifted rough-path small-ball ratio is exactly \(\exp[-(4D)^{-1}\int|\dot h|^2]\). The proof uses Salkeld's translation-isometry lemma and the Cameron–Martin formula; integration by parts makes the Cameron–Martin linear functional uniformly small on shrinking rough-path balls.
2. **Continuous Girsanov density:** the logarithmic Radon–Nikodym density is a locally Lipschitz rough-path functional because the Stratonovich integral is a continuous rough integral for \(b\in C_b^3\).
3. **OM reweighting:** Selk's metric-measure reweighting theorem gives the drifted OM functional on smooth Cameron–Martin lifts:
   \[
   OM_P(S_2(h))=\frac1{4D}\int|\dot h-b(h)|^2dt
   +\frac12\int\nabla\cdot b(h)dt+C.
   \]
4. **Relative OM/KL identity:** the relative OM contrast extends continuously to all enhanced paths as the negative Girsanov log-density, and its negative expectation under the drifted law equals path-space KL.

### Prior-art audit

- Salkeld (2022) already proves rough-path translation isometry and Gaussian rough-path small-ball bounds, including a shifted-ball lower bound. The exact smooth-center ratio above is derived by adding a uniform estimate on the Cameron–Martin linear functional.
- Chiusole & Friz (2026) prove a lifted Cameron–Martin theorem for abstract Wiener model spaces, including Gaussian rough-path lifts. This establishes enhanced quasi-invariance; the OM ratio is a separate step.
- Selk (2025) supplies the OM measure-reweighting theorem.
- Maayan (2018) computes OM functionals for additive fractional noise in supremum and first-level Hölder norms. The present construction uses the enhanced rough-path metric and retains second-level area information.

The result is a derived combination of established ingredients. Novelty/priority remains subject to systematic review. No numerical simulation is required for this analytic theorem.


## 10. Close predecessor: Heisenberg-group OM functional

Carfagnini & Gordina (2026), *On the Onsager-Machlup Functional for the Brownian Motion on the Heisenberg Group*, DOI 10.3934/cpaa.2026080, was added to the prior-art audit and its full text inspected.

Their Theorem 5.1 proves an exact OM small-ball ratio for horizontal Brownian motion on the Heisenberg group, using a horizontal semimetric d_H and a horizontalization map K. The OM functional is the Cameron–Martin energy of the horizontal projection. The paper explicitly connects the construction to Lévy area and rough-path theory and identifies extension to broader Carnot groups as future work.

This is a close predecessor for the two-dimensional step-2 lift. The present theorem uses the homogeneous rough-path Hölder metric, treats arbitrary finite-dimensional step-2 geometric lifts, and adds a bounded smooth drift through a continuous Girsanov density and the OM reweighting theorem. The two metric constructions are distinct, so the exact scope of overlap remains part of the novelty review.

## 11. Final analytic validation status

- **Small-ball ratio:** proved for smooth Cameron–Martin centers by combining Salkeld's translation isometry, the Cameron–Martin formula, and a uniform integration-by-parts bound.
- **Girsanov continuity:** proved locally Lipschitz for bounded C^3 drift in step-2 rough-path Hölder topology.
- **OM reweighting:** follows from Selk's theorem because the negative log-density is locally uniformly continuous.
- **KL identity:** follows from Girsanov and invariance of relative entropy under the injective rough-path lift.
- **Numerical validation:** the independent million-path check remains restricted to the constant-drift example. No numerical test is claimed for the analytic rough-path theorem.


## 12. Independent Heisenberg-group consistency check

Carfagnini & Gordina (2026), Theorem 5.1, proves that the OM ratio for horizontal Brownian motion on the Heisenberg group is
\[
\frac{P(d_H(g,\phi)<\varepsilon)}{P(d_H(g,e)<\varepsilon)}
\longrightarrow
\exp\left[-\frac12\|\pi_H(\phi)\|_{H_0(\mathbb R^2)}^2\right].
\]
For the standard Brownian normalization \(D=1/2\), the smooth-center rough-path OM ratio derived in Lemma 1 is
\[
\exp\left[-\frac12\int_0^T|\dot h_t|^2dt\right].
\]
The energy functionals agree on the horizontal Cameron–Martin projection. The underlying path metrics differ: Carfagnini & Gordina use their horizontal semimetric \(d_H\), whereas CASE-002 uses the homogeneous rough-path Hölder metric \(d_\alpha\). This is an independent consistency check of the Cameron–Martin energy normalization in the two-dimensional step-2 setting.

## Additional references for the rough-path theorem

9. Salkeld, W. (2022). Small ball probabilities, metric entropy and Gaussian rough paths. *Journal of Mathematical Analysis and Applications*. https://doi.org/10.1016/j.jmaa.2021.125697
10. Chiusole, G., & Friz, P. K. (2026). Towards abstract Wiener model spaces. *Probability Theory and Related Fields*. https://doi.org/10.1007/s00440-026-01464-2
11. Selk, Z. (2025). Reweighting metric measure spaces and Onsager–Machlup. arXiv:2510.10591. https://doi.org/10.48550/arXiv.2510.10591
12. Maayan, Y. (2018). The Onsager-Machlup functional associated with additive fractional noise. arXiv:1705.08976. https://doi.org/10.48550/arXiv.1705.08976
13. Carfagnini, M., & Gordina, M. (2026). On the Onsager-Machlup functional for the Brownian motion on the Heisenberg group. *Communications on Pure and Applied Analysis*. https://doi.org/10.3934/cpaa.2026080
14. Nilssen, T. (2018). Weak solutions of rough path SDEs via Girsanov. arXiv:1805.01243. https://doi.org/10.48550/arXiv.1805.01243
15. Friz, P. K., & Hairer, M. (2020). A course on rough paths: With an introduction to regularity structures. Springer. https://doi.org/10.1007/978-3-030-41556-3
