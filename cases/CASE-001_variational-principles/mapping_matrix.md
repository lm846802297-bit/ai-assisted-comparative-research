# CASE-001 — Mapping Matrix and Mismatch Ledger

## Theory representations

| Feature | Hamilton action | Maximum likelihood | Bayesian variational inference | Gibbs free energy |
|---|---|---|---|---|
| Admissible object | Trajectory \(x(t)\) | Parameter \(\theta\) | Density \(q(\theta,z)\) in family \(\mathcal Q\) | Probability measure \(q\) |
| Functional | \(S[x]=\int Ldt\) | \(-\sum_i\log p_\theta(x_i)\) | \(\mathbb E_q[\log q-\log p(D,\theta)]\) | \(\mathbb E_q[E]-\beta^{-1}H(q)\) |
| Condition | \(\delta S=0\) | Global/local maximum likelihood | Minimize negative ELBO / KL | Minimize free energy |
| Output | Equation of motion / stationary path | Point estimator | Approximate posterior | Gibbs equilibrium measure |
| Geometry | Path space / calculus of variations | Parameter space | Probability simplex or density family | Probability-measure space |
| Key assumptions | Smooth Lagrangian, endpoint constraints | Model, sampling, identifiability/integrability as needed | Joint model, posterior, admissible variational family | Finite partition function and admissible measures |

## Explicit mapping: VI to Gibbs

| Bayesian object | Gibbs object | Mapping |
|---|---|---|
| Parameter/latent variable \(\theta\) | Microstate \(x\) | Identity of sample space |
| Joint density \(p(D,\theta)\) | Unnormalized Boltzmann weight | \(e^{-E_D(\theta)}\) |
| Energy | Negative log joint | \(E_D(\theta)=-\log p(D,\theta)\) |
| Inverse temperature | Unit scale | \(\beta=1\) |
| Partition function | Model evidence | \(Z=p(D)\) |
| Gibbs measure | Bayesian posterior | \(\pi(\theta)=p(\theta\mid D)\) |
| Free-energy functional | Negative ELBO | \(\mathcal F[q]=\mathbb E_q[-\log p(D,\theta)]-H(q)\) |
| KL excess free energy | Posterior approximation gap | \(\mathcal F[q]+\log p(D)=\mathrm{KL}(q\Vert p(\theta\mid D))\) |

This is an exact formal identification, conditional on the specified measure and normalization.

## Explicit mapping: MLE to population KL

| Statistical object | KL object |
|---|---|
| Data-generating distribution \(P_*\) | First argument of KL |
| Model \(P_\theta\) | Second argument of KL |
| Expected log-likelihood | Negative cross-entropy |
| Entropy of \(P_*\) | Additive constant independent of \(\theta\) |
| MLE optimizer | KL projection optimizer |

## Mismatch ledger

1. **Stationary versus minimum:** Hamilton's principle requires stationarity; Gibbs/VI objectives are minimized. A stationary action need not be a minimum.
2. **Path versus distribution:** a path is an element of trajectory space; a variational posterior is a probability measure over latent/parameter space.
3. **Complex versus positive weights:** real-time path-integral weights \(e^{iS/\hbar}\) are oscillatory, not probability densities. A Gibbs/KL interpretation needs a positive normalized measure; Euclidean continuation or stochastic-process constructions add assumptions.
4. **Point estimate versus posterior:** MLE returns a parameter estimate; VI returns an approximate distribution. The latter retains uncertainty and is affected by the prior and variational family.
5. **Thermodynamic versus variational free energy:** related through KL identities under a common formalism, yet the physical interpretation and variables differ. Gottwald & Braun (2020) explicitly distinguish notions of free energy and clarify their formal relations.
6. **Empirical versus population objective:** the population MLE-KL identity is clean. For finite continuous samples, use empirical cross-entropy rather than naively writing KL from a singular empirical measure to a continuous model density.

## Candidate mapping status

- VI ↔ Gibbs: **proved exact identity**.
- MLE ↔ population KL: **standard exact characterization**.
- MLE ↔ VI: **related objectives; not identical in general**.
- Hamilton ↔ Gibbs/VI/MLE: **shared variational architecture; formal bridge open**.
