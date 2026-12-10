# CASE-003 — Multi-Subband Ballistic Keldysh Reduction

## 1. Reservoir-resolved occupation at zero temperature

For a parabolic longitudinal dispersion
\[
E_n(k)=E_n+a_x k^2,\qquad a_x=\frac{\hbar^2}{2m_x},
\]
ideal ballistic injection from two reservoirs gives
\[
f_n(k)=\Theta(k)\Theta(\mu_L-E_n-a_xk^2)
      +\Theta(-k)\Theta(\mu_R-E_n-a_xk^2).
\]
Define the nonnegative reservoir Fermi momenta
\[
k_{F,L,n}=\sqrt{\frac{\max(\mu_L-E_n,0)}{a_x}},\qquad
k_{F,R,n}=\sqrt{\frac{\max(\mu_R-E_n,0)}{a_x}}.
\]
Then the occupied set is the interval \([-k_{F,R,n},k_{F,L,n}]\), including one-sided cases in which one endpoint is zero. Introduce
\[
k_{d,n}=\frac{k_{F,L,n}-k_{F,R,n}}{2},\qquad
k_{F,n}=\frac{k_{F,L,n}+k_{F,R,n}}{2}.
\]
The occupation can always be written
\[
\boxed{f_n(k)=\Theta\!\left(k_{F,n}-|k-k_{d,n}|\right)}
\]
whenever at least one reservoir populates the subband. If both endpoints vanish, the subband is empty and its occupation is zero almost everywhere.

Thus, for the zero-temperature parabolic ballistic model, a subband threshold lying inside the bias window is handled by setting the corresponding reservoir Fermi momentum to zero. The shifted-sea representation remains exact. At finite temperature, the sharp interval is replaced by the two reservoir Fermi functions and this exact step-function representation no longer applies.

## 2. Energy-integrated retarded bubble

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
with the remaining entries zero for the diagonal reference propagator under this vertex convention.

## 3. Exact relative-drift identity

Set \(p=k-k_{d,n}\), and define
\[
\Delta k_{nm}=k_{d,n}-k_{d,m},\qquad
\hbar v_{d,n}=2a_xk_{d,n}.
\]
Then
\[
\boxed{
\begin{aligned}
\chi^R_{nm}(q,\Omega)
={}&g_s\int\frac{dp}{2\pi}
\frac{\Theta(k_{F,n}-|p|)
-\Theta(k_{F,m}-|p+q+\Delta k_{nm}|)}
{\Omega-\hbar v_{d,n}q+E_n-E_m
+a_x[p^2-(p+q)^2]+i\eta}.
\end{aligned}}
\]
This is an exact change of variables for the zero-temperature ballistic model, including a subband populated by only one reservoir.

For \(n=m\), \(\Delta k_{nn}=0\), and
\[
\chi^R_{nn}(q,\Omega;V_b)
=\chi^R_{nn,\mathrm{eq}}(q,\Omega-\hbar v_{d,n}q;k_{F,n}).
\]
For \(n\ne m\), the relative shift \(\Delta k_{nm}\) remains in the final-state occupation. A single global Doppler shift therefore does not reproduce the full inter-subband response unless the participating subbands have equal drift momenta.

## 4. Pair-density RPA and probe channels

With the gate-projected interaction \(V_{pp'}(q)\),
\[
W^R(q,\Omega)=\left[I-V(q)\Pi^R(q,\Omega)\right]^{-1}V(q).
\]
The dielectric eigenvalue condition is
\[
\det[I-V(q)\Pi^R(q,\Omega)]=0.
\]
A transverse dipole probe uses
\[
d_{nm}=\int dz\,\zeta_n^*(z)(z-z_c)\zeta_m(z),
\qquad
\chi^R_{dd}=d^\dagger\chi^R_{\mathrm{RPA}}d.
\]
The dipole spectrum and longitudinal charge-mode feature are distinct observables.

## 5. Scope

The present derivation assumes zero temperature, a parabolic longitudinal dispersion, ideal ballistic two-reservoir injection, and diagonal non-interacting subband propagators before RPA resummation. Finite-temperature reservoir distributions, non-parabolic bands, self-consistent transverse Schrödinger–Poisson states, and inelastic self-energies are separate extensions.
