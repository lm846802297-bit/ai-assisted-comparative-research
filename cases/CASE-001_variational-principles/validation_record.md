# CASE-001 — Validation Record

**Date:** 2026-12-07  
**Status:** Initial mathematical and bibliographic validation completed for the claims listed below.

## 1. Mathematical checks

| ID | Claim | Check performed | Result | Status |
|---|---|---|---|---|
| V1 | Gibbs free-energy excess equals \(\beta^{-1}\) KL to Gibbs measure. | Direct substitution of Gibbs density into KL; non-negativity and equality condition. | Identity derived in `formal_derivations.md`. | Proved in this note |
| V2 | Bayesian negative ELBO differs from posterior KL by negative log evidence. | Expand \(\log p(\theta\mid D)=\log p(D,\theta)-\log p(D)\). | \(\mathcal F_{VI}=KL(q\Vert p(\theta\mid D))-\log p(D)\). | Proved in this note |
| V3 | Population MLE maximizes expected log-likelihood iff it minimizes \(KL(P_*\Vert P_\theta)\). | Expand KL and isolate entropy term independent of \(\theta\). | Exact under common dominating measure and integrability. | Proved in this note |
| V4 | Hamilton's principle is stationary action, not generally a minimization principle. | First variation with fixed endpoint variations; Euler-Lagrange derivation. | \(\delta S=0\); nature of stationary point depends on problem. | Standard variational calculus |
| V5 | All four frameworks are mathematically equivalent. | Contrast admissible spaces, functionals, and optimality conditions. | Rejected; only specified pairs have exact identities. | Refuted |

## 2. Bibliographic verification

DOIs checked against Crossref through CoChat citation verification on 2026-12-07. All five records returned **verified**.

| Work | DOI | Use in this case | Record |
|---|---|---|---|
| Gottwald & Braun (2020), *The two kinds of free energy and the Bayesian revolution*, PLoS Computational Biology | 10.1371/journal.pcbi.1008420 | Distinguishes thermodynamic and variational free energy; discusses their formal relation. | Crossref verified |
| Friston et al. (2023), *The free energy principle made simpler but not too simple*, Physics Reports | 10.1016/j.physrep.2023.07.001 | Derivation of FEP from stochastic dynamics; connects Bayesian inference and least-action paths. | Crossref verified |
| Aguilera et al. (2022), *How particular is the physics of the free energy principle?*, Physics of Life Reviews | 10.1016/j.plrev.2021.11.001 | Analyzes assumptions and scope of FEP derivations in weakly coupled linear stochastic systems. | Crossref verified |
| Jordan et al. (1999), *An Introduction to Variational Methods for Graphical Models*, Machine Learning | 10.1023/A:1007665907178 | Foundational treatment of variational methods for inference and learning in graphical models. | Crossref verified |
| Guilmeau et al. (2024), *On variational inference and maximum likelihood estimation with the λ-exponential family*, Foundations of Data Science | 10.3934/fods.2024011 | Shows modern theoretical links between VI and MLE; discusses KL and moment matching. | Crossref verified |

## 3. Full-text inspection notes

- Gottwald & Braun (2020): full text retrieved. It explicitly says variational free energy is not identical to Helmholtz free energy, while the two can be formally related; it also distinguishes two uses of free energy in intelligent-agent models.
- Friston et al. (2023): full text retrieved. It describes the FEP derivation from stochastic dynamics, Bayesian inference, and least-action paths. The authors characterize the principle as a mathematical description under a particular system definition, and distinguish a general principle from a specific generative model.
- Aguilera et al. (2022): full text retrieved. It identifies restrictive assumptions in a class of weakly coupled linear stochastic systems and questions broad generality of some FEP derivations. This supports the need to record assumptions explicitly.
- Guilmeau et al. (2024): full text retrieved. It states that VI and MLE are distinct optimization tasks and describes their relationship via KL and moment-matching conditions in exponential-family settings.
- Jordan et al. (1999): bibliographic record verified; full text not inspected in this pass.

## 4. Sources

1. Gottwald, S., & Braun, D. A. (2020). The two kinds of free energy and the Bayesian revolution. *PLoS Computational Biology*, 16(12), e1008420. https://doi.org/10.1371/journal.pcbi.1008420
2. Friston, K., Da Costa, L., Sajid, N., Heins, C., Ueltzhöffer, K., Pavliotis, G. A., & Parr, T. (2023). The free energy principle made simpler but not too simple. *Physics Reports*, 1024, 1–29. https://doi.org/10.1016/j.physrep.2023.07.001
3. Aguilera, M., Millidge, B., Tschantz, A., & Buckley, C. L. (2022). How particular is the physics of the free energy principle? *Physics of Life Reviews*, 40, 24–50. https://doi.org/10.1016/j.plrev.2021.11.001
4. Jordan, M. I., Ghahramani, Z., Jaakkola, T. S., & Saul, L. K. (1999). An introduction to variational methods for graphical models. *Machine Learning*, 37, 183–233. https://doi.org/10.1023/A:1007665907178
5. Guilmeau, T., Chouzenoux, E., & Elvira, V. (2024). On variational inference and maximum likelihood estimation with the λ-exponential family. *Foundations of Data Science*, 6(4), 591–623. https://doi.org/10.3934/fods.2024011
6. Galley, C. R. (2013). Classical mechanics of nonconservative systems. *Physical Review Letters*, 110, 174301. https://doi.org/10.1103/PhysRevLett.110.174301

## 5. Remaining validation

- Inspect the full text of Jordan et al. (1999) and Galley (2013) for the exact claims used.
- Verify the page range and issue metadata for each record against publisher pages before manuscript submission.
- Add a worked finite-dimensional numerical example (e.g. Gaussian prior and likelihood) to demonstrate the VI-Gibbs identity computationally.
- Add a path-space example only after specifying the reference measure and stochastic dynamics.
- No new theorem or empirical superiority claim is made from this case study.
