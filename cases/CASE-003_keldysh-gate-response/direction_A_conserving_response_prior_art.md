# CASE-003 — Direction A: Conserving Non-Equilibrium Subband Response

**Status:** Expanded prior-art audit and research-question refinement. No originality claim is made.

## 1. Proposed research question

For an open, finite-bias, multi-subband semiconductor channel with nonlocal gate-screened Coulomb interaction, how should the retarded density/current response be constructed so that (i) the interaction self-energy and response vertex are functional-derivative consistent, (ii) the lead embedding and its response to applied gauge fields are included, and (iii) the contact-inclusive continuity equation and gauge invariance hold simultaneously?

The central object is the subband-pair response vertex and its coupling to the contact embedding, not another bare-bubble Lindhard calculation.

## 2. Prior art: established components

### 2.1 Non-equilibrium Ward identity

B. Velický, A. Kalvová, and V. Špička, “Ward identity for nonequilibrium Fermi systems,” *Phys. Rev. B* **77**, 041201(R) (2008), DOI: https://doi.org/10.1103/PhysRevB.77.041201.

A nonperturbative identity connects the scalar transport vertex correction with the one-particle self-energy using global U(1) symmetry.

**Established:** the generic non-equilibrium Ward identity and its use as a consistency test.

### 2.2 Ward-consistent Keldysh screening in a multiband semiconductor

P. Gartner, L. Bányai, and H. Haug, “Coulomb screening in the two-time Keldysh-Green-function formalism,” *Phys. Rev. B* **62**, 7116 (2000), DOI: https://doi.org/10.1103/PhysRevB.62.7116.

The paper treats a two-band semiconductor. It derives the Keldysh polarization loop with a ladder vertex and shows how the vertex restores the Ward identity for a self-consistent GW-like self-energy. The paper explicitly discusses the relation of the polarization vertex to the functional derivative of the self-energy.

**Established:** Keldysh Coulomb screening, band indices, and ladder vertex corrections needed for charge conservation.

### 2.3 Conserving open-system quantum transport

P. Myöhänen, A. Stan, G. Stefanucci, and R. van Leeuwen, “Kadanoff-Baym approach to quantum transport through interacting nanoscale systems: From the transient to the steady-state regime,” *Phys. Rev. B* **80**, 115107 (2009), arXiv:0906.2136, DOI: https://doi.org/10.1103/PhysRevB.80.115107.

The paper treats an interacting central region coupled to left/right leads, retains the embedding self-energy, and uses fully self-consistent Hartree–Fock, second-Born, and GW approximations. It proves
\[
\frac{dN_C}{dt}=I_L+I_R
\]
for a conserving approximation, with currents defined into the central region. It also derives the gauge transformation of the central Green function and the invariance of the \(\Phi\) functional.

**Established:** open leads, embedding, conserving many-body self-energies, charge continuity, and many-body screening in a contacted quantum wire.

### 2.4 Gauge-invariant and current-continuous AC NEGF

J. Q. Zhang, Z. Y. Yin, X. Zheng, C. Y. Yam, and G. H. Chen, “A gauge-invariant and current-continuous microscopic ac quantum transport theory,” arXiv:1301.0183 (2013).

https://arxiv.org/abs/1301.0183

The paper derives dynamic admittance from time-dependent NEGF and explicitly includes the induced device potential, lead-voltage response, and displacement current. It gives a microscopic gauge-invariance and current-continuity construction.

**Established:** gauge-invariant, contact-aware AC response in open NEGF devices.

### 2.5 Self-consistent Coulomb and electron-phonon AC transport

Y. Yu, H. Zhan, Y. Wei, and J. Wang, “Current-conserving and gauge-invariant quantum ac transport theory in the presence of phonon,” *Phys. Rev. B* **90**, 075407 (2014), DOI: https://doi.org/10.1103/PhysRevB.90.075407.

The theory includes lead self-energies, electron-phonon interaction, self-consistent Coulomb/Hartree potential, and displacement current. Gauge invariance and current continuity are demonstrated.

**Established:** open-device AC response with self-consistent Coulomb and inelastic phonon effects.

### 2.6 Finite-bias multilevel Keldysh vertices

A. Oguri, Y. Teratani, K. Tsutsumi, and R. Sakano, “Current noise and Keldysh vertex function of an Anderson impurity in the Fermi-liquid regime,” *Phys. Rev. B* **105**, 115409 (2022), DOI: https://doi.org/10.1103/PhysRevB.105.115409.

