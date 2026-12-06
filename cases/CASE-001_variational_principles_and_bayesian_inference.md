# CASE-001 — Variational Principles, Bayesian Inference, and Stochastic Path Actions

**Version:** 0.1  
**Date:** 2026-12-07  
**Status:** Source-grounded calibration case; mathematical derivations checked symbolically  
**Role in the project:** Known-positive and hard-negative benchmark for the comparison method  
**Novelty status:** No new physical theorem is claimed in this case.

## 1. Research question

What exact mathematical relations connect Hamilton's principle of stationary action; variational Bayesian inference and the free-energy principle (FEP); Onsager–Machlup (OM) path actions for stochastic differential equations; and variational inference over probability measures on path space?

The purpose is to test whether a structured comparison can distinguish a shared variational syntax from a formal identity, a probabilistic representation, and a valid theorem-transfer relation.

## 2. Executive result

The comparison yields four distinct findings.

- **Bayesian variational inference:** minimizing the variational free-energy functional is exactly equivalent to minimizing the KL divergence from the variational density to the posterior, up to the data log-evidence constant.
- **FEP and variational inference:** the perceptual/inference component of the FEP uses this variational-inference objective. The broader FEP adds a dynamical and physical interpretation whose assumptions must be assessed separately.
- **Stochastic path inference:** for a diffusion with constant additive noise, the Onsager–Machlup functional gives the path-space MAP objective under the standard tube-probability formulation. Its divergence term matters.
- **Hamilton's principle:** sharing a variational form does not establish logical or physical equivalence with Bayesian inference. The 2024 paper by Radomski and Dołęga directly analyzes this claim and argues for a weaker analogy rather than equivalence.

A fifth finding is a useful hard-negative example: the squared drift-residual functional and the Onsager–Machlup functional have different Euler–Lagrange equations for a nonlinear drift. A symbolic calculation below verifies this explicitly.

This case therefore validates the method's ability to recover known relations and reject an attractive but invalid identification. It does not establish that the proposed AI-assisted method is superior to existing methods.

## 3. Independent representations of the theories

### 3.1 Hamilton's principle

For an admissible trajectory \(q:[t_0,t_1]\to M\), define

\[
S_H[q]=\int_{t_0}^{t_1}L(q(t),\dot q(t),t)\,dt.
\]

Hamilton's principle requires stationarity under admissible variations with fixed endpoints:

\[
\delta S_H[q]=0.
\]

For a regular Lagrangian this yields the Euler–Lagrange equations,

\[
\frac{d}{dt}\frac{\partial L}{\partial \dot q}
-\frac{\partial L}{\partial q}=0.
\]

The variational object is a trajectory. The criterion is stationarity; a stationary path need not be a global minimum. The Lagrangian carries the physical model's dynamical semantics.

### 3.2 Variational Bayesian inference

Let \(y\) denote observations, \(z\) latent variables, and \(p(y,z)=p(y\mid z)p(z)\) a joint model. Let \(q(z)\) belong to a chosen family \(\mathcal Q\). Define

\[
\mathcal F[q]
=\mathbb E_q[\log q(z)-\log p(y,z)].
\]

Using Bayes' rule,

\[
\begin{aligned}
D_{\mathrm{KL}}\!\left(q(z)\,\|\,p(z\mid y)\right)
&=\mathbb E_q\!\left[
\log q(z)-\log p(z\mid y)
\right]\\
&=\mathbb E_q[\log q(z)-\log p(y,z)]
+\log p(y).
\end{aligned}
\]

Therefore,

\[
\boxed{
\mathcal F[q]
=
D_{\mathrm{KL}}\!\left(q(z)\,\|\,p(z\mid y)\right)
-\log p(y)
}
\]

and, since \(\log p(y)\) is constant with respect to \(q\),

\[
q^\star=\arg\min_{q\in\mathcal Q}\mathcal F[q]
=\arg\min_{q\in\mathcal Q}
D_{\mathrm{KL}}\!\left(q\,\|\,p(\cdot\mid y)\right).
\]

Equivalently, maximizing the ELBO is minimizing the variational free energy. This is an exact objective identity, not merely a resemblance between two optimization problems. The result assumes the relevant densities and KL divergence are well-defined.

### 3.3 Free-energy principle

In its inference formulation, the FEP uses a generative model and a variational density over hidden or external states. The variational free energy can be written as a complexity term plus an accuracy term, or as a KL divergence to the posterior plus surprisal/model evidence.

