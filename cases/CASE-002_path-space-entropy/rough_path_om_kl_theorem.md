# CASE-002 — Rough-Path Onsager–Machlup and Path-Space KL Theorem

**Status:** Derived theorem under explicit smoothness, ellipticity, and Girsanov assumptions. Literature-priority review remains open.  
**Scope:** Additive isotropic Brownian diffusion, canonical step-2 Stratonovich lift, homogeneous rough-path Hölder metric.

## 1. Setup and notation

Fix
\[
\alpha\in\left(\frac13,\frac12\right),\qquad p=\frac1\alpha\in(2,3).
\]
Let \(\mathcal G^\alpha\) be the geometric step-2 \(\alpha\)-Hölder rough-path space over \(\mathbb R^d\), equipped with the homogeneous rough-path metric \(d_\alpha\). Let
\[
S_2:C_0^\alpha([0,T];\mathbb R^d)\longrightarrow\mathcal G^\alpha
\]
denote the canonical Stratonovich lift on its full-measure domain.

Let \(R\) be the law of
\[
dX_t=\sqrt{2D}\,dW_t,\qquad X_0=0,\qquad D>0,
\]
and write
\[
\widetilde R=(S_2)_*R
\]
for the law of its Stratonovich rough-path lift.

For a smooth path \(h\), write \(\mathbf h=S_2(h)\). The Cameron–Martin space is
\[
\mathcal H_D
=\left\{h:h(0)=0,\ h\text{ absolutely continuous},\ 
\int_0^T|\dot h_t|^2dt<\infty\right\},
\]
with norm
\[
\|h\|_{\mathcal H_D}^2
=\frac1{2D}\int_0^T|\dot h_t|^2dt.
\]

The OM convention is
\[
\lim_{\varepsilon\downarrow0}
\frac{\mu(B_\alpha(\mathbf x,\varepsilon))}
{\mu(B_\alpha(\mathbf y,\varepsilon))}
=\exp\bigl(OM_\mu(\mathbf y)-OM_\mu(\mathbf x)\bigr).
\]
OM functionals are defined up to additive constants.

## 2. Lemma — Exact OM small-ball ratio for smooth lifted centers

**Lemma 1.** Let \(h\in C^2([0,T];\mathbb R^d)\) with \(h(0)=0\), and let \(\mathbf h=S_2(h)\). Then
\[
\boxed{
\lim_{\varepsilon\downarrow0}
\frac{\widetilde R(B_\alpha(\mathbf h,\varepsilon))}
{\widetilde R(B_\alpha(\mathbf 0,\varepsilon))}
=
\exp\left[-\frac1{4D}\int_0^T|\dot h_t|^2dt\right].
}
\]
Consequently, on
\[
\mathcal Z:=\{S_2(h):h\in C^2([0,T];\mathbb R^d),\ h(0)=0\},
\]
the reference OM functional exists and is
\[
\boxed{
OM_{\widetilde R}(\mathbf h)
=\frac1{4D}\int_0^T|\dot h_t|^2dt+C.
}
\]

### Proof

Let
\[
A_\varepsilon
:=\{w:d_\alpha(S_2(w),\mathbf0)<\varepsilon\}.
\]
For smooth \(h\), the Young translation \(T_h\) of rough paths satisfies
\[
T_h(S_2(w))=S_2(w+h),\qquad
T_h(\mathbf0)=S_2(h),
\]
and the homogeneous rough-path metric is translation invariant:
\[
d_\alpha(T_h\mathbf x,T_h\mathbf y)
=d_\alpha(\mathbf x,\mathbf y).
\]
Hence
\[
\widetilde R(B_\alpha(\mathbf h,\varepsilon))
=R(X\in A_\varepsilon+h).
\]

The Cameron–Martin formula gives
\[
\begin{aligned}
R(X\in A_\varepsilon+h)
={}&
\exp\left[-\frac1{4D}\int_0^T|\dot h_t|^2dt\right]\\
&\times
\mathbb E_R\left[
\mathbf1_{A_\varepsilon}(X)
\exp\left(
-\frac1{2D}\int_0^T\dot h_t\cdot dX_t
\right)
\right].
\end{aligned}
\]
The rough-path ball controls the first-level Hölder norm, and therefore
\[
\sup_{w\in A_\varepsilon}\|w\|_\infty
\le C_{T,\alpha}\varepsilon.
\]
Since \(h\in C^2\), integration by parts yields
\[
\int_0^T\dot h_t\cdot dX_t
=\dot h_T\cdot X_T-\int_0^T X_t\cdot\ddot h_tdt,
\]
where \(X_0=0\). Thus
\[
\sup_{w\in A_\varepsilon}
\left|\int_0^T\dot h_t\cdot dw_t\right|
\le C_h\varepsilon\longrightarrow0.
\]
The exponential factor inside the conditional expectation consequently converges uniformly to one on \(A_\varepsilon\). By the Gaussian rough-path small-ball result, \(R(A_\varepsilon)>0\) for every \(\varepsilon>0\). Dividing by this positive probability proves the claimed ratio. \(\square\)

