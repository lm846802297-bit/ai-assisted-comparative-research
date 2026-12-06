# CASE-002 — Candidate Regularity Criterion for the OM/KL Bridge

**Status:** Derived proposition under stated smoothness and Girsanov assumptions; priority/originality review incomplete.  
**Purpose:** Identify when a Girsanov path-density functional is continuous in the uniform path topology, so that the metric-measure OM reweighting theorem can be applied directly.

## 1. Setup

Let \(U\subset\mathbb R^d\) be convex and open, let \(D>0\), and consider paths stopped before leaving a compact subset of \(U\). Let the reference law \(R\) be
\[
dX_t=\sqrt{2D}\,dW_t,
\]
and let \(P\) be the law of
\[
dX_t=b(X_t)\,dt+\sqrt{2D}\,dW_t^P,
\]
with the same fixed initial point. Assume \(b\in C^2(U;\mathbb R^d)\), with the boundedness/integrability needed for the stopped Girsanov exponential to be a true martingale.

The Girsanov density under \(R\) is
\[
\log\frac{dP}{dR}(X)
=\frac{1}{2D}\int_0^T b(X_t)\cdot dX_t
-\frac{1}{4D}\int_0^T\|b(X_t)\|^2dt,
\]
where the first integral is Itô under \(R\). Converting to Stratonovich gives
\[
\log\frac{dP}{dR}(X)
=\int_0^T\alpha(X_t)\circ dX_t
-\frac12\int_0^T\nabla\cdot b(X_t)dt
-\frac{1}{4D}\int_0^T\|b(X_t)\|^2dt,
\]
with the drift one-form
\[
\alpha=\frac{1}{2D}b\cdot dx.
\]

For smooth candidate paths \(\psi\), the relative OM contrast is
\[
\Delta OM_{P|R}(\psi)
=OM_P(\psi)-OM_R(\psi)
=-\int_0^T\alpha(\psi_t)\cdot d\psi_t
+\frac12\int_0^T\nabla\cdot b(\psi_t)dt
+\frac{1}{4D}\int_0^T\|b(\psi_t)\|^2dt.
\]
This is the negative of the Stratonovich Girsanov log-density evaluated on a smooth path.

## 2. Proposition — Exactness criterion for uniform-topology continuity

Assume the remaining time-integral terms above are continuous under uniform convergence of paths (for example, on a compact region with continuous bounded coefficients).

1. If the one-form \(\alpha\) is exact on \(U\), say \(\alpha=d\Phi\), then
   \[
   \int_0^T\alpha(\psi_t)\cdot d\psi_t
   =\Phi(\psi_T)-\Phi(\psi_0).
   \]
   Therefore the Girsanov log-density has a continuous extension to the uniform path topology, and the relative OM contrast has the corresponding continuous extension.
2. If \(d\alpha\neq0\) at some point of \(U\), then the line-integral term has no continuous extension to the uniform path topology on smooth paths.

Since \(U\) is convex, closed one-forms are exact. Thus, in this setting, exactness of \(\alpha\) is the criterion separating endpoint-reducible drift work from area-sensitive drift work.

### Proof of part 1

For an exact one-form, the Stratonovich line integral is the ordinary chain rule:
\[
\int_0^T d\Phi(\psi_t)\cdot d\psi_t
=\Phi(\psi_T)-\Phi(\psi_0).
\]
The endpoint map is continuous under uniform convergence, and the remaining time integrals are continuous by the coefficient assumptions. Hence the full log-density functional extends continuously.

### Proof of part 2

Choose a point \(x_*\) where \(d\alpha(x_*)\neq0\), and a two-dimensional plane on which the corresponding component is nonzero. By Stokes' theorem, the circulation around a sufficiently small circle of radius \(r\) centered at \(x_*\) is
\[
\oint_{\partial B_r(x_*)}\alpha
=\int_{B_r(x_*)}d\alpha
=c\pi r^2+o(r^2),
\qquad c\neq0.
\]
Traverse this circle \(n\) times with \(r_n=n^{-1/2}\). The resulting smooth paths converge uniformly to the constant path at \(x_*\), since their maximum displacement is \(r_n\to0\). Their line integrals converge to \(c\pi\), rather than to zero. Thus the line-integral functional is not continuous in the uniform topology. \(\square\)

## 3. Consequence for OM and path-space KL

If \(\alpha=d\Phi\), the Girsanov density has the regularity required by the OM measure-reweighting theorem (with the stated local integrability conditions). Consequently, with compatible additive normalization,
\[
OM_P-OM_R=-\log\frac{dP}{dR}
\]
on the common OM domain, with a continuous extension to path space. If \(D_{KL}(P\Vert R)<\infty\),
\[
\boxed{
D_{KL}(P\Vert R)
=-\mathbb E_P[OM_P-OM_R].
}
\]

The gradient-drift case is therefore a sufficient family for the relative OM/KL identity in the uniform path topology.

## 4. Non-gradient drifts and rough-path topology

When \(d\alpha\neq0\), the Girsanov density contains a line integral sensitive to signed area. The uniform path alone does not retain enough information to make that integral continuous. A natural extension is to equip paths with a suitable enhanced rough-path topology, where the second-level iterated integrals record the missing area information.

This suggests a precise next question: can one construct a metric-measure OM theory on enhanced path space for which the Girsanov density is continuous and the relative OM contrast reproduces path-space KL? Small-ball estimates for Gaussian rough paths and Girsanov results for rough SDEs provide relevant foundations, but the required OM ratio theorem on the enhanced path space must be established.

## 5. Novelty status

The proposition combines standard ingredients: Girsanov's theorem, Itô–Stratonovich conversion, exactness of differential one-forms, Stokes' theorem, and the OM measure-reweighting theorem. The project treats it as a candidate structural criterion and will not claim priority until a focused review of stochastic path-space topology, OM functionals, and rough-path measure transformations is complete.

## 2.1 Explicit non-gradient example: planar rotational drift

Take \(U=\mathbb R^2\) and
\[
b(x,y)=\kappa(-y,x),\qquad \kappa\neq0.
\]
Then
\[
\alpha=\frac{\kappa}{2D}(-y\,dx+x\,dy),
\qquad
d\alpha=\frac{\kappa}{D}\,dx\wedge dy\neq0.
\]
For a circle of radius \(r\) centered at the origin,
\[
\oint\alpha
=\frac{\kappa}{D}\pi r^2.
\]
Traverse this circle \(n\) times with \(r_n=n^{-1/2}\). The path remains within distance \(n^{-1/2}\) of the constant zero path, while its total line integral remains \(\kappa\pi/D\). The remaining time-integral term in the Girsanov log-density is
\[
\frac{1}{4D}\int_0^T\|b(\psi_t)\|^2dt
=\frac{\kappa^2T}{4Dn}\longrightarrow0,
\]
and \(\nabla\cdot b=0\). Hence the full log-density functional does not converge to its value at the constant path, proving the uniform-topology obstruction explicitly.

The missing information is the signed area accumulated by the rapidly repeated small loops. An enhanced path retaining its second-level iterated integral records this area.