This work develops finite-bias Keldysh vertex functions for multilevel quantum dots and derives low-energy Ward identities that ensure current conservation.

**Established:** finite-bias multilevel Keldysh vertices and their conservation constraints.

### 2.7 Vertex-corrected non-equilibrium two-particle response

K. Inayoshi, H. Shinaoka, and Y. Murakami, “Generalized Keldysh formalism for nonequilibrium correlation functions and its application to fluctuation dynamics,” arXiv:2607.11055 (2026), https://arxiv.org/abs/2607.11055.

The work derives a linear integral equation for vertex-corrected non-equilibrium correlations using a contour-dependent virtual probe field. The kernel is \(K=\delta\Sigma/\delta G\), and a matrix-free Krylov solver avoids explicit construction of the four-time kernel. Its demonstration uses non-equilibrium DMFT rather than an open lead-contacted device.

**Established:** a recent efficient general method for non-equilibrium vertex-corrected two-particle response.

### 2.8 Gauge-invariant nonlinear AC transport

L. Zhang et al., “Quantum nonlinear ac transport theory at low frequency,” arXiv:2311.02620 (2023), https://arxiv.org/abs/2311.02620.

The work develops a low-frequency Wigner-expansion NEGF theory with time-dependent self-consistent Coulomb response and reports gauge invariance and current conservation at finite bias.

**Established:** low-frequency nonlinear AC NEGF response with self-consistent Coulomb effects.

## 3. What the combined prior art means

The following ingredients are already established separately and, in several cases, in overlapping combinations:

- multiband Keldysh screening with a ladder vertex;
- \(\Phi\)-derivable conserving self-energies and their self-consistent solution;
- open central regions with exact lead embedding self-energies;
- contact-inclusive continuity equations;
- gauge-invariant AC response and displacement current;
- finite-bias multilevel Keldysh vertices;
- matrix-free solution of non-equilibrium vertex-corrected two-particle response.

Consequently, neither a generic contact-inclusive Ward identity, nor a generic \(\Phi\)-derivable BSE, nor merely combining a gate-screened Coulomb kernel with Keldysh NEGF is a defensible novelty claim.

## 4. Correct interpretation of the existing CASE-003 Ward test

The archived identity
\[
(\Omega+E_n-E_m+i\eta)\chi^R_{nm}-qJ^R_{nm}=n_n-n_m
\]
for the ideal ballistic parabolic-band bubble follows by multiplying the integrand by its denominator and integrating the occupation difference. It is a valid equation-of-motion identity for that bare bubble under the stated conventions.

Its numerical verification does not certify an interacting conserving approximation. It does not test a self-energy-consistent response vertex, a lead-embedding response vertex, or a contact-inclusive gauge transformation.

For an interacting approximation, use a common functional:
\[
\Sigma_{\rm int}=\frac{\delta\Phi[G]}{\delta G},
\qquad
K=\frac{\delta\Sigma_{\rm int}}{\delta G},
\]
and solve the Dyson and response equations self-consistently. For an open central region, the embedding self-energy and its variation under the applied probe/gauge field must also be treated consistently.

## 5. Candidate unresolved intersection

A focused candidate is:

**A contact-inclusive, subband-pair Bethe–Salpeter response for an open semiconductor channel with a nonlocal, gate-derived Coulomb interaction, using a fully specified conserving electron-electron self-energy functional.**

The minimum model would have:
- two transverse subbands and a finite longitudinal central region;
- left/right noninteracting leads with energy-dependent embedding self-energies;
- a nonlocal density-density interaction matrix projected from a specified gate DtN kernel;
- self-consistent second-Born or GW self-energy;
- the matching \(K=\delta\Sigma/\delta G\) response kernel;
- a probe coupling to both central density/current and the lead/contact gauge fields.

The target calculation is the difference between the bare-bubble response and the conserving vertex-corrected response, including its effect on dynamic screening and collective-mode features.

The novelty question is still open. The papers above establish most of the abstract machinery. A contribution would have to be demonstrated in a precise matrix formulation and a quantitative physical result specific to the gate-screened open multi-subband channel.

## 6. Minimal mathematical formulation

