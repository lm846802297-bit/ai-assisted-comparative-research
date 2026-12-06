# CASE-001 — Formal Derivations

## 1. Gibbs variational principle

Let \((\mathcal X,\mu)\) be a measurable space, let \(E:\mathcal X\to\mathbb R\cup\{+\infty\}\), and let \(\beta>0\). Assume the partition function
\[
Z_\beta=\int_{\mathcal X}e^{-\beta E(x)}\,\mu(dx)
\]
is finite and nonzero. Define the Gibbs probability measure
\[
\pi_\beta(dx)=Z_\beta^{-1}e^{-\beta E(x)}\mu(dx).
\]
For an admissible probability density \(q=dQ/d\mu\), define
\[
H_\mu(q)=-\int q\log q\,d\mu,\qquad
\mathcal F_\beta[q]=\int qE\,d\mu-\beta^{-1}H_\mu(q).
\]

### Theorem 1 — Gibbs variational identity

For every admissible density \(q\),
\[
\boxed{
\mathcal F_\beta[q]
= -\beta^{-1}\log Z_\beta
+\beta^{-1}\mathrm{KL}(Q\Vert\Pi_\beta).
}
\]
Consequently,
\[
\mathcal F_\beta[q]\geq -\beta^{-1}\log Z_\beta,
\]
with equality if and only if \(Q=\Pi_\beta\) (up to equality almost everywhere).

### Proof

Since
\[
\log\frac{d\Pi_\beta}{d\mu}
=-\beta E-\log Z_\beta,
\]
we have
\[
\begin{aligned}
\mathrm{KL}(Q\Vert\Pi_\beta)
&=\int q\log\frac{q}{Z_\beta^{-1}e^{-\beta E}}\,d\mu\\
&=\int q\log q\,d\mu
+\beta\int qE\,d\mu+\log Z_\beta\\
&=-H_\mu(q)+\beta\mathbb E_q[E]+\log Z_\beta.
\end{aligned}
\]
Dividing by \(\beta\) and rearranging gives the identity. Non-negativity of KL gives the inequality, and KL vanishes exactly when the measures agree. \(\square\)

This is the exact bridge between Gibbs free-energy minimization and KL minimization. It is a standard Gibbs variational principle, not a new theorem claimed by this project.

## 2. Bayesian variational inference as a Gibbs variational problem

Let data be \(D\), parameter be \(\theta\), prior density \(p(\theta)\), and likelihood \(p(D\mid\theta)\). Define
\[
p(D,\theta)=p(D\mid\theta)p(\theta),\quad
p(D)=\int p(D,\theta)\,d\theta,\quad
p(\theta\mid D)=\frac{p(D,\theta)}{p(D)}.
\]
For an admissible approximation \(q(\theta)\), define negative ELBO / variational free energy
\[
\mathcal F_{\mathrm{VI}}[q]
=\mathbb E_q[\log q(\theta)-\log p(D,\theta)].
\]
Then
\[
\begin{aligned}
\mathrm{KL}(q\Vert p(\theta\mid D))
&=\mathbb E_q\left[\log q-\log p(D,\theta)+\log p(D)\right]\\
&=\mathcal F_{\mathrm{VI}}[q]+\log p(D).
\end{aligned}
\]
Therefore
\[
\boxed{
\mathcal F_{\mathrm{VI}}[q]
=\mathrm{KL}(q\Vert p(\theta\mid D))-\log p(D).
}
\]
Minimizing \(\mathcal F_{\mathrm{VI}}\) over a variational family \(\mathcal Q\) is equivalent to minimizing \(\mathrm{KL}(q\Vert p(\theta\mid D))\) over the same family. If \(\mathcal Q\) contains the exact posterior, the minimum is attained at the posterior and equals \(-\log p(D)\). If \(\mathcal Q\) is restricted, the residual minimum is the best approximation error within that family.

To match the Gibbs form, set \(\beta=1\), base measure \(d\theta\), and energy \(E_D(\theta)=-\log p(D,\theta)\). The Gibbs density is exactly the posterior and the partition function is the evidence.

**Interpretive condition:** the identification is mathematical and depends on the chosen parameter measure and density convention. The thermodynamic interpretation of the parameter distribution requires additional modelling assumptions.

