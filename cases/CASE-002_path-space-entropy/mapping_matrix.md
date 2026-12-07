# CASE-002 — Mapping Matrix and Mismatch Ledger

## Theory-level comparison

| Feature | Girsanov path measure | Onsager–Machlup functional | Schrödinger bridge | Euclidean Feynman–Kac |
|---|---|---|---|---|
| Basic object | Probability law on paths | Small-tube/small-ball asymptotic around a path | Probability law on paths | Wiener measure tilted by potential |
| Reference | Another diffusion law | Path-space metric / reference process | Prescribed Markov path law \(R\) | Wiener measure / Brownian bridge |
| Main functional | Log Radon–Nikodym derivative | Local path action | \(D_{KL}(P\Vert R)\) | \(U=\hbar^{-1}\int Vdt\) plus reference measure |
| Variational cost | Expected squared normalized drift change | Drift mismatch plus divergence/geometric term | Relative entropy | Potential expectation plus path KL |
| Constraint | Absolute continuity and SDE hypotheses | Smooth path and small-tube limit | Fixed endpoint marginals | Semigroup/operator assumptions |
| Output | Change of path law | Relative likelihood of path neighborhoods | Most likely path ensemble under endpoint constraints | Euclidean quantum semigroup / Gibbs path law |

## Explicit maps

### A. Drift control to path-space KL

\[
b_0\xrightarrow{\;\text{drift change}\;}b_1
\quad\longleftrightarrow\quad
u=\sigma^{-1}(b_1-b_0)
\]
and
\[
D_{KL}(P^{b_1}\Vert P^{b_0})
=\frac12\mathbb E_{P^{b_1}}\int_0^T\|u_t\|^2dt.
\]

### B. Path-space Gibbs tilt

\[
(R,U)\longmapsto
P_U=\frac{e^{-U}}{\mathbb E_R[e^{-U}]}R.
\]
Then
\[
\mathbb E_Q[U]+D_{KL}(Q\Vert R)
=-\log\mathbb E_R[e^{-U}]
+D_{KL}(Q\Vert P_U).
\]

### C. Euclidean quantum mapping

| Quantum object | Probability object |
|---|---|
| Euclidean time semigroup \(e^{-TH/\hbar}\) | Feynman–Kac expectation |
| Kinetic operator \(-\hbar^2\Delta/(2m)\) | Brownian generator with \(D=\hbar/(2m)\) |
| Potential \(V\) | Path functional \(U=\hbar^{-1}\int Vdt\) |
| Euclidean path weight | Gibbs tilt of Wiener measure |
| Fixed endpoints | Brownian bridge reference measure |

## Mismatch ledger

1. **Path measure versus individual path:** KL is defined between probability measures. A continuous sample path generally has probability zero; do not describe path-KL as the probability of a single trajectory.
2. **Girsanov versus OM:** Girsanov gives a Radon–Nikodym derivative between laws. OM functionals compare small neighborhoods of candidate paths and include divergence/geometric corrections.
3. **Action versus control energy:** the quadratic control energy is an expectation under the controlled path law. It is not automatically the classical mechanical action evaluated on one deterministic path.
4. **Euclidean versus real time:** Feynman–Kac uses positive exponential weights and a probability reference measure; real-time weights are complex oscillatory amplitudes.
5. **Kinetic term versus potential tilt:** in the Wiener formulation, Brownian motion supplies the kinetic reference structure; the potential enters as a Gibbs weight. Writing both as a density against a nonexistent infinite-dimensional Lebesgue measure is formal shorthand.
6. **Schrödinger bridge versus optimal transport:** the bridge is an entropy projection at positive noise relative to a reference path law; optimal transport appears in suitable small-noise limits or related formulations, not as an identity at arbitrary noise.
7. **Interpretation of OM in thermodynamics:** the 2015 Malsom–Pinski preprint challenges a particular thermodynamic-ensemble interpretation of a continuous-time Ito–Girsanov expression for pinned paths. This debate should be reported with its exact scope; it does not invalidate the measure-theoretic Girsanov KL identity or the Schrödinger bridge formulation.

## Relation status

- Girsanov drift change ↔ path-space KL: **exact under assumptions**.
- Path-space KL ↔ quadratic stochastic control: **exact under assumptions**.
- Path-space Gibbs tilt ↔ KL minimization: **exact**.
- Euclidean Schrödinger semigroup ↔ Wiener measure: **Feynman–Kac theorem**.
- OM ↔ Girsanov: **related constructions, not interchangeable expressions**.
- Real-time Feynman path integral ↔ probability: **no direct identification**.

## Relative OM contrast ↔ path-space KL

| Object | Expression in the constant-drift case |
|---|---|
| Reference path law | \(R: dX=\sqrt{2D}\,dW\) |
| Changed path law | \(P^a: dX=a\,dt+\sqrt{2D}\,dW^a\) |
| Girsanov log-density | \(\log(dP^a/dR)=\frac{a}{2D}(X_T-X_0)-\frac{a^2T}{4D}\) |
| Relative OM contrast | \(\Delta OM_{P^a|R}=OM_{P^a}-OM_R=-\log(dP^a/dR)\) |
| Path-space KL | \(D_{KL}(P^a\Vert R)=-E_{P^a}[\Delta OM_{P^a|R}]=\frac{a^2T}{4D}\) |

This is an exact cross-representation identity when the two OM functionals use the same path-space metric and compatible normalization. It is an application of the general OM measure-reweighting theorem. For general drift changes, continuity/integrability of the Girsanov density in the topology used to define OM must be proved separately.


## Enhanced rough-path relation

| Pair | Relation | Status |
|---|---|---|
| Gaussian rough-path lift ↔ smooth Cameron–Martin center | Exact shifted small-ball ratio | Derived for \(C^2\) centers using translation isometry and Cameron–Martin formula |
| Drifted diffusion lift ↔ Brownian rough-path lift | Continuous Girsanov reweighting | Proved for bounded \(C^3\) drift and constant isotropic diffusion |
| Rough-path OM ↔ path-space KL | Negative expected relative OM contrast | Established under the stated assumptions |
| Non-gradient drift ↔ second-level area | Area-sensitive Girsanov density becomes continuous | Explicit rotational-drift example |

The detailed theorem is in rough_path_om_kl_theorem.md.
