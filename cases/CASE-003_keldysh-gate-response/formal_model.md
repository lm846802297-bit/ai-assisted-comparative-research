# CASE-003 — Formal Model

## 1. Channel Hamiltonian

Take a channel translationally invariant along the transport coordinate \(x\), with finite transverse cross-section \(\Omega_s\) in \((y,z)\), lying on the semiconductor side \(z<0\). The transverse subband functions satisfy

\[
h^\perp\varphi_n(y,z)=E_n\varphi_n(y,z),
\qquad
\int_{\Omega_s}dy\,dz\,|\varphi_n(y,z)|^2=1.
\]

For a parabolic longitudinal dispersion, the channel Hamiltonian is

\[
H_{\rm ch}
=
\sum_{n,k,\sigma}
\left[
E_n+\frac{\hbar^2k^2}{2m_x}
\right]
c^\dagger_{nk\sigma}c_{nk\sigma}.
\]

The subband spectrum and transverse envelopes may later be supplied by a two-dimensional cross-sectional Schrödinger–Poisson calculation. The first analytical stage keeps them as specified inputs. The chemical potential is carried by the reservoir distributions below, rather than subtracted again in the channel Hamiltonian.

## 2. Gate-screened Coulomb matrix

The existing gate-stack DtN response \(Y(\kappa_{\rm nm})\) is defined for a planar Fourier mode with in-plane wave-number magnitude \(\kappa_{\rm nm}\) in \({\rm nm}^{-1}\). Let \(\kappa_{\rm SI}\) be the same wave number in \({\rm m}^{-1}\), so \(\kappa_{\rm SI}=10^9\kappa_{\rm nm}\). The semiconductor half-space Green function is

