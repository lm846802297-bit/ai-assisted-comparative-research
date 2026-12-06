# CASE-002 — Worked Examples

## Example 1. Constant drift relative to Brownian motion

Let \(R\) be the law of
\[
dX_t=\sqrt{2D}\,dW_t,\qquad X_0=0,
\]
and let \(P^a\) be the law of
\[
dX_t=a\,dt+\sqrt{2D}\,dW_t^a,\qquad X_0=0,
\]
where \(a\in\mathbb R\) and \(D>0\) are constants.

Girsanov's theorem gives
\[
\frac{dP^a}{dR}
=\exp\left(
\frac{a}{\sqrt{2D}}W_T^R
-\frac{a^2T}{4D}
\right).
\]
Under \(P^a\), \(W_T^R=W_T^a+aT/\sqrt{2D}\). Therefore
\[
\begin{aligned}
D_{KL}(P^a\Vert R)
&=\mathbb E_{P^a}\left[\log\frac{dP^a}{dR}\right]\\
&=\frac{a^2T}{4D}.
\end{aligned}
\]
The path-space relative entropy grows linearly with duration and quadratically with drift displacement, scaled by inverse diffusivity.

This checks Theorem A in a closed-form case. It is not the probability of any individual path.

## Example 2. Potential tilt of Brownian paths

Let \(R_x\) be Brownian path measure starting at \(x\), with generator \(D\Delta\), and let \(V\) be bounded below and such that
\[
Z_T(x)=\mathbb E_{R_x}\exp\left(-\int_0^T V(X_s)ds\right)
\]
is finite and positive. Define
\[
P_{V,T}(d\omega)
=Z_T(x)^{-1}
\exp\left(-\int_0^T V(X_s)ds\right)R_x(d\omega).
\]
For every \(Q\ll R_x\),
\[
\boxed{
\mathbb E_Q\left[\int_0^T V(X_s)ds\right]
+D_{KL}(Q\Vert R_x)
=-\log Z_T(x)+D_{KL}(Q\Vert P_{V,T}).
}
\]
Thus the normalized Feynman–Kac path ensemble is the unique minimizer of potential expectation plus relative entropy to Brownian motion, whenever the admissible class includes it.

For the quantum Hamiltonian \(H=-(\hbar^2/2m)\Delta+V\), choose \(D=\hbar/(2m)\) and replace \(V\) in the exponent by \(V/\hbar\). The Feynman–Kac formula then represents \(e^{-TH/\hbar}\).

## Example 3. Endpoint-constrained bridge

Let \(R\) be Brownian motion or a reference diffusion path law. Among all path laws with prescribed initial and final marginals \(\rho_0,\rho_T\), solve
\[
\widehat P=\arg\min_{P:P_0=\rho_0,\,P_T=\rho_T}
D_{KL}(P\Vert R).
\]
When the admissible path laws are drift-controlled diffusions with the same covariance, Theorem A rewrites this as a quadratic stochastic-control problem. This is the Schrödinger bridge formulation. In suitable small-noise regimes it connects to optimal transport.

## Example conclusions

- Example 1 verifies the drift-change entropy formula.
- Example 2 verifies the path-space Gibbs/KL identity and the Feynman–Kac structure.
- Example 3 shows how endpoint constraints convert a trivial reference-measure minimization into a nontrivial bridge problem.
