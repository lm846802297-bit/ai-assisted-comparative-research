# CASE-001 — Worked Gaussian Example

This example checks the Bayesian-VI/Gibbs identity with a conjugate one-dimensional model.

## Model

Take prior and likelihood
\[
\theta\sim\mathcal N(0,1),\qquad y\mid\theta\sim\mathcal N(\theta,1),
\]
with observed datum \(y=2\).

The posterior is
\[
p(\theta\mid y=2)=\mathcal N(1,1/2),
\]
and the evidence is
\[
p(y=2)=\mathcal N(2;0,2)
=\frac{1}{\sqrt{4\pi}}e^{-1}.
\]
Thus
\[
-\log p(y=2)=1+\frac12\log(4\pi)\approx2.265512.
\]

## Choose an approximate distribution

Let
\[
q(\theta)=\mathcal N(1,1).
\]
For univariate Gaussians,
\[
\mathrm{KL}(\mathcal N(\mu_q,\sigma_q^2)\Vert
\mathcal N(\mu_p,\sigma_p^2))
=\frac12\left[
\frac{\sigma_q^2}{\sigma_p^2}
+\frac{(\mu_q-\mu_p)^2}{\sigma_p^2}
-1+\log\frac{\sigma_p^2}{\sigma_q^2}
\right].
\]
Substituting \((\mu_q,\sigma_q^2)=(1,1)\) and \((\mu_p,\sigma_p^2)=(1,1/2)\),
\[
\mathrm{KL}(q\Vert p(\theta\mid y))
=\frac12(2-1+\log(1/2))
=\frac12(1-\log2)
\approx0.153426.
\]

The negative ELBO is therefore
\[
\mathcal F_{VI}[q]
=\mathrm{KL}(q\Vert p(\theta\mid y))-\log p(y)
\approx2.418938.
\]

## Direct evaluation

The joint negative log density is
\[
-\log p(y,\theta)
=\log(2\pi)+\frac12\theta^2+\frac12(2-\theta)^2.
\]
Under \(q=\mathcal N(1,1)\),
\[
\mathbb E_q[\theta^2]=2,\qquad
\mathbb E_q[(2-\theta)^2]=2,
\]
and
\[
H(q)=\frac12\log(2\pi e).
\]
Hence
\[
\begin{aligned}
\mathcal F_{VI}[q]
&=\mathbb E_q[-\log p(y,\theta)]-H(q)\\
&=\log(2\pi)+2-\frac12\log(2\pi e)\\
&\approx2.418938.
\end{aligned}
\]
This agrees with the KL/evidence expression.

## Result

The equality is verified analytically in a finite-dimensional example:
\[
\boxed{\mathcal F_{VI}[q]+\log p(y)
=\mathrm{KL}(q\Vert p(\theta\mid y)).}
\]
This is a verification example for a known identity. It is not a new statistical theorem and does not test AI performance.
