# CASE-003 — Direction A: Conserving Non-Equilibrium Subband Response

**Status:** Prior-art audit and research-question refinement. No originality claim is made at this stage.

## 1. Proposed research question

For an open, finite-bias, multi-subband semiconductor channel, how should the retarded density-response matrix be constructed so that the interaction self-energy, response vertex, lead embedding self-energies, and nonlocal gate-screened interaction satisfy the same gauge/charge-conservation identity?

The intended model is a mode-space central region coupled to left/right reservoirs. The gate stack enters through the already-derived DtN electrostatic kernel. The central object is the subband-pair response vertex and the associated density/current response, not another bare-bubble Lindhard calculation.

## 2. Relevant prior art and what it already establishes

### 2.1 Non-equilibrium Ward identity

B. Velický, A. Kalvová, and V. Špička, “Ward identity for nonequilibrium Fermi systems,” *Phys. Rev. B* **77**, 041201(R) (2008), DOI: https://doi.org/10.1103/PhysRevB.77.041201.

This work derives a non-equilibrium Ward identity connecting the scalar transport vertex correction to the one-particle self-energy from global U(1) symmetry. Its derivation is nonperturbative and system-independent, and it is used to test approximation consistency.

**Consequence:** deriving a generic non-equilibrium Ward identity or relating a scalar vertex to a self-energy is established.

### 2.2 Ward-consistent Keldysh screening in a semiconductor

P. Gartner, L. Bányai, and H. Haug, “Coulomb screening in the two-time Keldysh-Green-function formalism,” *Phys. Rev. B* **62**, 7116 (2000), DOI: https://doi.org/10.1103/PhysRevB.62.7116.

The paper explicitly treats a two-band semiconductor. It shows that a self-consistent Coulomb-screening scheme requires a polarization loop obeying the charge-conservation Ward identity. For a GW self-energy without a vertex part, it constructs a ladder vertex in the polarization loop to recover the required identity. The paper formulates the vertex through a Bethe–Salpeter equation with kernel related to \(\delta\Sigma/\delta G\).

**Consequence:** Keldysh screening plus a ladder vertex to restore charge conservation in a multiband semiconductor is already established.

### 2.3 Conserving open-system quantum transport

P. Myöhänen, A. Stan, G. Stefanucci, and R. van Leeuwen, “Kadanoff-Baym approach to quantum transport through interacting nanoscale systems: From the transient to the steady-state regime,” arXiv:0906.2136 (2009).

The work treats an interacting central region coupled to left/right leads, includes the embedding self-energy, and uses self-consistent Hartree–Fock, second-Born, and GW approximations. It explicitly states that full self-consistency is required for charge conservation and demonstrates many-body screening in a contacted quantum wire.

**Consequence:** combining open leads, Kadanoff–Baym equations, conserving self-energies, and quantum-wire screening is established.

### 2.4 Finite-bias multilevel Keldysh vertices

A. Oguri, Y. Teratani, K. Tsutsumi, and R. Sakano, “Current noise and Keldysh vertex function of an Anderson impurity in the Fermi-liquid regime,” *Phys. Rev. B* **105**, 115409 (2022), DOI: https://doi.org/10.1103/PhysRevB.105.115409.

This work treats finite-bias transport through multilevel quantum dots using Keldysh vertex functions, derives low-energy Ward identities, and enforces current conservation between impurity levels and conduction bands.

**Consequence:** finite-bias multilevel Keldysh vertex calculations and current-conservation Ward identities are established.

### 2.5 Recent vertex-corrected non-equilibrium correlations

K. Inayoshi, H. Shinaoka, and Y. Murakami, “Generalized Keldysh formalism for nonequilibrium correlation functions and its application to fluctuation dynamics,” arXiv:2607.11055 (2026), https://arxiv.org/abs/2607.11055.

The work introduces a contour-dependent virtual probe field and a linear integral equation for vertex-corrected non-equilibrium two-particle correlations, avoiding explicit construction of a four-time vertex kernel. It demonstrates that vertex corrections can substantially change fluctuation dynamics in non-equilibrium DMFT and discusses extension to multi-orbital systems.

**Consequence:** a new general computational framework for vertex-corrected non-equilibrium two-particle response has appeared recently. Any proposed method must be compared against it.

## 3. Critical correction to the existing CASE-003 validation language

The previously archived identity
\[
(\Omega+E_n-E_m+i\eta)\chi^R_{nm}-qJ^R_{nm}=n_n-n_m
\]
for the ideal ballistic parabolic-band bubble follows by multiplying the integrand by its denominator and integrating the occupation difference. It is a valid equation-of-motion/kinematic identity for that bare bubble under the stated conventions.

It does **not** by itself demonstrate that an interacting Keldysh approximation is conserving, nor does it test a self-energy-consistent response vertex. The earlier numerical residual therefore certifies the algebraic bare-bubble identity only.

For an interacting conserving response, the self-energy and response kernel must be generated consistently. In a \(\Phi\)-derivable scheme,
\[
\Sigma_{\rm int}=\frac{\delta\Phi[G]}{\delta G},
\qquad
K=\frac{\delta\Sigma_{\rm int}}{\delta G},
\]
and the response vertex obeys the corresponding Bethe–Salpeter equation schematically
\[
\Lambda^\mu=\gamma^\mu+K\,(G\Lambda^\mu G).
\]
The same approximation must be used in the Dyson equation and in the vertex kernel, with the Dyson equation solved self-consistently.

For an open central region, the embedding self-energy \(\Sigma_{\rm emb,L}+\Sigma_{\rm emb,R}\) also enters the inverse Green function and the gauge-covariant response identity. The physical continuity statement for the central region is contact-inclusive:
\[
\frac{dN_C}{dt}=I_L+I_R
\]
when \(I_L,I_R\) are defined as currents flowing into the central region. A central-region density response alone must not be tested as if the contacted region were a closed system.

## 4. Candidate technical programme

1. Define the full mode-space central-region Green function with matrix-valued lead embedding self-energies.
2. Choose one explicit conserving approximation, initially self-consistent second Born or a clearly specified GW functional.
3. Derive the corresponding kernel \(K=\delta\Sigma_{\rm int}/\delta G\), including all terms required by the selected functional.
4. Solve the matrix Bethe–Salpeter equation for the density/current vertex in the subband-pair basis.
5. Derive the contact-inclusive Ward identity, retaining the lead embedding contribution and the inter-subband commutator structure.
6. Compare the conserving response with the bare bubble and ordinary RPA for the same inputs.
7. Test equilibrium, zero-interaction, bias reversal, subband-threshold crossing, and integrated lead-current continuity.
8. Quantify the effect on dynamic screening and collective-mode spectra.

## 5. What could constitute a distinct contribution

A generic Ward identity, \(\Phi\)-derivable approximation, ladder vertex, Keldysh screening, or multiband response is not a new contribution.

A possible contribution would have to be a specific, fully derived and independently validated **contact-inclusive matrix response construction** for the chosen multi-subband open-channel model, together with a quantitative physical result that cannot be obtained from the existing bare-bubble/RPA calculation.

The originality question remains open. Before claiming novelty, the full texts and supplementary materials of the references above must be compared at the level of the actual equations, kernels, boundary terms, and computed observables.

## 6. Stop/go criterion

Proceed to a new calculation only after the literature comparison establishes a precise missing object or unresolved inconsistency. The first calculation should be a minimal two-subband open-channel benchmark with an independently checkable continuity identity; broad finite-temperature and device-scale scans are downstream tasks.
