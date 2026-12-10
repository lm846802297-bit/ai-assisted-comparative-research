# CASE-003 — Multi-Subband Ballistic Keldysh Reduction

## 1. Reservoir-resolved occupation

For a parabolic longitudinal dispersion
\[
E_n(k)=E_n+a_x k^2,\qquad a_x=\frac{\hbar^2}{2m_x},
\]
at zero temperature, ideal ballistic injection gives
\[
f_n(k)=\Theta(k)\Theta(\mu_L-E_n-a_xk^2)
      +\Theta(-k)\Theta(\mu_R-E_n-a_xk^2).
\]
When both reservoirs lie above subband edge \(E_n\), define
\[
k_{F,L,n}=\sqrt{\frac{\mu_L-E_n}{a_x}},\qquad
k_{F,R,n}=\sqrt{\frac{\mu_R-E_n}{a_x}},
\]
\[
k_{d,n}=\frac{k_{F,L,n}-k_{F,R,n}}{2},\qquad
k_{F,n}=\frac{k_{F,L,n}+k_{F,R,n}}{2}.
\]
Then
\[
f_n(k)=\Theta\!\left(k_{F,n}-|k-k_{d,n}|\right).
\]

## 2. Energy-integrated Keldysh bubble

For diagonal non-interacting subband propagators and density vertices in the ordered pair basis \(p=(n,m)\), the energy-integrated retarded bubble is
\[
\chi^R_{nm}(q,\Omega)=g_s\int\frac{dk}{2\pi}
\frac{f_n(k)-f_m(k+q)}
{\Omega+E_n-E_m+a_x[k^2-(k+q)^2]+i\eta},
\]
where \(\Omega=\hbar\omega\) is an energy transfer. In the pair-density basis,
\[
\Pi^R_{(n,m),(m,n)}=\chi^R_{nm},
\]
and the other entries vanish for the diagonal reference propagator under the stated vertex convention.

## 3. Exact relative-drift identity

Set \(p=k-k_{d,n}\), and define
\[
\Delta k_{nm}=k_{d,n}-k_{d,m},\qquad
\hbar v_{d,n}=2a_xk_{d,n}.
\]
The bubble becomes
\[
\boxed{
\begin{aligned}
\chi^R_{nm}(q,\Omega)
={}&g_s\int\frac{dp}{2\pi}
\frac{
\Theta(k_{F,n}-|p|)
-\Theta(k_{F,m}-|p+q+\Delta k_{nm}|)
}{
\Omega-\hbar v_{d,n}q+E_n-E_m
+a_x[p^2-(p+q)^2]+i\eta
}.
\end{aligned}}
\]
This is an exact change of variables for the stated ballistic, zero-temperature, fully occupied-subband regime.

For \(n=m\), \(\Delta k_{nn}=0\), and
\[
\chi^R_{nn}(q,\Omega;V_b)
=\chi^R_{nn,\mathrm{eq}}(q,\Omega-\hbar v_{d,n}q;k_{F,n}).
\]
For \(n\ne m\), the relative shift \(\Delta k_{nm}\) remains in the final-state occupation. A single global Doppler shift therefore does not reproduce the full inter-subband response unless the participating subbands have equal drift momenta.

The exact algebraic identity is a model result and a useful transfer certificate. Subband-dependent drift velocities and multisubband plasmon physics have prior literature; no novelty claim is made for either fact by itself.

## 4. RPA and probe channels

With the gate-projected interaction \(V_{pp'}(q)\),
\[
W^R(q,\Omega)=\left[I-V(q)\Pi^R(q,\Omega)\right]^{-1}V(q).
\]
The dielectric eigenvalue condition is
\[
\det[I-V(q)\Pi^R(q,\Omega)]=0.
\]
A total longitudinal-density probe selects the diagonal pair channels. A transverse dipole probe uses
\[
d_{nm}=\int dz\,\zeta_n^*(z)(z-z_c)\zeta_m(z),
\qquad
\chi^R_{dd}=d^\dagger\chi^R_{\mathrm{RPA}}d.
\]
The dipole spectrum and the longitudinal charge-mode pole are different observables and are kept separate in the archived results.

## 5. Regime boundary

The shifted-Fermi-sea form requires \(\mu_L>E_n\) and \(\mu_R>E_n\) for every included subband. If a bias window crosses a subband edge, the exact piecewise reservoir occupation in Section 1 remains valid, while the symmetric shifted-sea parametrization does not. That threshold-crossing regime is the next extension.