At this level, the inference objective is the variational-Bayes identity above. The broader FEP adds claims about dynamical systems, system boundaries, Markov blankets, non-equilibrium steady states, and the interpretation of internal dynamics as inference. Those additional claims are not consequences of the KL identity alone.

The comparison therefore assigns two separate records:

- FEP-as-inference objective: exact correspondence with variational Bayesian inference under the stated generative model.
- FEP-as-general physical principle: a separate dynamical claim requiring its own assumptions and evidence.

### 3.4 Onsager–Machlup path action

Consider the Itô diffusion

\[
dX_t=b(X_t)\,dt+\sigma\,dW_t,
\]

where \(\sigma>0\) is constant and scalar for the one-dimensional example below. For a sufficiently regular candidate path \(\psi\), the standard Onsager–Machlup functional is

\[
S_{\mathrm{OM}}[\psi]
=
\frac12\int_0^T
\left[
\frac{|\dot\psi(t)-b(\psi(t))|^2}{\sigma^2}
+\nabla\!\cdot b(\psi(t))
\right]dt.
\]

Under the relevant regularity assumptions and the path-space MAP/tube-probability definition, minimizing this functional characterizes the most probable path subject to the specified endpoint and path constraints.

The divergence term is part of the path-probability functional. The residual-square term alone is not generally the correct continuous-time MAP objective. Bröcker (2018) analyzes this distinction in variational data assimilation. Huang, Zhou, and Duan (2025) derive OM functionals for jump-diffusion processes, extending the stochastic-action framework beyond the basic diffusion case.

### 3.5 Variational inference on path space

Let \(\mathcal X\) be a path space, \(\mu\) a specified reference probability measure, and \(S_y:\mathcal X\to\mathbb R\cup\{+\infty\}\) an action-like negative log unnormalized posterior. Suppose

\[
Z_y=\int_{\mathcal X}e^{-S_y(x)}\,\mu(dx)
\in(0,\infty),
\]

and define the posterior path measure

\[
\Pi_y(dx)=Z_y^{-1}e^{-S_y(x)}\,\mu(dx).
\]

For any probability measure \(Q\ll\mu\) for which the terms are finite,

\[
\begin{aligned}
D_{\mathrm{KL}}(Q\|\Pi_y)
&=\int_{\mathcal X}
\log\!\left(\frac{dQ}{d\Pi_y}\right)dQ\\
&=\mathbb E_Q[S_y]
+D_{\mathrm{KL}}(Q\|\mu)
+\log Z_y.
\end{aligned}
\]

Hence

\[
\boxed{
\arg\min_Q D_{\mathrm{KL}}(Q\|\Pi_y)
=
\arg\min_Q
\left\{
\mathbb E_Q[S_y]+D_{\mathrm{KL}}(Q\|\mu)
\right\}.
}
\]

If the admissible family contains \(\Pi_y\), the minimum is attained at \(Q=\Pi_y\). If the family is restricted, the solution is the KL projection of the posterior path measure onto that family.

This is the precise bridge between an action-weighted path measure and variational inference over distributions on paths. The objective contains both expected action and a relative-entropy term. Minimizing the action alone and minimizing a KL divergence over path distributions are different optimization problems.

The identity is a standard Gibbs variational identity, included here as a known-positive benchmark rather than claimed as a new theorem.

## 4. Typed relation matrix

| Pair | Relation type | What is established | What is not licensed |
|---|---|---|---|
| Variational Bayes ↔ posterior KL | Exact objective identity | Free energy equals posterior KL minus log evidence. | Equivalence of every physical interpretation built around free energy. |
| FEP inference objective ↔ variational Bayes | Exact objective correspondence | The passive inference functional is a variational-Bayes objective for the specified generative model. | The general physical claim that every suitable dynamical system literally performs Bayesian inference. |
| Hamilton principle ↔ variational Bayes | Formal variational analogy | Both use optimization/stationarity over functionals. | Logical equivalence, shared empirical scope, or theorem transfer without a model-specific mapping. |
| OM action ↔ stochastic path MAP | Probabilistic action representation | The OM functional characterizes the path-space MAP objective under its assumptions. | Replacing it with an arbitrary squared-residual functional. |
| Path-space VI ↔ Gibbs posterior | Exact KL variational identity | KL minimization equals expected action plus relative entropy to the reference measure, up to normalization. | Dropping the reference measure or entropy term. |
| Hamilton action ↔ OM action | Model-dependent action correspondence | Both are functionals on paths and may share variational machinery. | A universal identity between mechanical action and negative log path probability. |

## 5. Hard-negative test: energy functional versus Onsager–Machlup functional

Consider the one-dimensional diffusion