## 3. Maximum likelihood and KL divergence

Let the data-generating distribution be \(P_*\) and model family \(\{P_\theta\}\), with densities \(p_*(x)\) and \(p_\theta(x)\) relative to a common dominating measure. The population negative log-likelihood risk is
\[
R(\theta)=-\mathbb E_{P_*}[\log p_\theta(X)].
\]
The KL divergence is
\[
\mathrm{KL}(P_*\Vert P_\theta)
=\mathbb E_{P_*}\left[\log\frac{p_*(X)}{p_\theta(X)}\right]
= -H(P_*)+R(\theta).
\]
Since \(H(P_*)\) is independent of \(\theta\),
\[
\boxed{
\arg\max_\theta\mathbb E_{P_*}[\log p_\theta(X)]
=\arg\min_\theta\mathrm{KL}(P_*\Vert P_\theta).
}
\]
For an i.i.d. sample \(x_{1:n}\), empirical MLE minimizes empirical cross-entropy
\[
-\frac1n\sum_{i=1}^n\log p_\theta(x_i),
\]
equivalently empirical KL from the empirical distribution to the model, with the empirical entropy term independent of \(\theta\) for discrete data. For continuous observations the empirical measure is singular with respect to a continuous model density, so the cross-entropy formulation is the safe finite-sample statement. The population KL identity is the clean measure-theoretic statement.

MLE and VI therefore share a KL-based optimization language in important settings, but their variables and targets differ: MLE optimizes \(\theta\); VI optimizes a distribution \(q\) over latent variables or parameters to approximate a posterior. A prior and entropy term enter VI explicitly.

## 4. Hamilton's stationary-action principle

For paths \(x:[t_0,t_1]\to\mathbb R^n\) with fixed endpoints, define
\[
S[x]=\int_{t_0}^{t_1}L(x(t),\dot x(t),t)\,dt.
\]
Hamilton's principle requires
\[
\delta S[x]=0
\]
for admissible variations \(\eta(t)\) satisfying \(\eta(t_0)=\eta(t_1)=0\). Under the usual smoothness assumptions, this yields the Euler-Lagrange equations
\[
\frac{d}{dt}\frac{\partial L}{\partial\dot x_i}
-\frac{\partial L}{\partial x_i}=0.
\]
The relation is **stationarity**, not generic minimization. A stationary path may be a minimum, maximum, or saddle, depending on the system and path. The admissible objects are trajectories, not probability densities over parameters.

Thus the direct commonality with MLE/VI/Gibbs is a broad variational architecture: select an admissible object by a functional condition. The mathematical structures are distinct until a specific map between path space and probability space is constructed.

## 5. Relation table and transfer boundary

| Pair | Shared object | Exact relation | Transfer licensed |
|---|---|---|---|
| VI ↔ Gibbs free energy | Probability density / measure | Negative ELBO equals KL to posterior minus log evidence; posterior is Gibbs measure for negative log joint at \(\beta=1\). | Gibbs variational identity transfers directly to VI. |
| MLE ↔ population KL | Parameterized probability model | Expected log-likelihood maximization equals \(\mathrm{KL}(P_*\Vert P_\theta)\) minimization. | KL projection results apply under stated integrability and model assumptions. |
| MLE ↔ VI | Probability models | Both can involve KL/cross-entropy objectives, but optimize different objects and targets. | Only result-specific transfers; no blanket equivalence. |
| Action ↔ probability free energy | Functional and admissible space | Both are variational, but action is a path functional; free energy is a functional of a distribution. | None without a separately defined path-space probability construction. |

## 6. Candidate extension: path-space bridge

A possible research extension is to define a probability measure over paths, for example through a stochastic process or Euclidean path-integral construction, and compare its relative-entropy functional with an action-like functional. Such a bridge requires explicit assumptions about noise, reference path measure, boundary conditions, and the relation between action and log path probability. It must be treated as a new case study, not inferred from the shared word "variational".

## 7. Case-study conclusion

The comparison yields one exact, reusable theorem family (Gibbs variational identity), one statistical KL characterization of MLE, and one weaker structural analogy with Hamilton's principle. The methodological discovery is the disciplined separation of these relation types and their transfer conditions.