Let \(a=(n,i,\sigma)\) combine subband, longitudinal central-region orbital, and spin. The central Green function satisfies
\[
G^{-1}=G_0^{-1}-\Sigma_{\rm emb,L}-\Sigma_{\rm emb,R}-\Sigma_{\rm int}-U_{\rm ext}.
\]
For a probe \(U\), its variation obeys
\[
\delta G
=G\left[\delta U+\delta\Sigma_{\rm emb}
+\delta\Sigma_{\rm int}\right]G,
\qquad
\delta\Sigma_{\rm int}=K\cdot\delta G.
\]
Thus
\[
\delta G
=G\left[\delta U+\delta\Sigma_{\rm emb}
+K\cdot\delta G\right]G.
\]
Here \(\delta\Sigma_{\rm emb}\) denotes the variation induced by the lead potentials and gauge phases; it is retained rather than silently set to zero. This is the contact-inclusive linear-response equation to be specialized to the two-subband model.

Under a common time-dependent gauge phase on the central region and both leads, the projected Green function transforms as
\[
G_C(t,t')\mapsto e^{i\lambda_C(t)}G_C(t,t')e^{-i\lambda_C(t')},
\]
and the embedding self-energy must transform with the same endpoint phases. The corresponding integrated continuity test is
\[
\frac{dN_C}{dt}=I_L+I_R.
\]

## 7. Stop/go criterion

Before any large-scale calculation:

1. Compare the exact equations and approximations in Gartner (2000), Myöhänen et al. (2009), Zhang et al. (2013), Yu et al. (2014), Oguri et al. (2022), and Inayoshi et al. (2026).
2. Verify whether the two-subband contact-inclusive response equation above is already explicitly derived in an equivalent form.
3. If it is known, use it as a baseline and investigate only a new quantitative physical consequence.
4. If an exact missing term or inconsistent approximation is identified, derive that term and test it in the minimal two-subband model.
5. Only after the minimal model passes the Ward, gauge, contact-current, equilibrium, and numerical convergence checks should the full GAA geometry be introduced.



## 8. Additional direct prior art: GAA AC NEGF and open-system Keldysh-RPA

### 8.1 AC NEGF directly in GAA devices

Phil-Hun Ahn, “Investigation of DC and AC Characteristics in Gate-All-Around Field-Effect Transistor Using the Non-equilibrium Green’s Function Approach,” PhD thesis, Gwangju Institute of Science and Technology (2025).

Repository record: https://scholar.gist.ac.kr/handle/local/31911

The thesis develops a fully coupled Poisson–NEGF scheme and AC NEGF for GAA FETs, validates current conservation, extracts Y-parameters and cutoff frequencies, studies plasma instabilities caused by ungated regions, and includes electron-phonon scattering.

**Established:** AC NEGF, current-conservation checks, plasma-instability analysis, and electron-phonon scattering in GAA FETs. The thesis abstract describes Coulomb effects through self-consistent Poisson coupling; its full derivations need inspection to determine whether many-body electron-electron vertex corrections are included.

### 8.2 AC quantum transport in GAA nanosheet FETs

L. Tian et al., “Study of Scattering Effect on AC Reliability of Gate-all-Around Nanosheet FETs From Quantum Transport Perspective,” *IEEE Transactions on Device and Materials Reliability* (2025), DOI: https://doi.org/10.1109/TDMR.2025.3641287.

The work uses AC NEGF for GAA nanosheet FETs, compares ballistic and carrier-phonon-scattering cases, computes terminal Y parameters and frequency-domain density/current response, and treats Coulomb interaction at Hartree level.

**Established:** AC NEGF response of GAA nanosheet devices with phonon scattering and self-consistent Hartree Coulomb effects.

### 8.3 Open-system non-equilibrium RPA

V. Moldoveanu and B. Tanatar, “Coulomb effects in open quantum dots within the random-phase approximation,” *Phys. Rev. B* **77**, 195302 (2008), DOI: https://doi.org/10.1103/PhysRevB.77.195302.

This work adapts RPA to the non-equilibrium Keldysh Green-function formalism for open mesoscopic systems, computing the contour-ordered polarization from noninteracting Green functions and applying it to many-level quantum-dot structures.

**Established:** open-system Keldysh-RPA screening and polarization in multilevel mesoscopic structures.



## 9. Decisive additional overlap: conserving many-body transport under AC and DC drive

### 9.1 Embedded Kadanoff–Baym transport with AC and DC fields

A. Stan, “Kadanoff-Baym approach to time-dependent quantum transport in AC and DC fields,” *Journal of Physics: Conference Series* **220**, 012017 (2010), DOI: https://doi.org/10.1088/1742-6596/220/1/012017.

This work explicitly propagates embedded Kadanoff–Baym equations for an open, correlated tight-binding chain connected to noninteracting leads under both AC and DC biases. It implements conserving Hartree–Fock, second-Born, and GW self-energies, includes long-range electron-electron interactions, and verifies
\[
\frac{dN_C(t)}{dt}=I_L(t)+I_R(t).
\]
It reports time-dependent density, current, dipole response, and higher harmonics under AC drive.

**Consequence:** the general combination of open-system embedding, AC/DC driving, long-range electron-electron interactions, and conserving 2B/GW approximations is already established. The corresponding formalism is not a new direction for CASE-003.

### 9.2 GAA device transport with self-consistent GW

L. Deuschle et al., “Electron-electron interactions in device simulation via nonequilibrium Green's functions and the GW approximation,” *Phys. Rev. B* **111**, 195421 (2025), DOI: https://doi.org/10.1103/PhysRevB.111.195421.

This work implements self-consistent GW-NEGF for atomistic devices and applies it to a silicon nanowire MOSFET with gate-all-around geometry. It reports electron-electron scattering effects on carrier distributions, spectral current, and transfer characteristics.

**Consequence:** beyond-Hartree GW electron-electron correlations in a GAA transistor are established for DC transport. A generic GW-GAA device calculation is not new.

### 9.3 GAA small-signal NEGF with scattering

P.-H. Ahn and S.-M. Hong, “Efficient small-signal analysis using the nonequilibrium Green function method including electron–phonon scattering,” *Current Applied Physics* **86**, 24–29 (2026), DOI: https://doi.org/10.1016/j.cap.2026.02.012.

This work couples small-signal AC NEGF with Poisson and electron-phonon scattering in a fully coupled matrix formulation.

**Consequence:** AC response, self-consistent electrostatics, and inelastic scattering in GAA-like transistor simulation are established. The reported interaction treatment is Hartree electrostatics plus electron-phonon scattering, rather than a beyond-Hartree electron-electron vertex calculation.

## 10. Revised originality assessment

The literature now establishes all of the following separately:

- open-system AC/DC Kadanoff–Baym dynamics with conserving 2B/GW and long-range electron-electron interactions (Stan 2010);
- self-consistent AC-NEGF with gate-driven plasmon response (Kienle et al. 2010);
- self-consistent GW-NEGF for GAA nanowire transistors (Deuschle et al. 2025);
- small-signal AC-NEGF, Poisson coupling, and electron-phonon scattering in GAA device simulation (Ahn & Hong 2026);
- non-equilibrium BSE/vertex-corrected response algorithms (Inayoshi et al. 2026).

Therefore, the broad proposed direction “conserving beyond-Hartree AC response in an open GAA device” is a combination of known capabilities. It may support a device-physics application, but it is not by itself a new formalism.

The only remaining candidate intersection is narrower:

**A quantitatively predictive, finite-bias, multi-subband AC gate response in a GAA channel where (i) the transverse subband-pair Coulomb matrix is generated from the actual nonlocal gate electrostatics, and (ii) beyond-Hartree electron-electron correlations are included through a conserving response vertex consistent with the self-energy.**

A paper would require a new, nontrivial physical result, for example a resolved correlation-induced change in an intersubband collective-mode frequency, linewidth, oscillator strength, or stability boundary that is absent from Hartree AC-NEGF and cannot be inferred from the existing GW-DC results. The result must survive self-consistent Schrödinger–Poisson profiles, frequency and subband convergence, and an independent continuity/gauge check.

## 11. Revised stop/go decision

Do not present the BSE construction, \(\Phi\)-derivability, Ward identity, open-system embedding, or AC response as new theory.

Proceed with a two-subband calculation only as a feasibility test for the specific beyond-Hartree GAA AC observable above. Before committing to a full device calculation, verify from the full Ahn & Hong (2026) article and the full Deuschle et al. (2025) paper whether their numerical frameworks already contain the same response vertex or an equivalent linearized self-consistent GW response. If they do, the remaining work is a comparative device application, not a new conserving formalism.



## 12. Exact scope of the 2010 AC-NEGF precursor

The full text of Kienle, Vaidyanathan, and Léonard (2010), arXiv:1003.2058, was inspected. Its Hamiltonian explicitly treats the electron-electron interaction at Hartree level in the implemented model (Sec. II.A, Eqs. 3–4). It solves the AC gate-induced potential self-consistently with Poisson and obtains plasmon resonances. The authors state that exchange and correlation functionals could be included, but the demonstrated results are Hartree-level.

This distinction is important:
- Kienle et al. establish self-consistent gate-driven AC-NEGF and plasmon response.
- Stan (2010) establishes open-system AC/DC Kadanoff–Baym propagation with conserving 2B/GW self-energies and long-range electron-electron interactions.
- Deuschle et al. (2025) establish self-consistent GW-NEGF in a GAA silicon nanowire, for DC transfer characteristics.
- Ahn & Hong (2026) establish small-signal AC-NEGF with Poisson coupling and electron-phonon scattering; the accessible abstract identifies Hartree electrostatics as the Coulomb treatment.

The candidate remaining combination is therefore not a new conservation formalism. It is a device-physics calculation combining known capabilities in one GAA geometry, with the potential scientific value residing only in a new quantitative prediction.

## 13. Candidate observable and strict go/no-go test

A narrow physical question worth evaluating is:

**How do beyond-Hartree electron-electron correlations change the frequency, linewidth, and oscillator strength of intersubband collective charge modes in a finite-bias GAA nanosheet channel under AC gate drive?**

The comparison must use the same geometry, DC operating point, subband basis, and gate electrostatics for:
1. self-consistent Hartree AC-NEGF;
2. a conserving beyond-Hartree approximation (second Born as the first tractable option, or self-consistent GW);
3. the corresponding linear-response vertex generated by the same self-energy functional.

The target observables are the complex gate admittance \(Y_{gg}(\omega,V_{DS})\), the intersubband density-response spectrum, and the complex collective-mode poles or real-axis resonance features. The calculation must separate electron-electron correlation effects from phonon broadening, contact escape, and electrostatic geometry effects.

A result is worth a paper only if it identifies a robust correlation-induced feature—such as a mode splitting, linewidth change, oscillator-strength transfer, or bias-dependent instability threshold—that is quantitatively absent from the Hartree AC calculation and not already reported in the prior art. A routine implementation of 2B/GW in a GAA model is insufficient.

## 14. Evidence limitation and next literature check

The full text of the GIST thesis record is linked by its repository, but the dCollection full-text endpoint did not expose a readable document in this audit. The full APS text of Deuschle et al. (2025) is also behind authorization; its abstract establishes GW-NEGF GAA DC transport but does not expose the detailed response equations. The Ahn & Hong (2026) article was accessible through its abstract/metadata, not a full-text derivation in this pass.

Accordingly, the exact overlap of their implementations at the level of response vertices and frequency-dependent self-energy derivatives remains to be checked from the full manuscripts. The candidate is provisional, not a certified literature gap.



## 15. Full-text confirmation: the 2010 AC/DC Kadanoff–Baym paper already uses general two-body matrix elements

The full open-access text of Myöhänen, Stan, Stefanucci, and van Leeuwen (2010), DOI 10.1088/1742-6596/220/1/012017, was inspected.

Its central-region Hamiltonian is written in a general one-particle basis \(i,j\), with a four-index Coulomb tensor \(v_{ijkl}\):
\[
H_C(t)=\sum_{ij,\sigma}h_{ij}(t)d^\dagger_{i\sigma}d_{j\sigma}
+\frac12\sum_{ijkl,\sigma\sigma'}
v_{ijkl}d^\dagger_{i\sigma}d^\dagger_{j\sigma'}
d_{k\sigma'}d_{l\sigma}.
\]
The same paper explicitly includes time-dependent central Hamiltonian elements (including gate/pumping fields), time-dependent lead biases, lead embedding self-energies, and conserving HF, second-Born, and GW approximations. It computes time-dependent density, current, and dipole response under AC and DC driving, including long-range interactions.

**Consequence:** changing from a site/orbital basis to a transverse-subband basis and writing the Coulomb interaction as a subband-pair matrix is a basis transformation of an already established many-body transport construction. That change alone does not define a new conserving theory.

## 16. Refined go/no-go assessment

The direct overlap is now clearer:

| Capability | Established work |
|---|---|
| Open-system AC/DC Kadanoff–Baym with general \(v_{ijkl}\) and conserving 2B/GW | Myöhänen et al. (2010) |
| Gate-driven AC-NEGF, self-consistent Poisson, plasmon response | Kienle et al. (2010), implemented at Hartree level |
| Self-consistent GW-NEGF, atomistic Coulomb matrix, open boundaries, GAA Si nanowire DC transport | Deuschle (2025 thesis) and Deuschle et al. (2025 PRB) |
| Small-signal AC-NEGF, Poisson coupling, electron-phonon scattering in nanowire MOSFET | Ahn & Hong (2026) |
| General non-equilibrium BSE / vertex-corrected response solver | Inayoshi et al. (2026) |

The proposed “two-subband contact-inclusive conserving BSE” is therefore **not** an independent formalism. It is the standard linear-response derivative of a conserving Kadanoff–Baym/NEGF calculation.

### Decision

- **No-go:** a theory paper whose main contribution is the generic BSE, \(\Phi\)-derivable self-energy, Ward identity, or contact-inclusive continuity equation.
- **No-go:** another illustrative multi-subband Lindhard/RPA calculation.
- **Conditional go:** a device-physics study of a specific beyond-Hartree many-body correction to the AC gate admittance or intersubband collective response of a realistic GAA channel, if the effect is quantitatively new and survives comparison with Hartree AC-NEGF and existing GW-NEGF results.

The next stage should therefore be a narrowly scoped feasibility calculation, not a full new formalism: compare Hartree AC response with the response obtained by linearizing a self-consistent second-Born or GW Kadanoff–Baym solution for the same two-subband GAA model. The response vertex must be the functional derivative of the same self-energy approximation. The gate terminal must be represented by the driven Poisson boundary-value problem, not by the grounded one-port DtN interaction kernel alone.

A publication decision requires a measurable effect (for example, a correlation-induced shift or linewidth change of an intersubband resonance in \(Y_{gg}(\omega,V_{DS})\)) that is absent from the Hartree result and not contained in the existing AC/DC correlated-wire or GW-GAA literature.



## 17. Direct prior art on beyond-Hartree intersubband polarization and linewidth

### 17.1 Full second-order electron-electron scattering in intersubband polarization

J. Li and C.-Z. Ning, “Collective excitations in InAs quantum well intersubband transitions,” *Physica E* **22**, 628–631 (2004), DOI: https://doi.org/10.1016/j.physe.2003.12.086.

The paper uses a two-conduction-subband intersubband semiconductor-Bloch model and includes the full second-order electron-electron scattering terms in the polarization equation. It studies the interplay of the Fermi-edge singularity/repellon and intersubband plasmon, and finds substantial density-dependent changes in the intersubband absorption line shape.

NASA technical report NAS-03-017 (2003) gives the detailed formulation: the second-order Coulomb scattering kernel has diagonal out-scattering and non-diagonal in-scattering terms, whose cancellation materially changes the polarization line shape.

**Established:** beyond-Hartree second-order electron-electron corrections to a two-subband intersubband polarization and its collective spectral features.

### 17.2 Second-Born electron-electron linewidth corrections

J. Li and C.-Z. Ning, “Effects of electron-electron and electron-phonon scatterings on the linewidths of intersubband transitions in a quantum well,” *Phys. Rev. B* **70**, 125309 (2004), DOI: https://doi.org/10.1103/PhysRevB.70.125309.

The work calculates intersubband transition line shapes and linewidths within the second-Born approximation. It shows a strong cancellation between diagonal and non-diagonal scattering terms; omitting the non-diagonal term can overestimate the linewidth by several times in GaAs quantum wells.

**Established:** second-Born carrier-carrier correlation effects and vertex-like in-scattering contributions can strongly modify intersubband linewidths.

### 17.3 Dynamic RPA screening in non-equilibrium steady-state quantum wells

K. Kempa, P. Bakshi, J. Engelbrecht, and Y. Zhou, “Intersubband electron transitions due to electron-electron interactions in quantum-well structures,” *Phys. Rev. B* **61**, 11083 (2000), DOI: https://doi.org/10.1103/PhysRevB.61.11083.

The paper develops a full RPA formalism for electron-electron scattering in quantum wells in a non-equilibrium steady state, including full dynamic screening, and compares scattering rates against experiments.

**Established:** non-equilibrium steady-state quantum-well intersubband scattering with dynamic RPA screening.

### 17.4 Non-equilibrium subband population and intersubband plasmon relaxation

M. V. Kisin, M. A. Stroscio, G. Belenky, and S. Luryi, “Electron-plasmon relaxation in quantum wells with inverted subband occupation,” *Appl. Phys. Lett.* **73**, 2075 (1998), DOI: https://doi.org/10.1063/1.122382.

The work studies an inverted two-subband population and shows that intersubband-plasmon emission relaxes the non-equilibrium population, while shifting and narrowing the optical gain spectrum.

**Established:** non-equilibrium subband population coupled to intersubband-plasmon emission and spectral changes.

### 17.5 Non-equilibrium intersubband plasmon instability

R. Z. Vitlina and A. V. Chaplik, “New Branch of Intersubband Plasmons in a Nonequilibrium Two-Layer System,” *JETP Letters* **81**, 621–624 (2005), DOI: https://doi.org/10.1134/1.2034591.

The work finds an additional intersubband-plasmon branch in a nonequilibrium double-quantum-well system, with possible amplification and instability in an asymmetric structure.

**Established:** non-equilibrium subband populations can modify intersubband collective-mode branches and produce amplification/instability.

## 18. Correction to the Kadanoff–Baym artificial-damping lead

A. Stan, “On the unphysical solutions of the Kadanoff-Baym equations in linear response: Correlation-induced homogeneous density-distribution and attractors,” *Phys. Rev. B* **93**, 041103(R) (2016), DOI: https://doi.org/10.1103/PhysRevB.93.041103, claimed universal artificial damping in linear response, including Hartree/Hartree-Fock and correlated approximations.

That claim was directly challenged by N. Schlünzen, J.-P. Joost, and M. Bonitz, “Comment on ‘On the unphysical solutions of the Kadanoff-Baym equations in linear response: Correlation-induced homogeneous density-distribution and attractors’,” *Phys. Rev. B* **96**, 117101 (2017), DOI: https://doi.org/10.1103/PhysRevB.96.117101.

The Comment repeated the calculations with converged time steps and two independent integration schemes. It found undamped linear-response oscillations consistent with exact results and attributed the claimed universal damping/homogeneous attractor to insufficient time-step convergence. The earlier artificial damping observed in strongly driven small finite systems is a separate numerical issue and does not establish universal linear-response failure.

**Consequence:** do not use the 2016 claim as an assumed physical limitation or a proposed new research gap. If time-domain KBE is used, time-step convergence must be explicitly established.

## 19. Revised novelty assessment after the intersubband literature audit

The following proposed effects are already established in quantum wells:
- beyond-Hartree intersubband polarization and second-order electron-electron scattering;
- correlation-induced changes in intersubband line shape and linewidth;
- diagonal/non-diagonal scattering cancellation;
- non-equilibrium steady-state dynamic RPA screening;
- population-inversion effects on intersubband-plasmon relaxation;
- non-equilibrium intersubband-plasmon branches and instabilities.

Consequently, a paper whose central claim is merely that electron-electron correlations change a GAA intersubband resonance, linewidth, oscillator strength, or stability is not yet justified.

The remaining possible distinction is the **quantitative effect of realistic GAA gate electrostatics and atomistic/self-consistent transverse confinement on a finite-bias, contact-driven, beyond-Hartree response observable**, compared against the existing quantum-well many-body theories, open-system AC/DC Kadanoff–Baym methods, and GAA GW/AC-NEGF device calculations.

That is a narrow device-physics candidate, not a new general conserving formalism. It requires full-text comparison and a reproducible calculation showing a result that is not a straightforward geometry-specific application of the established methods.

## 20. Current decision

- Do not claim a new Ward identity, conserving BSE, second-Born intersubband linewidth correction, dynamic RPA screening, or non-equilibrium intersubband plasmon instability.
- Do not launch broad temperature/bias scans.
- First identify one device-relevant observable whose value depends on the actual GAA gate Green function and beyond-Hartree correlation kernel, then check whether the prior quantum-well and GAA device papers already contain the same observable.
- If the only result is a numerical shift of a known intersubband plasmon under a different geometry, classify it as a device application and assess whether the quantitative result itself merits publication before further development.