\[
dX_t=b(X_t)\,dt+\sigma\,dW_t,
\qquad b(x)=-x^3.
\]

The residual-square energy functional is

\[
S_E[\psi]
=
\frac{1}{2\sigma^2}
\int_0^T(\dot\psi+\psi^3)^2\,dt.
\]

The Onsager–Machlup functional is

\[
\begin{aligned}
S_{\mathrm{OM}}[\psi]
&=S_E[\psi]+\frac12\int_0^T b'(\psi(t))\,dt\\
&=S_E[\psi]-\frac32\int_0^T\psi(t)^2\,dt.
\end{aligned}
\]

For fixed endpoints, the Euler–Lagrange equation of the residual-square functional is

\[
\boxed{\ddot\psi-3\psi^5=0.}
\]

The Euler–Lagrange equation of the Onsager–Machlup functional is

\[
\boxed{\ddot\psi-3\psi^5+3\sigma^2\psi=0.}
\]

The equations differ for \(\sigma>0\) and nonzero paths. Thus the two functionals do not generally select the same stationary trajectories or MAP paths.

For comparison, if \(b(x)=ax+c\), then \(b'(x)=a\) is constant and the divergence correction contributes only \(aT/2\) on a fixed interval. In that special case the correction is path-independent and does not change the stationary paths. Constant divergence is therefore a sufficient condition for the two objectives to have the same extrema under fixed time endpoints.

This is a useful hard-negative pair: two expressions that look like action/cost functionals can differ in a term that changes the variational equations.

## 6. Symbolic validation

The Euler–Lagrange equations above were checked with an independent SymPy script.

- Script: code/case001/check_om_euler_lagrange.py
- Environment: Python 3.13.5, SymPy 1.14.0
- Platform: Linux x86_64, AMD EPYC 9V74 CPU
- Command: python code/case001/check_om_euler_lagrange.py
- Source SHA-256: d5c2cc2df52787a9b0b078e7675b9b76582a21f0a25320cde916703f66071701
- Native output: data/CASE-001_symbolic_check_output.txt
- Execution record: provenance/CASE-001_validation.md

The script checks the general Euler–Lagrange identities, substitutes the nonlinear drift b(x)=-x^3, verifies the two distinct equations, and checks the path-independent correction for affine drift. It does not simulate stochastic trajectories or establish a numerical path-MAP result.

## 7. Methodological refinement produced by the case

The initial comparison schema needs four explicit fields whenever a variational theory is represented:

1. **Variational object:** what is varied—trajectory, probability density, path measure, control, parameter vector, or field.
2. **Objective type:** stationarity, local/global minimum, maximum, or constrained saddle condition.
3. **Admissible domain:** function space, support, regularity, boundary/endpoint conditions, and allowed variations.
4. **Reference measure:** the measure relative to which any probability density or action-weighted path measure is defined.

A fifth field should record the **interpretation map** from the mathematical object to the physical or empirical system.

### Reference-measure closure rule

A proposed identification of an action \(S\) with a negative log probability is complete only after specifying the reference measure \(\mu\) and normalization:

\[
\Pi(dx)=Z^{-1}e^{-S(x)}\mu(dx).
\]

If a new reference measure is used with \(d\mu'=r\,d\mu\), the same probability measure is represented by

\[
\Pi(dx)=Z^{-1}e^{-[S(x)+\log r(x)]}\mu'(dx).
\]

Thus the symbolic action alone does not determine a probability measure. The reference measure is part of the mathematical structure being compared.

This rule is a methodological requirement derived from the Radon–Nikodym identity; it is not presented as a new mathematical theorem.

## 8. Prior-art and originality assessment

This case is already well represented in the literature. Its contribution to the project is methodological calibration.

- **Blei, Kucukelbir, and McAuliffe (2017)** give the standard KL/ELBO formulation of variational inference.
- **Bröcker (2018)** directly distinguishes the Onsager–Machlup functional from the residual-square energy functional in stochastic variational data assimilation and explains why the latter does not generally give the SDE MAP path.
- **Millidge, Seth, and Buckley (2021)** provide a mathematical walkthrough of the FEP and its relation to variational Bayesian inference.
- **Aguilera et al. (2021)** examine assumptions required for the physical interpretation of the FEP in weakly coupled stochastic systems.
- **Friston et al. (2023)** derive the FEP from random dynamical systems and discuss its Bayesian and variational-action formulations.
- **Radomski and Dołęga (2024)** directly analyze the claimed relationship between FEP and Hamilton's principle, distinguishing a strong equivalence reading from a weaker analogy reading. Their conclusion supports the weaker reading.
- **Vargas et al. (ICLR 2024)** connect optimal transport and variational inference through divergences on path space and controlled diffusions.
- **Huang, Zhou, and Duan (2025)** derive Onsager–Machlup functionals for jump-diffusion processes.

### Originality boundary

The following are established prior results and cannot be claimed as original discoveries of this project:

- the KL/ELBO identity for variational inference;
- the variational-Bayes interpretation of the FEP inference objective;
- the OM functional as the stochastic path-MAP action;
- the distinction between OM and residual-square energy functionals;
- path-space divergence connections between variational inference and stochastic control;
- the debate over whether FEP is equivalent or merely analogous to Hamilton's principle.

The project-specific methodological refinement is the use of a typed comparison record that makes the variational object, objective type, admissible domain, reference measure, and interpretation map mandatory before assigning an equivalence or transfer label. Its effectiveness remains to be evaluated against baselines.

## 9. Case verdict

| Check | Result |
|---|---|
| Primary-source grounding | Pass for the cited works listed below; full systematic review remains open. |
| Theory representations | Pass for the five formulations compared here. |
| Relation typing | Pass: exact identity, probabilistic action representation, analogy, and hard-negative distinction are separated. |
| Mathematical derivation | Pass for the KL identity, Gibbs identity, and Euler–Lagrange comparison. |
| Independent symbolic check | Pass for the stated equations. |
| Empirical validation | Not applicable to this mathematical calibration case. |
| Novel scientific discovery | None claimed. |
| Methodological value | Pass as a calibration case; the comparison schema is refined. |

## 10. Sources

1. Blei, D. M., Kucukelbir, A., & McAuliffe, J. D. (2017). Variational Inference: A Review for Statisticians. *Journal of the American Statistical Association*. [https://doi.org/10.1080/01621459.2017.1285773](https://doi.org/10.1080/01621459.2017.1285773)
2. Bröcker, J. (2018). What is the correct cost functional for variational data assimilation? *Climate Dynamics*. [https://doi.org/10.1007/s00382-018-4146-y](https://doi.org/10.1007/s00382-018-4146-y)
3. Millidge, B., Seth, A. K., & Buckley, C. L. (2021). A Mathematical Walkthrough and Discussion of the Free Energy Principle. [https://doi.org/10.48550/arXiv.2108.13343](https://doi.org/10.48550/arXiv.2108.13343)
4. Aguilera, M., Millidge, B., Tschantz, A., & Buckley, C. (2021). How particular is the physics of the free energy principle? *Physics of Life Reviews*. [https://doi.org/10.1016/j.plrev.2021.11.001](https://doi.org/10.1016/j.plrev.2021.11.001)
5. Friston, K., Da Costa, L., Sajid, N., Heins, C., Ueltzhöffer, K., Pavliotis, G. A., & Parr, T. (2023). The free energy principle made simpler but not too simple. *Physics Reports*. [https://doi.org/10.1016/j.physrep.2023.07.001](https://doi.org/10.1016/j.physrep.2023.07.001)
6. Radomski, B. M., & Dołęga, K. (2024). Forced Friends: Why the Free Energy Principle Is Not the New Hamilton's Principle. *Entropy*, 26(9), 797. [https://doi.org/10.3390/e26090797](https://doi.org/10.3390/e26090797)
7. Vargas, F., Padhy, S., Blessing, D., & Nüsken, N. (2024). Transport meets Variational Inference: Controlled Monte Carlo Diffusions. *ICLR 2024*. [https://doi.org/10.48550/arXiv.2307.01050](https://doi.org/10.48550/arXiv.2307.01050)
8. Huang, Y., Zhou, X., & Duan, J. (2025). Probability Flow Approach to the Onsager–Machlup Functional for Jump-Diffusion Processes. *SIAM Journal on Applied Mathematics*, 85(2), 524–547. [https://doi.org/10.1137/24M1689259](https://doi.org/10.1137/24M1689259)

DOI metadata for these eight records was checked against the connected scholarly citation registry on 2026-12-07. The full-text basis differs by source; the Bröcker, Blei, Millidge, Friston, Aguilera, Vargas, and Huang texts were retrieved for analysis, while the Radomski–Dołęga paper was checked through its publisher full text on the web.

## 11. Next research step

Use CASE-001 as the calibration benchmark for the method. The next case should be selected from a research area where the user already has primary mathematical results, so the workflow can be tested on a genuine transfer problem rather than another familiar textbook correspondence. Candidate domains include diffusion/interface Green functions, stochastic capture, and variational control.