**Source basis.** The translation isometry is Salkeld (2022), Lemma 2.8. The Cameron–Martin change of measure is classical. The additional estimate above upgrades the shifted-ball lower bound in Salkeld, Lemma 3.2, to an exact small-radius ratio for smooth Cameron–Martin centers.

## 3. Theorem — Girsanov density is continuous on enhanced path space

Let
\[
dX_t=b(X_t)dt+\sqrt{2D}\,dW_t^P,\qquad X_0=0,
\]
and let \(P\) be its path law. Assume
\[
b\in C_b^3(\mathbb R^d;\mathbb R^d).
\]
Since \(b\) is bounded, the Girsanov exponential is a true martingale. Let
\[
\widetilde P=(S_2)_*P.
\]

For \(\mathbf x\in\mathcal G^\alpha\), let \(x=\pi_1\mathbf x\) be its first level. Define
\[
\boxed{
F_b(\mathbf x)
=
\frac1{2D}\int_0^T b(x_t)\cdot d\mathbf x_t
-\frac12\int_0^T\nabla\cdot b(x_t)dt
-\frac1{4D}\int_0^T|b(x_t)|^2dt.
}
\]
The first integral is the geometric rough integral.

**Theorem 2.** The lifted path measures are equivalent and
\[
\boxed{
\frac{d\widetilde P}{d\widetilde R}(\mathbf x)
=e^{F_b(\mathbf x)}.
}
\]
Moreover, \(F_b\) is locally Lipschitz in the rough-path Hölder topology.

### Proof

Under \(R\), Girsanov's theorem gives
\[
\log\frac{dP}{dR}(X)
=
\frac1{2D}\int_0^T b(X_t)\cdot dX_t^{\mathrm{Ito}}
-\frac1{4D}\int_0^T|b(X_t)|^2dt.
\]
The Itô–Stratonovich conversion, using
\[
d[X^i,X^j]_t=2D\delta_{ij}dt,
\]
gives
\[
\log\frac{dP}{dR}(X)=F_b(S_2(X)).
\]
The rough-path lift contains its first level, so the pushforward preserves the Radon–Nikodym density.

For \(p=1/\alpha<3\), the rough integration map is locally Lipschitz when its vector field is \(\operatorname{Lip}^{\gamma}\) with \(\gamma>p\). The assumption \(b\in C_b^3\) supplies this regularity. The two time-integral terms are locally Lipschitz by continuity and boundedness of their coefficients. Therefore \(F_b\) is locally Lipschitz. \(\square\)

## 4. Theorem — Rough-path OM/KL identity

**Theorem 3.** Under the assumptions of Theorem 2, the OM functional of \(\widetilde P\) exists on \(\mathcal Z\). With compatible additive normalization,
\[
\boxed{
OM_{\widetilde P}(\mathbf h)
=
OM_{\widetilde R}(\mathbf h)-F_b(\mathbf h),
\qquad \mathbf h\in\mathcal Z.
}
\]
For \(h\in C^2\), this becomes the explicit action
\[
\boxed{
OM_{\widetilde P}(S_2(h))
=
\frac1{4D}\int_0^T|\dot h_t-b(h_t)|^2dt
+\frac12\int_0^T\nabla\cdot b(h_t)dt+C.
}
\]

The relative OM contrast on \(\mathcal Z\) is
\[
\Delta OM_{\widetilde P|\widetilde R}
:=
OM_{\widetilde P}-OM_{\widetilde R}
=-F_b.
\]
It has a continuous extension to the entire enhanced rough-path space, namely \(-F_b\).

### Proof

By Lemma 1, \(\widetilde R\) has OM functional on \(\mathcal Z\). By Theorem 2,
\[
\widetilde P=e^{-V_b}\widetilde R,
\qquad V_b=-F_b.
\]
The function \(V_b\) is locally uniformly continuous. Selk's metric-measure reweighting theorem therefore gives
\[
OM_{\widetilde P}=OM_{\widetilde R}+V_b
=OM_{\widetilde R}-F_b.
\]
Substituting the expression for \(F_b\) on a smooth path,
\[
\begin{aligned}
OM_{\widetilde P}(S_2(h))
={}&\frac1{4D}\int|\dot h|^2dt
-\frac1{2D}\int b(h)\cdot\dot h\,dt\\
&+\frac1{4D}\int|b(h)|^2dt
+\frac12\int\nabla\cdot b(h)dt+C,
\end{aligned}
\]
which completes the square. \(\square\)

## 5. Corollary — Relative OM contrast equals path-space KL

