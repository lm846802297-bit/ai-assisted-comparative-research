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

## Example 4. Relative Onsager–Machlup contrast equals negative log RN derivative

For the same constant-drift pair as Example 1,
\[
R: dX_t=\sqrt{2D}\,dW_t,\qquad
P^a: dX_t=a\,dt+\sqrt{2D}\,dW_t^a,
\]
the OM functionals on absolutely continuous paths are
\[
OM_R(\psi)=\frac{1}{4D}\int_0^T\dot\psi_t^2dt,
\qquad
OM_{P^a}(\psi)=\frac{1}{4D}\int_0^T(\dot\psi_t-a)^2dt.
\]
Subtracting,
\[
\Delta OM_{P^a|R}(\psi)
=-\frac{a}{2D}(\psi_T-\psi_0)+\frac{a^2T}{4D}.
\]
The Girsanov density depends only on the endpoint displacement:
\[
\log\frac{dP^a}{dR}(\psi)
=\frac{a}{2D}(\psi_T-\psi_0)-\frac{a^2T}{4D}.
\]
Therefore \(\Delta OM_{P^a|R}=-\log(dP^a/dR)\). Its continuous endpoint-dependent expression extends beyond the Cameron–Martin path set, so its expectation under \(P^a\) is well-defined:
\[
-\mathbb E_{P^a}[\Delta OM_{P^a|R}]
=\frac{a^2T}{4D}
=D_{KL}(P^a\Vert R).
\]

This example gives an exact link between the OM small-tube contrast and the global path-law KL divergence. The equality is a relative statement: the separate OM functionals need not be finite on typical Brownian paths.


## Example 5. Rotational drift in enhanced rough-path topology

Let \(b(x,y)=\kappa(-y,x)\) in a region containing the path. Define the signed Lévy area
\[
\mathcal A(\mathbf x)=\frac12\int_0^T(x_t^1\,dx_t^2-x_t^2\,dx_t^1).
\]
Then the Stratonovich Girsanov log-density contains
\[
\frac1{2D}\int b(x_t)\cdot d\mathbf x_t
=\frac{\kappa}{D}\mathcal A(\mathbf x).
\]
The uniform path does not determine this area continuously, as the shrinking-loop counterexample shows. The step-2 rough path does retain it, and the rough integral is continuous in the enhanced topology. With a smooth radial cutoff on the rotational drift, the coefficients are bounded and satisfy the assumptions of Theorem 3 in rough_path_om_kl_theorem.md.

This is the concrete non-gradient case covered by the rough-path OM/KL theorem.