\[
\mathcal G_{\kappa_{\rm SI}}(z,z')
=
\frac{1}{2\epsilon_0\epsilon_{r,s}\kappa_{\rm SI}}
\left[
e^{-\kappa_{\rm SI}|z-z'|}
+r(\kappa_{\rm nm})e^{\kappa_{\rm SI}(z+z')}
\right],
\]

where

\[
r(\kappa_{\rm nm})=
\frac{\epsilon_{r,s}\kappa_{\rm nm}-y_{\rm DtN}(\kappa_{\rm nm})}
{\epsilon_{r,s}\kappa_{\rm nm}+y_{\rm DtN}(\kappa_{\rm nm})}.
\]

For a channel that is one-dimensional along \(x\) and has a finite transverse cross-section \(\Omega_s\) in \((y,z)\), the longitudinal Fourier wave number \(q_{\rm SI}\) is accompanied by an integrated transverse wave number \(k_{y,\rm SI}\). Define

\[
\boxed{
\mathcal G_{q_{\rm SI}}^{(1D)}(y,z;y',z')
=
\int_{-\infty}^{\infty}\frac{dk_{y,\rm SI}}{2\pi}\,
e^{ik_{y,\rm SI}(y-y')}
\mathcal G_{\sqrt{q_{\rm SI}^2+k_{y,\rm SI}^2}}(z,z').
}
\]

In the integrand, the argument of \(r\) is \(\sqrt{q_{\rm SI}^2+k_{y,\rm SI}^2}/10^9\), expressed in \({\rm nm}^{-1}\). The transverse coordinates \(y,z\) are in SI length units.

The pair densities are

\[
\rho_{nm}(y,z)=\varphi_n^*(y,z)\varphi_m(y,z),
\]

and the projected interaction matrix is

\[
\boxed{
V_{nm,n'm'}(q_{\rm SI})
=
e^2
\int_{\Omega_s}dy\,dz
\int_{\Omega_s}dy'\,dz'\,
\rho_{nm}^*(y,z)
\mathcal G_{q_{\rm SI}}^{(1D)}(y,z;y',z')
\rho_{n'm'}(y',z').
}
\]

This construction uses the planar multilayer gate stack as the electrostatic environment and retains the finite transverse channel profile. It is a planar-gated quasi-one-dimensional channel model, not a full all-around GAA electrostatic solution. A true GAA extension requires the DtN operator on the complete gate perimeter.

## 3. Closed-time-path action

Let \(\Psi\) denote the subband field and \(\rho\) the corresponding density bilinears. A contour action is

\[
S_C
=
\int_C dt\,dx\,
\bar\Psi
\left[
i\hbar\partial_t-h_{\rm ch}-U_{\rm ext}
\right]\Psi
-\frac12
\int_C dt\,dx\,dx'\,
\rho(x,t)V(x-x')\rho(x',t).
\]

The contour \(C\) has forward and backward real-time branches. The first term describes the channel electrons and external drive; the second is the gate-screened density interaction. The first pilot uses a ballistic electronic propagator and treats the density interaction at the RPA level.

## 4. Open-system Keldysh Green functions

Connect the channel to left and right reservoirs with chemical potentials

\[
\mu_{L,R}=\mu_0\pm\frac{eV_b}{2}.
\]

For the non-interacting open channel,

\[
G^R(E)
=
\left[
E-H_{\rm ch}-\Sigma_L^R(E)-\Sigma_R^R(E)
\right]^{-1},
\]

\[
G^A(E)=\left[G^R(E)\right]^\dagger,
\]

and

\[
G^<(E)
=
G^R(E)
\left[
\Sigma_L^<(E)+\Sigma_R^<(E)
\right]
G^A(E).
\]

For ideal reservoirs,

\[
\Sigma_\alpha^<(E)=i f_\alpha(E)\Gamma_\alpha(E),
\qquad
\Gamma_\alpha=i(\Sigma_\alpha^R-\Sigma_\alpha^A),
\]

Here \(E\) is an energy variable and \(\omega\) is an angular frequency; therefore the shifted energy is \(E+\hbar\omega\). The reservoir occupation is

\[
f_\alpha(E)=
\frac{1}{e^{(E-\mu_\alpha)/(k_BT)}+1}.
\]

The first pilot includes lead self-energies only. Phonon, defect, and other inelastic self-energies are excluded.

## 5. Non-equilibrium retarded polarization

Use the convention

\[
G^<(1,2)=i\langle\Psi^\dagger(2)\Psi(1)\rangle.
\]

Let \(\Lambda_p\) denote a density vertex in the subband-pair basis. For a translationally invariant central-channel approximation, the retarded bubble is

\[
\begin{aligned}
\Pi^R_{pp'}(q,\omega;V_b)
=-i g_s
\int\frac{dk}{2\pi}\frac{dE}{2\pi}
\operatorname{Tr}\Big[
&\Lambda_p
G^R(k+q,E+\hbar\omega)
\Lambda_{p'}G^<(k,E)
\\
+&\Lambda_p
G^<(k+q,E+\hbar\omega)
\Lambda_{p'}G^A(k,E)
\Big].
\end{aligned}
\]

For a finite device without longitudinal translational invariance, the corresponding expression is evaluated in real space rather than assuming a diagonal momentum representation.

This is the key non-equilibrium object. At finite bias, \(G^<\) carries the reservoir-resolved occupations; an equilibrium Fermi function cannot replace it.

## 6. Equilibrium calibration

At \(V_b=0\), the reservoir distributions coincide and

\[
G^<(E)=f_0(E)\left[G^A(E)-G^R(E)\right].
\]

The Keldysh bubble must then reduce to the equilibrium Lindhard response, where \(f_0(E)=[e^{(E-\mu_0)/(k_BT)}+1]^{-1}\). In a subband eigenbasis with density vertices, this takes the form

\[
\Pi^R_{pp'}(q,\omega;0)
=
g_s\sum_{n,m}\int\frac{dk}{2\pi}
\frac{f_0(E_{n,k})-f_0(E_{m,k+q})}
{\hbar\omega+E_{n,k}-E_{m,k+q}+i0^+}
(\Lambda_p)_{nm}(\Lambda_{p'})_{mn}.
\]

The exact vertex normalization follows the chosen subband and Fourier conventions and must be kept identical in the Keldysh and Lindhard implementations.

## 7. Exact single-subband ballistic bias check

A useful analytic calibration is available for one parabolic subband at zero temperature, with both reservoir chemical potentials above the subband bottom \(E_0\). Define

\[
k_{F,\alpha}=\frac{\sqrt{2m_x(\mu_\alpha-E_0)}}{\hbar},
\qquad \alpha=L,R.
\]

In the ideal ballistic limit, right-moving states are injected from the left reservoir and left-moving states from the right reservoir. The steady occupation is

\[
f_{V_b}(k)=
\Theta(k+k_{F,R})\Theta(k_{F,L}-k).
\]

Introduce

\[
k_d=\frac{k_{F,L}-k_{F,R}}{2},
\qquad
k_F=\frac{k_{F,L}+k_{F,R}}{2},
\qquad
v_d=\frac{\hbar k_d}{m_x}.
\]

Then \(f_{V_b}(k)=\Theta(k_F-|k-k_d|)\), a shifted Fermi sea. Substituting this distribution into the one-dimensional Lindhard integral and changing variables \(p=k-k_d\) gives the exact Doppler-shift identity

\[
\boxed{
\Pi^R(q,\omega;V_b)
=
\Pi^R_{\rm eq}(q,\omega-v_dq;k_F).
}
\]

For a parabolic band, the equilibrium response can be written

\[
\Pi^R_{\rm eq}(q,\omega;k_F)
=
\frac{g_s m_x}{2\pi\hbar^2q}
\log
\left[
\frac{(\hbar\omega+i0^+)^2-
\left(\frac{\hbar^2q^2}{2m_x}-\hbar v_Fq\right)^2}
{(\hbar\omega+i0^+)^2-
\left(\frac{\hbar^2q^2}{2m_x}+\hbar v_Fq\right)^2}
\right],
\qquad
v_F=\frac{\hbar k_F}{m_x}.
\]

The retarded branch is fixed by the \(+i0^+\) prescription. This single-subband identity is a calibration theorem for the finite-bias Keldysh bubble; it is not itself claimed as a new result. It also predicts a drift-induced frequency shift of the RPA collective modes in this idealized ballistic limit.

## 8. RPA screening and collective modes

The retarded screened interaction is

\[
W^R(q,\omega;V_b)
=
\left[V(q)^{-1}-\Pi^R(q,\omega;V_b)\right]^{-1}
=
\left[I-V(q)\Pi^R(q,\omega;V_b)\right]^{-1}V(q).
\]

Collective charge modes satisfy

\[
\boxed{
\det\left[I-V(q)\Pi^R(q,\omega;V_b)\right]=0.
}
\]

The complex roots determine both the mode frequency and its damping or growth rate. The first study should establish the equilibrium and weak-bias limits before interpreting any finite-bias pole.

## 9. Dynamic quantum capacitance

With the convention that an external one-electron potential energy \(U\) couples as \(H_U=\int U\hat n\), the channel density response is \(\delta n=\Pi^R\delta U\). The dynamic quantum capacitance density is therefore

\[
C_Q^R(q,\omega;V_b)=-e^2\Pi^R(q,\omega;V_b).
\]

Its normalization is per unit length for the quasi-one-dimensional model and per unit area for a two-dimensional sheet model. In equilibrium, the static long-wavelength limit must recover the thermodynamic compressibility relation

\[
C_Q=e^2\frac{\partial n}{\partial\mu}.
\]

This is the channel quantum capacitance. A terminal gate admittance requires the full two-boundary DtN matrix, including the gate-drive transfer coefficient; the grounded-gate one-port \(Y(q)\) alone is not the complete gate-to-channel transfer function.

## 10. Fixed assumptions for the first pilot

1. Linear, static dielectric response in the gate stack.
2. Planar gate-stack geometry for the first analytical benchmark.
3. Ballistic channel with reservoir-induced non-equilibrium occupations.
4. No inelastic scattering self-energies.
5. RPA treatment of the Coulomb density response.
6. Explicit equilibrium calibration at \(V_b=0\).

The finite-width GAA geometry and frequency-dispersive dielectric response are later extensions, not part of the first acceptance test.