The relative contrast \(-F_b\) has a continuous extension to all enhanced paths, so its expectation under \(\widetilde P\) is well-defined. Moreover,
\[
\begin{aligned}
D_{\mathrm{KL}}(\widetilde P\Vert\widetilde R)
&=D_{\mathrm{KL}}(P\Vert R)\\
&=\mathbb E_P\left[\log\frac{dP}{dR}\right]\\
&=\frac1{4D}\mathbb E_P\int_0^T|b(X_t)|^2dt.
\end{aligned}
\]
Consequently,
\[
\boxed{
D_{\mathrm{KL}}(\widetilde P\Vert\widetilde R)
=
-\mathbb E_{\widetilde P}
\left[
\overline{\Delta OM}_{\widetilde P|\widetilde R}(\mathbf X)
\right].
}
\]
Here the overline denotes the continuous extension \(-F_b\) from the smooth Cameron–Martin domain to the full rough-path space. The equality of KL divergences before and after lifting follows because the first-level projection is a measurable left inverse of the lift.

This is the enhanced-path version of the relative OM/KL identity. It holds for general smooth bounded drift fields, including non-gradient fields.

## 6. Explicit non-gradient example: rotational drift

Let \(\chi\in C_c^\infty(\mathbb R^2)\) be radial, equal to one on the unit disk, and define
\[
b(x,y)=\kappa\chi(x^2+y^2)(-y,x).
\]
This is a bounded smooth non-gradient drift and
\[
\nabla\cdot b=0.
\]
For paths staying inside the unit disk, define the signed Lévy area
\[
\mathcal A(\mathbf x)
=\frac12\int_0^T
(x_t^1\,dx_t^2-x_t^2\,dx_t^1).
\]
Then
\[
F_b(\mathbf x)
=
\frac{\kappa}{D}\mathcal A(\mathbf x)
-\frac{\kappa^2}{4D}\int_0^T|x_t|^2dt.
\]
The first term depends on second-level rough-path information. It is continuous in the enhanced rough-path topology and is precisely the information lost under uniform convergence of first-level paths.

Thus the same rotational drift that obstructs uniform-topology continuity is covered by Theorem 3.

## 7. Relation to existing results and novelty boundary

| Source | Established result | Role here |
|---|---|---|
| Salkeld (2022), DOI 10.1016/j.jmaa.2021.125697 | Rough-path Hölder metric; Young-translation isometry; Gaussian rough-path small-ball estimates and shifted-ball inequalities | Supplies the metric and small-ball foundation |
| Chiusole & Friz (2026), DOI 10.1007/s00440-026-01464-2 | Lifted Cameron–Martin theorem for abstract Wiener model spaces; includes Gaussian rough-path lifts | Supplies enhanced quasi-invariance |
| Selk (2025), arXiv:2510.10591 | OM measure-reweighting theorem | Converts the continuous Girsanov density into the relative OM contrast |
| Maayan (2018), arXiv:1705.08976 | OM functionals for additive fractional noise in supremum and first-level Hölder norms | Important prior art for first-level path-space OM theory |
| Carfagnini & Gordina (2026), DOI 10.3934/cpaa.2026080 | Exact OM ratio for horizontal Brownian motion on the Heisenberg group under a horizontal sup-semimetric | Close predecessor for the two-dimensional step-2 group case; the metric and diffusion setting differ |

| Friz & Hairer (2020), DOI 10.1007/978-3-030-41556-3 | Rough integration and continuity of the Itô–Lyons map | Supplies rough-integral regularity |

The theorem combines these established ingredients and derives an exact smooth-center OM ratio in the homogeneous rough-path Hölder metric, together with a relative OM/KL identity for smooth bounded drifts. Carfagnini & Gordina already establish a closely related OM ratio for the Heisenberg-group Brownian lift under a different horizontal semimetric; their result is a direct predecessor in the two-dimensional step-2 setting. The present construction uses the homogeneous rough-path Hölder metric, works for the canonical step-2 Stratonovich lift of d-dimensional Brownian motion for arbitrary finite d, and adds bounded smooth drift reweighting. The novelty claim remains provisional pending a systematic review of Carnot-group OM theory, rough-path small-ball ratios, fractional-noise OM theory, and lifted measure-reweighting.

## 8. Assumptions and extension map

The current theorem fixes:
- constant, nondegenerate, isotropic diffusion coefficient;
- finite-dimensional state space;
- bounded \(C^3\) drift;
- canonical step-2 Stratonovich lift;
- homogeneous Hölder rough-path metric with exponent \(\alpha\in(1/3,1/2)\);
- OM centers in the smooth Cameron–Martin class.

The next extensions are:
1. enlarge the center domain from \(C^2\) Cameron–Martin paths to the maximal class for which the Cameron–Martin functional is uniformly small on shrinking rough-path balls;
2. state-dependent diffusion tensors and manifold-valued diffusions;
3. fractional Brownian and other Gaussian rough drivers;
4. degenerate diffusions and jump processes.
